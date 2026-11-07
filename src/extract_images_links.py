import re

def extract_markdown_images(text: str) -> list[tuple]:
    if text == "" or text == None:
        raise Exception("Invalid input: string empty or None")
    if not isinstance(text, str):
        raise Exception("Invalid input: input is not a string")
    matches: list[tuple] = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple]:
    if text == "" or text == None:
        raise Exception("Invalid input: string empty or None")
    if not isinstance(text, str):
        raise Exception("Invalid input: input is not a string")
    matches: list[tuple] = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

