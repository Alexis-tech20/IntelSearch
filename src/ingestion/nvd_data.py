import json
from pathlib import Path
import requests

NVD_API = "https://services.nvd.nist.gov/rest/json/cves/2.0"
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" /"nvd_documents.json"

# get vulnerability data from API
def get_cves(limit = 100):

    params = {
        "resultsPerPage": limit,  # how many records
        "startIndex": 0            
    }

    # 60 sec for response
    response = requests.get(
        NVD_API,
        params = params,
        timeout = 60
    )

    response.raise_for_status()  # stop if request failed

    return response.json()  


def extract_documents(data):

    documents = []
    vulnerabilities = data.get("vulnerabilities", [])

    for item in vulnerabilities:
        cve = item.get("cve", {})
        cve_id = cve.get("id")

        # English description
        description = ""

        for entry in cve.get("descriptions", []):
            if entry.get("lang") == "en":
                description = entry.get("value", "")
                break
                                        
        # Skip if it has no description or ID
        if not cve_id or not description.strip():
            continue

        # Collect reference links
        links = []

        for ref in cve.get("references", []):
            url = ref.get("url")
            if url:
                links.append(url)

        # data tranfering
        document = {
            "document_id": cve_id,
            "title": cve_id,
            "text": description,
            "source": "NVD",
            "source_identifier": cve.get("sourceIdentifier"),
            "published_date": cve.get("published"),
            "modified_date": cve.get("lastModified"),
            "url": f"https://nvd.nist.gov/vuln/detail/{cve_id}",
            "references": links
            
        }

        documents.append(document)

    return documents


def save_documents(documents):

    # make folder if it doesnt exist
    RAW_DATA_PATH.parent.mkdir(
        parents= True,
        exist_ok = True
    )

    # open and save 
    with RAW_DATA_PATH.open("w", encoding = "utf-8") as file:
        json.dump(
            documents,
            file,
            indent = 4,
            ensure_ascii = False
        )

    print(f"Saved {len(documents)} documents.")
    print(f"Location: {RAW_DATA_PATH}")


def main():
    print("Connecting to NVD API...")
    data = get_cves(limit = 100) 

    print("Extracting documents...")
    documents = extract_documents(data)

    if not documents:
        raise RuntimeError("No valid documents were retrieved.")

    print("Saving documents...")
    save_documents(documents)

    print("Data Collection Completed!")


if __name__ == "__main__":
    main()