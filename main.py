import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class EmailService:
    def __init__(self, host, port, username, password):
        self.host = host
        self.port = port
        self.username = username
        self.password = password

    def send_email(self, recipient, subject, template, **kwargs):
        msg = MIMEMultipart()
        msg['From'] = self.username
        msg['To'] = recipient
        msg['Subject'] = subject

        body = template.format(**kwargs)
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(self.host, self.port)
        server.starttls()
        server.login(self.username, self.password)
        server.sendmail(self.username, recipient, msg.as_string())
        server.quit()

# Misol:
email_service = EmailService('smtp.gmail.com', 587, 'your_email@gmail.com', 'your_password')
email_service.send_email('recipient_email@example.com', 'Test Email', 'Hello, {name}!', name='John Doe')
```

Kodda quyidagilar mavjud:

*   `EmailService` klassi yaratildi, u email xizmati uchun wrapper rolini o'ynaydi.
*   `__init__` metodida email xizmati uchun zarur ma'lumotlar (host, port, username, password) saqlanadi.
*   `send_email` metodida email yuborish uchun zarur ma'lumotlar (recipient, subject, template) beriladi.
*   `send_email` metodida email yuborish uchun quyidagilar amalga oshiriladi:
    *   Emailning mavzusi va uning matni yaratiladi.
    *   Email yuborish uchun server yaratiladi.
    *   Serverga login qilinadi.
    *   Email yuboriladi.
    *   Serverdan chiqish amalga oshiriladi.
