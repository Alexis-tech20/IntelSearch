from src.preprocessing.text_processor import(
    normalization,
    tokenization,
    remove_stop_words,
    preprocess_text,
    process_documents
)

# testing lowercase and extra spaces
def test_normalization():
    result = normalization("    NETwork     secURITY   ")
    assert result == "network security"

# testing breaking text into tokens
def test_tokenization():
    result = tokenization("network security vulnerability")

    assert result == [
        "network",
        "security",
        "vulnerability"
    ]

# testing removing common words
def test_remove_stop_words():
    tokens = ["the", "vulnerability", "is", "found"]
    result = remove_stop_words(tokens)
    assert result == ["vulnerability", "found"]

# testing to keep cve ids together
def test_preserve_cve_identifier():
    result = preprocess_text("CVE-2025-12345")
    assert result == ["cve-2025-12345"]

# testing to keep software versions together
def test_preserve_software_version():
    result = preprocess_text("OpenSSL 3.0.1")
    assert result == ["openssl", "3.0.1"]

# testing to make sure "not" is kept
def test_preserve_negation():
    result = preprocess_text("The system is not bad")
    assert result == [
        "system",
        "not", 
        "bad"
    ]

# testing empty text
def test_empty_text():
    result = preprocess_text("")
    assert result == []

# testing taking out unnecessary punctuation
def test_punctuation():
    result = preprocess_text("Network, security! Vulnerability.")
    assert result == [
        "network", 
        "security",
        "vulnerability"
    ]

# testing processing a full document
def test_process_documents():
    documents = [
        {
            "document_id": "test-1",
            "text": "The network is secure"
        }
    ]

    result = process_documents(documents)
    assert result[0]["tokens"] == ["network", "secure"]
    assert result[0]["token_count"] == 2
    assert result[0]["processed_text"] == "network secure"
    assert result[0]["text"] == "The network is secure"
    assert result[0]["document_id"] == "test-1"