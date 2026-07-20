"""
Email Drafter - creates Outlook draft(s) with the user signature embedded.

KEY LESSONS (do not regress):
- NEVER call mail.GetInspector. It leaves the saved draft half-initialized and
 breaks the Send / To / Cc buttons when the draft is opened.
- Build the signature manually: read the signature .htm, KEEP its full <head> CSS,
 replace the logo file path(s) with cid: references, and attach each image as a
 hidden inline attachment with a Content-ID. Extracting only the <body> inner HTML
 loses the MsoNormal margin:0 CSS and the signature lines get extra whitespace.
- Inject the message content right after the <body> tag of the signature document.
- Always add a "Thank you," line just above the signature.
- Drafts are SAVED to the Drafts folder (never Displayed). Do NOT call Display() with
 a manually embedded signature or Outlook may append a second signature.
- Use --individual to send one separate draft per recipient (each gets Hi <First>,)
 so a group does not see one big To: thread.

Usage:
 python draft_outlook_email.py BODY.html --to "a@x.com" --subject "Subject"
 python draft_outlook_email.py BODY.html --to "a@x.com; b@x.com" --cc "c@x.com"
 python draft_outlook_email.py BODY.html --to "a; b; c" --individual --subject "Hi"
"""
import argparse
import os
import re
import sys

# Set this to the user's saved Outlook signature name as it appears in
# %APPDATA%\Microsoft\Signatures (without the .htm extension).
SIG_NAME = "{{SIGNATURE_NAME}}"

def sig_paths():
    base = os.path.join(os.environ["APPDATA"], "Microsoft", "Signatures")
    htm = os.path.join(base, SIG_NAME + ".htm")
    img_dir = os.path.join(base, SIG_NAME + "_files")
    return htm, img_dir

def find_images(html):
    return re.findall(r'(?:src|HREF)="([^"]*_files/([^"]+))"', html)

def build_full_html(content):
    htm, img_dir = sig_paths()
    if not os.path.exists(htm):
        return "<html><body>" + content + "</body></html>", []
    with open(htm, "r", encoding="windows-1252", errors="ignore") as f:
        html = f.read()
    images = []
    for full_path, fname in set(find_images(html)):
        html = html.replace(full_path, "cid:" + fname)
        images.append((os.path.join(img_dir, fname), fname))
    html = re.sub(r"(<body[^>]*>)", lambda m: m.group(0) + content, html, count=1, flags=re.IGNORECASE)
    return html, images

def attach_images(mail, images):
    for path, fname in images:
        if not os.path.exists(path):
            continue
        att = mail.Attachments.Add(path)
        pa = att.PropertyAccessor
        pa.SetProperty("http://schemas.microsoft.com/mapi/proptag/0x3712001F", fname)
        pa.SetProperty("http://schemas.microsoft.com/mapi/proptag/0x7FFE000B", True)

def first_name(addr):
    part = addr.split("@")[0].split(".")[0]
    return re.sub(r"\d+$", "", part).capitalize()

def make_draft(outlook, to, cc, subject, content):
    full, images = build_full_html(content)
    mail = outlook.CreateItem(0)
    if to:
        mail.To = to
    if cc:
        mail.CC = cc
    if subject:
        mail.Subject = subject
    mail.HTMLBody = full
    attach_images(mail, images)
    mail.Save()
    return mail

def main():
    ap = argparse.ArgumentParser(description="Create Outlook draft(s) with signature")
    ap.add_argument("html_file")
    ap.add_argument("--to", default="")
    ap.add_argument("--cc", default="")
    ap.add_argument("--subject", default="")
    ap.add_argument("--individual", action="store_true")
    ap.add_argument("--greeting", default="")
    args = ap.parse_args()
    if not os.path.exists(args.html_file):
        print("Error: body file not found: " + args.html_file)
        sys.exit(1)
    with open(args.html_file, "r", encoding="utf-8") as f:
        body = f.read()
    try:
        import win32com.client
    except ImportError:
        print("Error: pywin32 required (pip install pywin32)")
        sys.exit(1)
    outlook = win32com.client.Dispatch("Outlook.Application")
    closing = "<p>Thank you,</p>"
    if args.individual:
        recipients = [r.strip() for r in args.to.replace(",", ";").split(";") if r.strip()]
        for addr in recipients:
            greeting = "<p>Hi " + first_name(addr) + ",</p>"
            make_draft(outlook, addr, "", args.subject, greeting + body + closing)
            print("Saved draft for " + first_name(addr) + " (" + addr + ")")
        print(str(len(recipients)) + " individual drafts saved to Drafts folder.")
    else:
        greeting = ("<p>" + args.greeting + "</p>") if args.greeting else ""
        make_draft(outlook, args.to, args.cc, args.subject, greeting + body + closing)
        print("Draft saved to Drafts folder.")
        if args.to:
            print("To: " + args.to)
        if args.subject:
            print("Subject: " + args.subject)

if __name__ == "__main__":
    main()
