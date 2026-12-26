from src.ingestion.nvd_data import extract_documents

# testing extracting a valid document
def test_extract_valid_document():
    sample_data = {
        "vulnerabilities": [
            {
                "cve": {
                    "id": "CVE-2026-0001",
                    "descriptions": [
                        {
                            "lang": "en",
                            "value": "A network vulnerability"
                        }
                    ],
                    "published": "2026-01-01",
                    "references": [
                        {
                            "url": "https://example.com"
                        }
                    ]

                }
            }
        ]
    }

    documents = extract_documents(sample_data)

    assert len(documents) == 1
    assert documents[0]["document_id"] == "CVE-2026-0001"
    assert documents[0]["text"] == "A network vulnerability"
    assert documents[0]["source"] == "NVD"
    assert documents[0]["references"] == ["https://example.com"]


# testing empty API response
def test_empty_api_response():
    documents = extract_documents({})
    assert documents == []


# testing a document that has no description
def test_missing_description():
    sample_data = {
        "vulnerabilities": [
            {
                "cve": {
                    "id": "CVE-2026-0002",
                    "descriptions": []
                }
            }
        ]
    }

    documents = extract_documents(sample_data)
    assert documents == []


# testing a document that has no cve id
def test_missing_identifier():
    sample_data = {
        "vulnerabilities": [
            {
                "cve": {
                    "descriptions": [
                        {
                            "lang": "en",
                            "value": "Example vulnerability"
                        }
                    ]
                }
            }
        ]
    }

    documents = extract_documents(sample_data)
    assert documents == []