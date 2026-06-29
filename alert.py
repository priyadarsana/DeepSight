import smtplib
from email.mime.text import MIMEText


def send_email_alert(sender_email, sender_password, receiver_email, detections):
    try:
        body = "DeepSight detected:\n" + "\n".join(
            [f"{d['label']} - {int(d['confidence'] * 100)}%" for d in detections]
        )

        msg = MIMEText(body)
        msg["Subject"] = "DeepSight Alert"
        msg["From"] = sender_email
        msg["To"] = receiver_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver_email, msg.as_string())

        return True, "Email sent successfully"
    except Exception as e:
        return False, str(e)
