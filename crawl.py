from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
from typing import TypedDict
import asyncio
import aiohttp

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

class AsyncCrawler:
    def __init__(self, base_url: str, max_concurrency: int = 10, max_pages: int = 10):
        self.base_url = base_url
        self.base_domain = urlsplit(base_url).netloc
        self.page_data: dict[str, PageData] = {}
        self.visited: set[str] = set()
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session: aiohttp.ClientSession | None = None
        self.max_pages = max_pages
        self.should_stop = False
        self.all_tasks: set[asyncio.Task] = set()

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def add_page_visit(self, normalized_url: str) -> bool:
        async with self.lock:
            if self.should_stop:
                return False

            if normalized_url in self.visited:
                return False

            if len(self.visited) >= self.max_pages:
                self.should_stop = True
                print("Reached maximum number of pages to crawl.")
                return False

            self.visited.add(normalized_url)
            return True

    async def get_html(self, url: str) -> str:
        if self.session is None:
            raise RuntimeError("ClientSession is not initialized")

        try:
            async with self.session.get(
                url, headers={"User-Agent": "ForggyCrawler/1.0"}
            ) as response:
                if not response.ok:
                    raise RuntimeError(f"Error status code: {response.status}")

                content_type = response.headers.get("Content-Type", "")
                if "text/html" not in content_type:
                    raise RuntimeError("Content type was not html")

                return await response.text()
        except Exception as e:
            raise RuntimeError(f"Error: {e}") from e

    async def crawl_page(self, current_url: str | None = None) -> None:
        if self.should_stop:
            return

        if current_url is None:
            current_url = self.base_url

        if urlsplit(current_url).netloc != self.base_domain:
            return

        normalized_url = normalize_url(current_url)

        is_new = await self.add_page_visit(normalized_url)
        if not is_new:
            return

        async with self.semaphore:
            print(f"Crawling: {current_url}")

            try:
                html = await self.get_html(current_url)
            except Exception as e:
                print(f"Failed to crawl {current_url}: {e}")
                return

            result = extract_page_data(html, current_url)

            async with self.lock:
                self.page_data[normalized_url] = result

        if self.should_stop:
            return

        tasks = []
        for link in result["outgoing_links"]:
            task = asyncio.create_task(self.crawl_page(link))
            tasks.append(task)
            self.all_tasks.add(task)

        try:
            await asyncio.gather(*tasks, return_exceptions=True)
        finally:
            for task in tasks:
                self.all_tasks.discard(task)

    async def crawl(self) -> dict[str, PageData]:
        await self.crawl_page(self.base_url)
        return self.page_data


async def crawl_site_async(
    base_url: str, max_concurrency: int = 10, max_pages: int = 10
) -> dict[str, PageData]:
    async with AsyncCrawler(base_url, max_concurrency, max_pages) as crawler:
        return await crawler.crawl()
