def is_palindrome(text: str) -> bool:
    clean = "".join(c.lower() for c in text if c.isalnum())
    return clean == clean[::-1]