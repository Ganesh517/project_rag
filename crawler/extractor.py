from bs4 import BeautifulSoup


def extract_text(html: str) -> str:
    """Extract clean text from HTML"""
    soup = BeautifulSoup(html, "html.parser")

    # Remove unwanted elements
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    # Get text
    text = soup.get_text(separator="\n")

    # Clean extra whitespace
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    return "\n".join(lines)


def extract_title(html: str) -> str:
    """Extract page title"""
    soup = BeautifulSoup(html, "html.parser")

    if soup.title:
        return soup.title.string.strip()

    return "No Title"