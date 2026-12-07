import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from app.core.config import settings


def send_contact_email(name: str, email: str, subject: str, message: str) -> bool:
    try:
        smtp_host = settings.smtp_host
        smtp_port = settings.smtp_port
        smtp_user = settings.smtp_username
        smtp_password = settings.smtp_password
        if not smtp_host or not smtp_user or not smtp_password:
            return False

        msg = MIMEMultipart()
        msg['From'] = smtp_user
        msg['To'] = settings.admin_email
        msg['Subject'] = subject or 'New portfolio contact message'
        body = (
            f'Name: {name}\n'
            f'Email: {email}\n'
            f'Subject: {subject}\n\n'
            f'{message}'
        )
        msg.attach(MIMEText(body, 'plain'))

        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.send_message(msg)
        return True
    except Exception:
        return False
