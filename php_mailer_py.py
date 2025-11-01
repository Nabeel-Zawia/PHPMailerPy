# ph_mailer_py.py
import smtplib
import ssl
import mimetypes
import os
from email.message import EmailMessage
from email.utils import formataddr

class PHPMailerPyError(Exception):
    pass

class PHPMailerPy:
    def __init__(self, debug=False):
        self.debug = debug
        # SMTP settings
        self._host = None
        self._port = None
        self._username = None
        self._password = None
        self._use_ssl = False
        self._use_tls = False
        self._timeout = 60

        # Message components
        self._from = None        # tuple: (name, email) or str email
        self._reply_to = None
        self._to = []            # list of (name, email) or str
        self._cc = []
        self._bcc = []
        self._subject = ""
        self._html_body = None
        self._plain_body = None
        self._attachments = []   # list of (path, filename, maintype, subtype)

        # Message headers
        self._headers = {}

    # --- SMTP config ---
    def is_smtp(self, host, port=None, username=None, password=None, use_ssl=False, use_tls=True, timeout=60):
        self._host = host
        self._port = port
        self._username = username
        self._password = password
        self._use_ssl = use_ssl
        self._use_tls = use_tls
        self._timeout = timeout
        return self

    # --- Message setters (chainable) ---
    def set_from(self, email, name=None):
        self._from = (name, email) if name else email
        return self

    def add_address(self, email, name=None):
        self._to.append((name, email) if name else email)
        return self

    def add_cc(self, email, name=None):
        self._cc.append((name, email) if name else email)
        return self

    def add_bcc(self, email, name=None):
        self._bcc.append((name, email) if name else email)
        return self

    def add_reply_to(self, email, name=None):
        self._reply_to = (name, email) if name else email
        return self

    def subject(self, subj):
        self._subject = subj
        return self

    def body(self, plain=None, html=None):
        """Set plain and/or html body. Provide at least one."""
        self._plain_body = plain
        self._html_body = html
        return self

    def add_attachment(self, path, filename=None):
        if not os.path.isfile(path):
            raise PHPMailerPyError(f"Attachment file not found: {path}")
        filename = filename or os.path.basename(path)
        ctype, encoding = mimetypes.guess_type(path)
        if ctype is None:
            ctype = "application/octet-stream"
        maintype, subtype = ctype.split("/", 1)
        self._attachments.append((path, filename, maintype, subtype))
        return self

    def add_header(self, name, value):
        self._headers[name] = value
        return self

    # --- internal helpers ---
    def _format_addr(self, addr):
        if isinstance(addr, tuple):
            name, email = addr
            return formataddr((name or "", email))
        return addr

    def _gather_recipients(self):
        recipients = []
        def to_emails(lst):
            for a in lst:
                yield a[1] if isinstance(a, tuple) else a
        recipients.extend(to_emails(self._to))
        recipients.extend(to_emails(self._cc))
        recipients.extend(to_emails(self._bcc))
        return list(dict.fromkeys(recipients))  # unique preserve order

    def _build_message(self):
        if not self._from:
            raise PHPMailerPyError("From address not set.")
        if not (self._to or self._cc or self._bcc):
            raise PHPMailerPyError("No recipients specified.")
        if not (self._plain_body or self._html_body):
            raise PHPMailerPyError("Message body empty; set plain or html body.")

        msg = EmailMessage()
        # From
        if isinstance(self._from, tuple):
            msg["From"] = self._format_addr(self._from)
        else:
            msg["From"] = self._from

        # To / CC headers
        if self._to:
            msg["To"] = ", ".join([self._format_addr(a) for a in self._to])
        if self._cc:
            msg["Cc"] = ", ".join([self._format_addr(a) for a in self._cc])

        if self._reply_to:
            msg["Reply-To"] = self._format_addr(self._reply_to)

        msg["Subject"] = self._subject or ""

        for k, v in self._headers.items():
            msg[k] = v

        # Body: prefer plain + html (alternative)
        if self._plain_body and self._html_body:
            msg.set_content(self._plain_body)
            msg.add_alternative(self._html_body, subtype="html")
        elif self._html_body:
            # include a minimal plain fallback
            msg.set_content("This message is HTML-only. Please view in an HTML-capable client.")
            msg.add_alternative(self._html_body, subtype="html")
        else:
            msg.set_content(self._plain_body)

        # Attachments
        for path, filename, maintype, subtype in self._attachments:
            with open(path, "rb") as f:
                data = f.read()
            msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=filename)

        return msg

    # --- send ---
    def send(self):
        msg = self._build_message()
        recipients = self._gather_recipients()
        host = self._host or "localhost"
        port = self._port
        username = self._username
        password = self._password

        # Default ports
        if not port:
            if self._use_ssl:
                port = 465
            else:
                port = 587 if self._use_tls else 25

        if self.debug:
            print(f"[PHPMailerPy] connecting to {host}:{port} ssl={self._use_ssl} tls={self._use_tls}")

        try:
            if self._use_ssl:
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL(host, port, timeout=self._timeout, context=context) as server:
                    if username:
                        server.login(username, password)
                    server.send_message(msg, from_addr=msg["From"], to_addrs=recipients)
            else:
                with smtplib.SMTP(host, port, timeout=self._timeout) as server:
                    if self.debug:
                        server.set_debuglevel(1)
                    if self._use_tls:
                        server.starttls(context=ssl.create_default_context())
                    if username:
                        server.login(username, password)
                    server.send_message(msg, from_addr=msg["From"], to_addrs=recipients)
            if self.debug:
                print("[PHPMailerPy] message sent")
            return True
        except Exception as e:
            raise PHPMailerPyError(f"Failed to send message: {e}") from e
