import os
import json
from crawler.crawler import get_all_links, fetch_html
from crawler.extractor import extract_text, extract_title
from crawler.models import Document


OUTPUT_DIR = "data/processed"


def save_document(doc: Document, index: int):
    """Save document as JSON file"""

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    file_path = os.path.join(OUTPUT_DIR, f"doc_{index}.json")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(doc.model_dump_json(indent=4))


def run_ingestion():
    print("Starting ingestion pipeline...")

    # Step 1: Get all links
    # links = get_all_links()
    
    links = [
    "https://docs.python.org/3/tutorial/index.html",
    "https://docs.python.org/3/tutorial/introduction.html",
    "https://docs.python.org/3/tutorial/controlflow.html",
    "https://docs.python.org/3/tutorial/datastructures.html",
    "https://docs.python.org/3/tutorial/modules.html",
    "https://docs.python.org/3/tutorial/inputoutput.html",
    "https://docs.python.org/3/tutorial/errors.html",
    "https://docs.python.org/3/tutorial/classes.html",
    "https://docs.python.org/3/tutorial/stdlib.html",
    "https://docs.python.org/3/tutorial/stdlib2.html",
    "https://docs.python.org/3/tutorial/venv.html",
    "https://docs.python.org/3/tutorial/whatnow.html",
    "https://docs.python.org/3/library/functions.html",
    "https://docs.python.org/3/library/stdtypes.html",
    "https://docs.python.org/3/reference/index.html"
    ]
    print(f" Total links found: {len(links)}")

    # Optional: limit for testing
    # links = links[:10]

    success = 0
    failed = 0

    for i, url in enumerate(links):
        print(f"\nProcessing {i + 1}/{len(links)}: {url}")

        try:
            # Step 2: Fetch HTML
            html = fetch_html(url)

            if not html:
                failed += 1
                continue

            # Step 3: Extract content
            text = extract_text(html)
            title = extract_title(html)

            if not text.strip():
                print(" Empty content, skipping...")
                failed += 1
                continue

            # Step 4: Create Document
            doc = Document(
                title=title,
                url=url,
                content=text
            )

            # Step 5: Save JSON
            save_document(doc, i)

            success += 1

        except Exception as e:
            print(f" Error processing {url}: {e}")
            failed += 1

    print("\n Ingestion completed!")
    print(f" Success: {success}")
    print(f" Failed: {failed}")


if __name__ == "__main__":
    run_ingestion()