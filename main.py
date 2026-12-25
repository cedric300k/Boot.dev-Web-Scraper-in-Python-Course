import sys
from crawl import crawl_page

def main():
    arguments = len(sys.argv)
    if arguments < 2:
        print("no website provided")
        sys.exit(1)
    elif arguments > 2:
        print("too many arguments provided")
        sys.exit(1)

    BASE_URL = sys.argv[1]
    print(f"starting crawl of: {BASE_URL}")

    page_data = crawl_page(BASE_URL)
    print(f"\nFound {len(page_data)} pages:")
    for data in page_data.values():
        print(f"\nURL: {data['url']}")
        print(f"Heading: {data['heading']}")
        print(f"First paragraph: {data['first_paragraph']}")
        print(f"Outgoing links: {len(data['outgoing_links'])}")
        print(f"Images: {len(data['image_urls'])}")

if __name__ == "__main__":
    main()
