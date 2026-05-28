"""
email_report.py - Auto-generate and email a weekly summary report.
Usage: python pipelines/email_report.py --to client@example.com --subject "Weekly Report"
"""
import argparse, smtplib, os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta

def generate_report(client_name: str) -> str:
    week_start = (datetime.now() - timedelta(days=7)).strftime("%b %d")
    week_end = datetime.now().strftime("%b %d, %Y")
    return f"""Weekly Automation Report: {client_name}
Period: {week_start} - {week_end}

SUMMARY
-------
Tasks completed this week: [N]
Errors encountered: 0
Uptime: 100%

ACTIONS TAKEN
-------------
- [Describe automated action 1]
- [Describe automated action 2]

NEXT WEEK
---------
- [Planned action 1]
- [Planned action 2]

Generated automatically by client-automation-pipeline.
"""

def send_email(to: str, subject: str, body: str):
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.environ.get("SMTP_PORT", 587))
    smtp_user = os.environ["SMTP_USER"]
    smtp_pass = os.environ["SMTP_PASS"]

    msg = MIMEMultipart()
    msg["From"] = smtp_user
    msg["To"] = to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)
    print(f"Email sent to {to}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--to", required=True)
    p.add_argument("--client", default="Client")
    p.add_argument("--subject", default="Weekly Automation Report")
    args = p.parse_args()
    body = generate_report(args.client)
    send_email(args.to, args.subject, body)
