import re
def validate_message(message):
    if not message or len(message)>4000: raise ValueError("Message is empty or exceeds the maximum length")
    if "\\x00" in message: raise ValueError("Invalid control character")
def authorize_approval(scopes,actor):
    if "support:refund:approve" not in scopes or not actor or actor in {"anonymous","demo-customer"}:
        raise PermissionError("Privileged approval scope and actor required")
def safe_log_text(value):
    value=re.sub(r"[\\w.+-]+@[\\w.-]+\\.[A-Za-z]{2,}","[REDACTED_EMAIL]",value)
    return re.sub(r"\\b\\+?[0-9][0-9 .()-]{7,}[0-9]\\b","[REDACTED_PHONE]",value)
