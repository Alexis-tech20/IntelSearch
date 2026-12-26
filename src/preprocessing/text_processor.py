import json
import re
import unicodedata
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DATA_PATH = (
    PROJECT_ROOT / "data" / "raw" / "nvd_documents.json"
)

PROCESSED_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "nvd_processed.json"
)

# removed words
STOP_WORDS = {
    "a", "an", "the", "and", "or",
    "of", "to", "in", "on", "at",
    "for", "by", "with", "from",
    "is", "are", "was", "were",
    "be", "been", "being",
    "this", "that", "these", "those",
    "it", "its", "as"
}

def normalization(text):
    text = unicodedata.normalize("NFKC", text)
    text = text.lower()
    text = re.sub(r"\s+", " ", text) # replacing spaces with a single space
    return text.strip()


def tokenization(text):
    pattern = r"[a-z0-9]+(?:[._'/-][a-z0-9]+)*" # breaking into individual tokens
    tokens = re.findall(pattern, text)
    return tokens


def remove_stop_words(tokens):
    filtered_tokens = []

    # taking out common/stop words
    for token in tokens:
        if token not in STOP_WORDS:
            filtered_tokens.append(token)

    return filtered_tokens



def preprocess_text(text):
    #preprocessing steps
    normalized_text = normalization(text)
    tokens = tokenization(normalized_text)
    filtered_tokens = remove_stop_words(tokens)
    return filtered_tokens


def load_documents():
    with RAW_DATA_PATH.open("r", encoding = "utf-8") as file:
        documents = json.load(file)

    return documents


def process_documents(documents):
    processed_documents = []

    for document in documents:
        tokens = preprocess_text(document["text"])

        processed_document = {
            **document,
            "tokens": tokens,
            "token_count": len(tokens),
            "processed_text": " ".join(tokens)
        }

        processed_documents.append(processed_document)

    return processed_documents

def save_processed_documents(documents):

    PROCESSED_DATA_PATH.parent.mkdir(
        parents = True,
        exist_ok = True
    )

    # saving to json
    with PROCESSED_DATA_PATH.open("w", encoding = "utf-8") as file:
        json.dump(
            documents,
            file,
            indent = 4,
            ensure_ascii = False
        )

    print(f"Processed {len(documents)} documents.")
    print(f"Location: {PROCESSED_DATA_PATH}")


def main():
    print("Loading Raw Documents...")
    documents = load_documents()

    print("Preprocessing documents...")
    processed_documents = process_documents(documents)

    print("Saving Processed Documents...")
    save_processed_documents(processed_documents)

    print("Preprocessing Completed!")


if __name__ == "__main__":
    main()