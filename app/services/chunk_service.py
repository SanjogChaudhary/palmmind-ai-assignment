def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50
) -> list[str]:
    chunks = []
    step = chunk_size - overlap

    for i in range(0, len(text), step):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks

def sentence_chunk(text: str) -> list[str]:
    sentences = text.split(".")

    chunks = []

    for sentence in sentences:
        sentence = sentence.strip()

        if sentence:
            chunks.append(sentence + ".")

    return chunks