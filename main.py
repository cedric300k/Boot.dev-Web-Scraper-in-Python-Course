import asyncio
import sys
from crawl import crawl_site_async


async def main():
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)
    if len(sys.argv) > 4:
        print("too many arguments provided")
        sys.exit(1)

    base_url = sys.argv[1]
    max_concurrency = int(sys.argv[2]) if len(sys.argv) >= 3 else 3
    max_pages = int(sys.argv[3]) if len(sys.argv) == 4 else 10

    print(f"starting crawl of: {base_url}")

    page_data = await crawl_site_async(base_url, max_concurrency, max_pages)

    print(f"\nFound {len(page_data)} pages:")
    for data in page_data.values():
        print(f"\nURL: {data['url']}")
        print(f"Heading: {data['heading']}")
        print(f"First paragraph: {data['first_paragraph']}")
        print(f"Outgoing links: {len(data['outgoing_links'])}")
        print(f"Images: {len(data['image_urls'])}")


if __name__ == "__main__":
    asyncio.run(main())
