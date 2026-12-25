from urllib.parse import urlsplit
from bs4 import BeautifulSoup, Tag

def normalize_url(input_url: str) -> str:
    split_result = urlsplit(input_url)
    normalized = split_result.netloc + split_result.path
    return normalized

def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")

    if isinstance(h1, Tag) and h1.get_text(strip=True):
        return h1.get_text(" ", strip=True)
    else:
        h2 = soup.find("h2")
        if isinstance(h2, Tag) and h2.get_text(strip=True):
            return h2.get_text(" ", strip=True)
        else:
            return ""

def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main")
    main_p = main.find("p") if isinstance(main, Tag) else None

    if isinstance(main_p, Tag) and main_p.get_text(strip=True):
        return main_p.get_text(" ", strip=True)
    else:
        p = soup.find("p")
        if isinstance(p, Tag) and p.get_text(strip=True):
            return p.get_text(" ", strip=True)
        else:
            return ""