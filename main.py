import argparse

from src.ingestion.nvd_data import(
    get_cves, 
    extract_documents,
    save_documents
)

from src.preprocessing.text_processor import(
    load_documents,
    process_documents,
    save_processed_documents
)

# collecting new documents from API
def collect_data(limit):
    print("\nCollecting Cybersecurity Documents...")
    data = get_cves(limit = limit)
    documents = extract_documents(data)

    if not documents:
        raise RuntimeError("No Valid Documents Were Retrieved.")

    save_documents(documents)

    return documents

# process collected data
def preprocess_data(documents):

    print("\nPreprocessing Documents...")

    processed_documents = process_documents(documents)

    save_processed_documents(processed_documents)

    return processed_documents


def main():
    # arguments
    parser = argparse.ArgumentParser(
        description = "IntelSearch Data Pipeline"
    )

    parser.add_argument(
        "--limit",
        type = int,
        default = 100,
        help = "Number of Vulnerability Records to Request"
    )

    parser.add_argument(
        "--local",
        action = "store_true",
        help = "Use Previously Collected Local Documents"
        )

    args = parser.parse_args()

    # making sure limit is between 1 and 2000
    if not 1 <= args.limit <= 2000:
        parser.error("--Limit Must Be Between 1 and 2000")

    print("=" * 50)
    print("IntelSearch")
    print("Smart Search Assistant")
    print("=" * 50)

    print("System Initialized Successfully.")

    # choose between local and API data
    if args.local:
        documents = load_documents()
    else:
        documents = collect_data(args.limit)

    # looking at availability
    if not documents:
        raise RuntimeError("No Documents Available.")

    # processed
    proccessed_documents = preprocess_data(documents)

    # total number of tokens
    total_tokens = 0

    for document in proccessed_documents:
        total_tokens += document["token_count"]

    # average number of tokens
    average_tokens = 0

    if proccessed_documents:
        average_tokens = total_tokens / len(proccessed_documents)

    print("\nPipeline Statistics")
    print("-" * 50)

    print(f"Documents: {len(proccessed_documents)}")
    print(f"Total tokens: {total_tokens}")
    print(f"Avergae tokens: {average_tokens:.2f}")

    print("\nPipeline Successfully Completed!")
    

if __name__ == "__main__":
    main()