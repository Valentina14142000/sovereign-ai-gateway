import re


class PIIGuardrail:

  def __init__(self):
    # Standard regex patterns for enterprise PII detection
    self.patterns = {
        "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
        "PHONE": (
            r"\b(?:\+?(\d{1,3}))?[-. (]*(\d{3})[-. )]*(\d{3})[-. ]*(\d{4})\b"
        ),
        "CREDIT_CARD": (
            r"\b(?:\d[ -]*?){13,16}\b"
        ),  # Simplified pattern for card-like sequences
    }

  def inspect_and_redact(self, text: str) -> tuple[str, list[str]]:
    redacted_text = text
    detected_violations = []

    for pii_type, pattern in self.patterns.items():
      matches = re.findall(pattern, redacted_text)
      if matches:
        detected_violations.append(pii_type)
        redacted_text = re.sub(pattern, f"[REDACTED_{pii_type}]", redacted_text)

    is_safe = len(detected_violations) == 0
    return redacted_text, detected_violations