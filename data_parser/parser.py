"""String and data formatting utilities."""

def slugify(text: str) -> str:
    """Convert a string into a URL-friendly slug."""
    import re
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    return text

def parse_key_value(pairs_str: str) -> dict:
    """
    Parse a string of key=value pairs separated by commas.
    Example:
        'name=John, age=30, status="active, verified"'
    Returns:
        {'name': 'John', 'age': '30', 'status': 'active, verified'}

    BUG NOTE:
    Currently, this function does a simple split on comma: pairs_str.split(',')
    which breaks if a quoted value contains a comma or if values have whitespace!
    """
    result = {}
    if not pairs_str or not pairs_str.strip():
        return result

    # BUGGY IMPLEMENTATION:
    parts = pairs_str.split(",")
    for part in parts:
        if "=" in part:
            k, v = part.split("=", 1)
            result[k.strip()] = v.strip().strip('"').strip("'")
    return result
