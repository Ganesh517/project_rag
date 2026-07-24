import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "https://docs.ray.io/en/latest/"


def get_all_links():
    """Collect all internal documentation links"""
    visited = set()
    to_visit = [BASE_URL]
    all_links = set()

    while to_visit:
        url = to_visit.pop()

        if url in visited:
            continue

        print(f"Crawling: {url}")
        visited.add(url)

        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")

            for a_tag in soup.find_all("a", href=True):
                href = a_tag["href"]

                full_url = urljoin(BASE_URL, href)

                # Only keep Ray docs links
                if full_url.startswith(BASE_URL):
                    if full_url not in visited:
                        to_visit.append(full_url)

                    all_links.add(full_url)

        except Exception as e:
            print(f"Error crawling {url}: {e}")

    return list(all_links)


def fetch_html(url: str) -> str:
    """Fetch raw HTML from a page"""
    try:
        response = requests.get(url, timeout=10)
        return response.text
    except Exception as e:
        print(f"Failed to fetch {url}: {e}")
        return ""