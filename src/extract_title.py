

def extract_title(markdown: str) -> str:
    lines: list[str] = markdown.split("\n")
    for line in lines:
        count: int = len(line) - len(line.lstrip("#"))
        if count != 1:
            continue
        else:
            return line.lstrip("#").strip()
    raise Exception(f"Error: no h1 found")