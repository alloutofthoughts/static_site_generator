
def markdown_to_blocks(markdown: str) -> list[str]:

    raw_blocks: list = markdown.split("\n\n")
    clean_blocks: list = []

    for block in raw_blocks:
        stripped = block.strip()
        clean = stripped.strip("\n")
        if not clean.strip():
            continue
        else:
            clean_blocks.append(clean)

    return clean_blocks
    