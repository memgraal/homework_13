def normalize_tag(text: str) -> str:
    tag: str = text.strip()
    if not tag:
        raise ValueError("Tag must not be empty")
    return tag.lower()
