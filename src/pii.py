import hashlib
import re


def mask_email(value: str | None) -> str | None:
    if not value or "@" not in str(value):
        return value
    local, _, domain = str(value).partition("@")
    return f"{local[:1]}***@{domain.lower()}"


def mask_mpan(value: str | None) -> str | None:
    if value is None:
        return None
    digits = re.sub(r"\D", "", str(value))
    if len(digits) < 4:
        return "***"
    digest = hashlib.sha256(digits.encode("utf-8")).hexdigest()[:12]
    return f"mpan_{digest}"
