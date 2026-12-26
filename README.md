# Web Scraper

A small asynchronous web crawler that visits pages within the same domain, extracts useful page content, and writes a JSON report.

(This is a toy/learning project for demonstration purposes based on Boot.dev's Build a Web Scraper course.)

## Features

- Crawls links with `asyncio` and `aiohttp`
- Limits concurrent requests
- Stops after a configurable maximum number of pages
- Keeps crawling within the base domain
- Extracts:
  - Page URL
  - First `<h1>` heading, with `<h2>` as a fallback
  - First paragraph inside `<main>`, or the first paragraph on the page
  - Absolute outgoing links
  - Absolute image URLs
- Writes the results to `report.json`

## Requirements

- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/) (recommended)

## Installation

From the project directory, install the dependencies:

```bash
uv sync
```

## Usage

Run the crawler with a starting URL:

```bash
uv run main.py "https://example.com"
```

You can also configure the concurrency and maximum page count:

```bash
uv run main.py "https://example.com" 5 20
```

The arguments are:

| Position | Argument | Default | Description |
| --- | --- | --- | --- |
| 1 | `base_url` | Required | URL to begin crawling |
| 2 | `max_concurrency` | `3` | Maximum number of requests in progress |
| 3 | `max_pages` | `10` | Maximum number of pages to visit |

The crawler reports progress in the terminal. It writes the collected page data to `report.json` in the project directory.

For example:

```json
[
  {
    "url": "https://example.com/",
    "heading": "Example Domain",
    "first_paragraph": "This domain is for use in illustrative examples.",
    "outgoing_links": [
      "https://example.com/about/"
    ],
    "image_urls": [
      "https://example.com/images/logo.png"
    ]
  }
]
```

## Testing

Run the unit tests with:

```bash
uv run python -m unittest test_crawl.py
```

## Project Structure

- `main.py` - Command-line entry point
- `crawl.py` - Async crawler and HTML extraction helpers
- `json_report.py` - JSON report writer
- `test_crawl.py` - Unit tests
- `report.json` - Latest crawl output
- `pyproject.toml` - Project metadata and dependencies