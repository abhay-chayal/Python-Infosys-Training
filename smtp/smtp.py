import os
import smtplib
from email.message import EmailMessage

sender = "chayalabhay123@gmail.com"          # full Gmail address
receiver = "chayalabhi@gmail.com"       # full address
password = os.environ["GMAIL_APP_PASSWORD"]  # 16 chars, no spaces

msg = EmailMessage()
msg["Subject"] = "Test email"
msg["From"] = sender
msg["To"] = receiver
msg.set_content("Hello from Python!")

try:
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.set_debuglevel(1)   # prints the SMTP conversation; remove once it works
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(sender, password)
        server.send_message(msg)
    print("Email sent successfully")
except smtplib.SMTPAuthenticationError as e:
    print("Login rejected:", e.smtp_code, e.smtp_error)
except smtplib.SMTPServerDisconnected as e:
    print("Server dropped the connection:", e)