from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict
import requests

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

def get_urls_from_html(html: str, base_url: str) -> list[str]:
    urls = []
    soup = BeautifulSoup(html, "html.parser")
    a_list = soup.find_all("a")
    for a in a_list:
        href = a.get("href")
        if href:
            url = urljoin(base_url, href)
            urls.append(url)
    return urls

def get_images_from_html(html: str, base_url: str) -> list[str]:
    images = []
    soup = BeautifulSoup(html, "html.parser")
    image_list = soup.find_all("img")
    for image in image_list:
        src = image.get("src")
        if src:
            image_url = urljoin(base_url, src)
            images.append(image_url)
    return images

class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]

def extract_page_data(html: str, page_url: str) -> PageData:
    return {
        "url": page_url,
        "heading": get_heading_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url)
    }

def get_html(url: str) -> str:
    try:
        html_request = requests.get(url, headers={"User-Agent": "ForggyCrawler/1.0"})
        if not html_request.ok:
            raise RuntimeError("Error code was returned")
        if "text/html" not in html_request.headers.get("Content-Type", "").lower():
            raise RuntimeError("Content type was not html")
        return html_request.text
    except Exception as e:
        raise RuntimeError(f"Error: {e}") from e

def crawl_page(base_url: str, current_url: str | None = None, page_data: dict[str, PageData] | None = None) -> dict[str, PageData]:
    if current_url is None:
        current_url = base_url

    if page_data is None:
        page_data = {}

    if urlsplit(base_url).netloc != urlsplit(current_url).netloc:
        return page_data

    if normalize_url(current_url) in page_data:
        return page_data

    print(current_url)

    try:
        html = get_html(current_url)
    except Exception as e:
        print(f"Error: {e}")

    result = extract_page_data(html, current_url)
    page_data[normalize_url(current_url)] = result

    for link in result["outgoing_links"]:
        crawl_page(base_url, link, page_data)

    return page_data

