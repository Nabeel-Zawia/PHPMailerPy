# PHPMailerPy — A Lightweight Python Mailer Inspired by PHPMailer

**PHPMailerPy** is a simple yet powerful Python class that lets you send emails with ease — including HTML messages, attachments, CC/BCC, custom headers, and more — using plain SMTP.  
It’s designed as a *Pythonic port* of the famous **PHPMailer** from PHP, featuring a clean chainable API and minimal dependencies.

---

## Features

- Simple, chainable interface  
- Supports **SMTP / SSL / TLS**  
- HTML + Plain Text message bodies  
-  **Attachments**, **CC**, **BCC**, and **Reply-To**  
-  Custom headers  
-  Debug logging mode  
-  Graceful error handling via custom exception class  
-  Pure standard library (no external dependencies!)

---

## Installation

Just copy the `php_mailer_py.py` file into your project — no dependencies required.

```bash
# Clone the repository
git clone https://github.com/Nabeel-Zawia/PHPMailerPy.git
```


## Usage Example

```Python
from php_mailer_py import PHPMailerPy, PHPMailerPyError

try:
    mail = (
        PHPMailerPy(debug=True)
        .is_smtp(
            host="smtp.gmail.com",
            port=587,
            username="youremail@gmail.com",
            password="your_app_password",
            use_tls=True
        )
        .set_from("youremail@gmail.com", "Your Name")
        .add_address("recipient@example.com", "Recipient Name")
        .add_cc("copy@example.com")
        .add_bcc("hidden@example.com")
        .subject("Hello from PHPMailerPy!")
        .body(
            plain="This is a plain text version of the message.",
            html="<h2>Hello!</h2><p>This is an <b>HTML</b> email sent via <i>PHPMailerPy</i>.</p>"
        )
        .add_attachment("example.pdf")
        .send()
    )

    print("Email sent successfully!")

except PHPMailerPyError as e:
    print(f"Failed to send email: {e}")
```

## Configuration

- You can configure SMTP easily using:

```Python