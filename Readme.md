# PHPMailerPy - A Lightweight Python Mailer Inspired by PHPMailer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen)
![Dependencies](https://img.shields.io/badge/Dependencies-None-lightgrey)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-blueviolet)

**PHPMailerPy** is a simple yet powerful Python class that lets you send emails with ease - including HTML messages, attachments, CC/BCC, custom headers, and more using plain SMTP.  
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

Just copy the `php_mailer_py.py` file into your project - no dependencies required.

```bash
# Clone the repository
git clone https://github.com/Nabeel-Zawia/PHPMailerPy.git
```

---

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

---

## Configuration

- You can configure SMTP easily using:

```Python
.is_smtp(host, port=None, username=None, password=None, use_ssl=False, use_tls=True, timeout=60)
```

<table>
  <tr>
    <th>Parameter</th>
    <th>Description</th>
  </tr>
  <tr>
    <td><b>host</b></td>
    <td>SMTP server hostname (e.g. <code>smtp.gmail.com</code>)</td>
  </tr>
  <tr>
    <td><b>port</b></td>
    <td>SMTP port (defaults to 465 for SSL, 587 for TLS, or 25 for plain)</td>
  </tr>
  <tr>
    <td><b>username</b></td>
    <td>SMTP username (optional if open relay)</td>
  </tr>
  <tr>
    <td><b>password</b></td>
    <td>SMTP password or app password</td>
  </tr>
  <tr>
    <td><b>use_ssl</b></td>
    <td>Use SSL directly <i>(default: False)</i></td>
  </tr>
  <tr>
    <td><b>use_tls</b></td>
    <td>Upgrade to TLS after connecting <i>(default: True)</i></td>
  </tr>
  <tr>
    <td><b>timeout</b></td>
    <td>Connection timeout in seconds</td>
  </tr>
</table>

---

## Attachments

- Attach files easily using:

```Python
.add_attachment("path/to/file.pdf")
```
It automatically detects the MIME type.

- You can also rename attachments:

```Python
.add_attachment("path/to/image.png", filename="photo.png")
```

---

## Headers and Reply-To

- Add custom headers or reply addresses:

```Python
.add_reply_to("support@example.com", "Support Team")
.add_header("X-Custom-Header", "CustomValue")
```

---

## Debugging

- Enable verbose SMTP debug logs:

```Python
PHPMailerPy(debug=True)
```
This prints all connection and SMTP events to the console, great for testing.

---

## Error Handling

- All errors raise a **PHPMailerPyError**, so you can catch them cleanly:

```Python
try:
    mail.send()
except PHPMailerPyError as e:
    print("Error:", e)
```

---

## Class Overview

<table>
  <tr>
    <th>Method</th>
    <th>Description</th>
  </tr>
  <tr>
    <td><code>is_smtp()</code></td>
    <td>Configure SMTP credentials and connection</td>
  </tr>
  <tr>
    <td><code>set_from(email, name=None)</code></td>
    <td>Set the sender</td>
  </tr>
  <tr>
    <td><code>add_address(email, name=None)</code></td>
    <td>Add main recipient</td>
  </tr>
  <tr>
    <td><code>add_cc(email, name=None)</code></td>
    <td>Add CC recipient</td>
  </tr>
  <tr>
    <td><code>add_bcc(email, name=None)</code></td>
    <td>Add BCC recipient</td>
  </tr>
  <tr>
    <td><code>add_reply_to(email, name=None)</code></td>
    <td>Set reply-to</td>
  </tr>
  <tr>
    <td><code>subject(text)</code></td>
    <td>Set email subject</td>
  </tr>
  <tr>
    <td><code>body(plain=None, html=None)</code></td>
    <td>Set plain and/or HTML content</td>
  </tr>
  <tr>
    <td><code>add_attachment(path, filename=None)</code></td>
    <td>Attach files</td>
  </tr>
  <tr>
    <td><code>add_header(name, value)</code></td>
    <td>Add custom headers</td>
  </tr>
  <tr>
    <td><code>send()</code></td>
    <td>Build and send the message</td>
  </tr>
</table>

---

## Future Plans

1. Inline image embedding
2. Type hints and async support
3. PyPI package release
4. Advanced error subclasses

---

## License 

This project is released under the MIT License.
Feel free to use, modify, and share attribution appreciated ❤️

---

## Inspiration

Built as a Python alternative to the classic PHPMailer,
for developers who want a simple, dependency-free solution for sending emails in Python projects.