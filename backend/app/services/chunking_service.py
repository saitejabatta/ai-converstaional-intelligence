from typing import List, Dict


def chunk_transcript(transcript: str) -> List[Dict]:
    """
    Chunk transcript by semantic paragraphs
    """

    paragraphs = [
        p.strip()
        for p in transcript.split("\n\n")
        if p.strip()
    ]

    chunks = []

    for idx, paragraph in enumerate(paragraphs):

        chunks.append({
            "chunk_id": idx + 1,
            "text": paragraph
        })

    return chunks