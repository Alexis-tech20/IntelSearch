import json
import pandas as pd
from collections import Counter
from pathlib import Path 

# finding the dataset
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "data" / "processed" / "nvd_processed.json"

# load
with DATA_PATH.open("r", encoding = "utf-8") as file:
    documents = json.load(file)

# convert
df = pd.DataFrame(documents)


total_documents = len(df)
unique_documents = df["document_id"].nunique()
duplicate_ids = df["document_id"].duplicated().sum()
average_tokens = df["token_count"].mean()
shortest_document = df["token_count"].min()
longest_document = df["token_count"].max()

print("\nDataset")
print()
print(f"Total Documents: {total_documents}")
print(f"Unique Documents: {unique_documents}")
print(f"Duplicate IDs: {duplicate_ids}")
print(f"Average Tokens Per Document: {average_tokens:.2f}")
print(f"Shortest Document: {shortest_document} tokens")
print(f"Longest Document: {longest_document} tokens")

# collect every token
all_tokens = []

for document in documents:
    for token in document["tokens"]:
        all_tokens.append(token)

# getting all unique tokens
vocabulary = set(all_tokens)

print(f"Total tokens: {len(all_tokens)}")
print(f"Vocabulary size: {len(vocabulary)}")

# counts how many times a word appears
word_counts = Counter(all_tokens)

# display the 15 most common words
print("\nTop 15 Most Common Terms")

for word, count in word_counts.most_common(15):
    print(f"{word:<25} {count}")