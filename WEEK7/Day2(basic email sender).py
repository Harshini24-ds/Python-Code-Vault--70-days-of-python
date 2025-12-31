import smtplib
from email.message import EmailMessage

# 1️⃣ User inputs
message_body = input("Enter message: ")
recipient = input("Enter recipient email: ")
subject = input("Enter subject: ")
sender_email = input("Enter your email: ")
app_password = input("Enter your app password: ")  # Gmail app password

# 2️⃣ Create EmailMessage object
msg = EmailMessage()
msg['Subject'] = subject
msg['From'] = sender_email
msg['To'] = recipient
msg.set_content(message_body)

# 3️⃣ Send email
try:
    with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
        smtp.starttls()  # Secure connection
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)
    print("✅ Email sent successfully!")
except Exception as e:
    print("❌ Failed to send email:", e)

