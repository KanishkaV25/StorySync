
from core.ingestor import load_document, chunk_document
from core.extractor import extract_chunk
from core.merger import merge_extractions

import json
import time


def process_story(
    file_path,
    output_path="output/story_bible.json"
):

    text = load_document(
        file_path
    )

    chunks = chunk_document(
        text
    )

    all_results = []

    for chunk in chunks:

        try:

            result = extract_chunk(
                chunk["text"]
            )

            all_results.append(
                result
            )

        except Exception as e:

            print(
                f"Extraction Failed: {e}"
            )

        # Hackathon mode
        # Change back later if needed

        if chunk["chunk_id"] < len(chunks) - 1:

            time.sleep(5)

    story_bible = merge_extractions(
        all_results
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            story_bible,
            f,
            indent=2,
            ensure_ascii=False
        )

    return story_bible


if __name__ == "__main__":

    story_bible = process_story(
        "data/sample.txt"
    )

    print(
        json.dumps(
            story_bible,
            indent=2
        )[:2000]
    )

