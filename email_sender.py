import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Sender's email credentials
sender_email = "shenethra12@gmail.com"
app_password = "bczfucihhmhlaaqq"

def otp_sender(otp, target_email):
    # Create a new message for each email
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = target_email
    message["Subject"] = "Eco Guard -- Detection of illegal garbage Detection using Computer Vision and Deep Learning"

    # Add body to email
    body = str(otp)
    message.attach(MIMEText(body, "plain"))

    # Connect to SMTP server
    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(sender_email, app_password)
    server.sendmail(sender_email, target_email, message.as_string())
    server.quit()

    print("Email sent successfully to", target_email)
