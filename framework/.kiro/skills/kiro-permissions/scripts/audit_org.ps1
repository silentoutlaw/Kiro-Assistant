# audit_org.ps1
# =============
# Audits access-tier AD group membership for an entire org tree by walking AD
# from a manager DN. Exports results to CSV.
#
# Usage:
#   .\audit_org.ps1
#   .\audit_org.ps1 -ManagerPID "P7654321"
#   .\audit_org.ps1 -OutputPath "data\access-audit.csv"
#
# ADAPT: set the default -ManagerPID (org root), -OutputPath, and $kiroPattern below.
# Runtime: ~2-3 minutes for ~400 users
#
# Requirements:
#   - ActiveDirectory PowerShell module
#   - Domain-joined Windows machine

param(
    [string]$ManagerPID = "{{ORG_ROOT_PID}}",       # ADAPT: PID of the org root to audit under
    [string]$OutputPath = "data\access-audit.csv"   # ADAPT: default CSV output path
)

Import-Module ActiveDirectory -ErrorAction Stop

# ADAPT: set this to your real access-tier AD group prefix
$kiroPattern = "<AD-GROUP-PREFIX>"

# Resolve the manager's DN
try {
    $manager = Get-ADUser -Filter "SamAccountName -eq '$ManagerPID'" -Properties DisplayName
    if (-not $manager) {
        Write-Error "Could not find manager with PID: $ManagerPID"
        exit 1
    }
    $managerDN = $manager.DistinguishedName
    $managerName = $manager.DisplayName
} catch {
    Write-Error "Error looking up manager PID $ManagerPID : $_"
    exit 1
}

# Recursive function to get all direct and indirect reports
function Get-AllReports($managerDN) {
    # Use -LDAPFilter instead of -Filter to handle DNs with special characters
    # (escaped commas, apostrophes, etc. in CN like "Bourne, La..." or "O'Brien")
    try {
        $directs = Get-ADUser -LDAPFilter "(manager=$managerDN)" `
            -Properties DisplayName, Title, Mail, Manager, MemberOf, Department
    } catch {
        # Skip branches that can't be resolved (orphaned manager refs, etc.)
        return
    }
    foreach ($u in $directs) {
        $u
        Get-AllReports $u.DistinguishedName
    }
}

Write-Host ""
Write-Host "=== Kiro Org Audit ===" -ForegroundColor Cyan
Write-Host "Pulling org tree under $managerName ($ManagerPID)..."
Write-Host ""

$allUsers = @(Get-AllReports $managerDN)
Write-Host "Found $($allUsers.Count) users"

# Check each user for KIRO group membership
$errorCount = 0
$results = foreach ($u in $allUsers) {
    $kiroGroups = $u.MemberOf | Where-Object { $_ -match $kiroPattern }

    $tier = if ($kiroGroups) {
        ($kiroGroups | ForEach-Object {
            if ($_ -match "CN=$kiroPattern-([^,]+)") { $matches[1] }
        }) -join ", "
    } else { "" }

    $hasAccess = if ($kiroGroups) { "Yes" } else { "No" }

    # Get manager name
    $mgrName = ""
    if ($u.Manager) {
        try {
            $mgrName = (Get-ADUser $u.Manager -Properties DisplayName).DisplayName
        } catch {
            $mgrName = "(error)"
            $errorCount++
        }
    }

    [PSCustomObject]@{
        PID        = $u.SamAccountName
        Name       = $u.DisplayName
        Title      = $u.Title
        Email      = $u.Mail
        Manager    = $mgrName
        Department = $u.Department
        KiroAccess = $hasAccess
        KiroTier   = $tier
    }
}

# Resolve output path — handle both relative and absolute paths
$root = "{{WORKSPACE_ROOT}}"
if ([System.IO.Path]::IsPathRooted($OutputPath)) {
    $fullOutputPath = $OutputPath
} else {
    $fullOutputPath = Join-Path $root $OutputPath
}

# Export to CSV
$results | Sort-Object KiroAccess -Descending | Export-Csv -LiteralPath $fullOutputPath -NoTypeInformation

# Summary
$accessCount = ($results | Where-Object { $_.KiroAccess -eq "Yes" }).Count
$noAccessCount = ($results | Where-Object { $_.KiroAccess -eq "No" }).Count

Write-Host ""
Write-Host "Done. $accessCount / $($results.Count) have Kiro access." -ForegroundColor Green
Write-Host "Exported to: $OutputPath"

if ($errorCount -gt 0) {
    Write-Host "($errorCount manager name resolution errors - results still valid)" -ForegroundColor Yellow
}

# Tier breakdown
Write-Host ""
Write-Host "Tier Breakdown:" -ForegroundColor Cyan
$results | Where-Object { $_.KiroTier } |
    Group-Object KiroTier |
    Sort-Object Count -Descending |
    Format-Table @{Label="Tier"; Expression={$_.Name}}, Count -AutoSize

Write-Host ""
Write-Host "Summary: $accessCount with access, $noAccessCount without access, $($results.Count) total" -ForegroundColor Cyan
