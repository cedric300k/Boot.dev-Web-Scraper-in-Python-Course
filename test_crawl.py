import unittest
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html


class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_http_url(self):
        input_url = "http://www.boot.dev/blog"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog"
        self.assertEqual(actual, expected)

    def test_url_without_path(self):
        input_url = "https://www.boot.dev"
        actual = normalize_url(input_url)
        expected = "www.boot.dev"
        self.assertEqual(actual, expected)

    def test_url_with_query_parameters(self):
        input_url = "https://www.boot.dev/blog?page=1"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog"
        self.assertEqual(actual, expected)

    def test_url_with_fragment(self):
        input_url = "https://www.boot.dev/blog#section"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog"
        self.assertEqual(actual, expected)

    def test_url_with_query_and_fragment(self):
        input_url = "https://www.boot.dev/blog?page=1#section"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog"
        self.assertEqual(actual, expected)

    def test_url_with_port(self):
        input_url = "https://www.boot.dev:8080/blog"
        actual = normalize_url(input_url)
        expected = "www.boot.dev:8080/blog"
        self.assertEqual(actual, expected)

    def test_url_with_nested_path(self):
        input_url = "https://www.boot.dev/blog/python/testing"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/python/testing"
        self.assertEqual(actual, expected)

    def test_url_with_subdomain(self):
        input_url = "https://docs.boot.dev/guide"
        actual = normalize_url(input_url)
        expected = "docs.boot.dev/guide"
        self.assertEqual(actual, expected)

    def test_url_with_trailing_slash(self):
        input_url = "https://www.boot.dev/blog/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/"
        self.assertEqual(actual, expected)

    def test_h1_heading(self):
        html = "<html><body><h1>Hello World</h1></body></html>"
        actual = get_heading_from_html(html)
        expected = "Hello World"
        self.assertEqual(actual, expected)

    def test_h2_heading(self):
        html = "<html><body><h2>Hello World</h2></body></html>"
        actual = get_heading_from_html(html)
        expected = "Hello World"
        self.assertEqual(actual, expected)

    def test_h1_takes_priority_over_h2(self):
        html = "<html><body><h1>First Heading</h1><h2>Second Heading</h2></body></html>"
        actual = get_heading_from_html(html)
        expected = "First Heading"
        self.assertEqual(actual, expected)

    def test_no_heading(self):
        html = "<html><body><p>Hello World</p></body></html>"
        actual = get_heading_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_empty_html(self):
        html = ""
        actual = get_heading_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_empty_h1_falls_back_to_h2(self):
        html = "<html><body><h1></h1><h2>Fallback Heading</h2></body></html>"
        actual = get_heading_from_html(html)
        expected = "Fallback Heading"
        self.assertEqual(actual, expected)

    def test_heading_with_nested_tags(self):
        html = "<html><body><h1>Hello <strong>World</strong></h1></body></html>"
        actual = get_heading_from_html(html)
        expected = "Hello World"
        self.assertEqual(actual, expected)

    def test_first_paragraph(self):
        html = "<html><body><p>First paragraph</p><p>Second paragraph</p></body></html>"
        actual = get_first_paragraph_from_html(html)
        expected = "First paragraph"
        self.assertEqual(actual, expected)

    def test_no_paragraph(self):
        html = "<html><body><h1>Hello World</h1></body></html>"
        actual = get_first_paragraph_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_empty_html(self):
        html = ""
        actual = get_first_paragraph_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_paragraph_inside_main(self):
        html = """
        <html>
            <body>
                <p>Outside main</p>
                <main>
                    <p>Inside main</p>
                </main>
            </body>
        </html>
        """
        actual = get_first_paragraph_from_html(html)
        expected = "Inside main"
        self.assertEqual(actual, expected)

    def test_fallback_without_main(self):
        html = """
        <html>
            <body>
                <p>First paragraph</p>
                <p>Second paragraph</p>
            </body>
        </html>
        """
        actual = get_first_paragraph_from_html(html)
        expected = "First paragraph"
        self.assertEqual(actual, expected)

    def test_paragraph_with_nested_tags(self):
        html = "<main><p>Hello <strong>World</strong></p></main>"
        actual = get_first_paragraph_from_html(html)
        expected = "Hello World"
        self.assertEqual(actual, expected)

    def test_get_urls_from_html(self):
        html = """
        <html>
            <body>
                <a href="https://google.com">Google</a>
                <a href="https://boot.dev">Boot.dev</a>
            </body>
        </html>
        """
        actual = get_urls_from_html(html, "https://example.com")
        expected = ["https://google.com", "https://boot.dev"]
        self.assertEqual(actual, expected)

    def test_relative_urls(self):
        html = """
        <html>
            <body>
                <a href="/about">About</a>
                <a href="/blog">Blog</a>
            </body>
        </html>
        """
        actual = get_urls_from_html(html, "https://example.com")
        expected = ["https://example.com/about", "https://example.com/blog"]
        self.assertEqual(actual, expected)


    def test_mixed_urls(self):
        html = """
        <html>
            <body>
                <a href="https://google.com">Google</a>
                <a href="/about">About</a>
            </body>
        </html>
        """
        actual = get_urls_from_html(html, "https://example.com")
        expected = ["https://google.com", "https://example.com/about"]
        self.assertEqual(actual, expected)


    def test_no_links(self):
        html = "<html><body><p>No links here</p></body></html>"
        actual = get_urls_from_html(html, "https://example.com")
        expected = []
        self.assertEqual(actual, expected)


    def test_link_without_href(self):
        html = """
        <html>
            <body>
                <a>Missing href</a>
                <a href="/about">About</a>
            </body>
        </html>
        """
        actual = get_urls_from_html(html, "https://example.com")
        expected = ["https://example.com/about"]
        self.assertEqual(actual, expected)


    def test_empty_html(self):
        html = ""
        actual = get_urls_from_html(html, "https://example.com")
        expected = []
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="https://example.com/image.png"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://example.com/image.png"]
        self.assertEqual(actual, expected)


    def test_get_images_from_html_multiple(self):
        input_url = "https://crawler-test.com"
        input_body = """
        <html><body>
            <img src="/logo.png">
            <img src="/banner.jpg">
            <img src="https://example.com/photo.png">
        </body></html>
        """
        actual = get_images_from_html(input_body, input_url)
        expected = [
            "https://crawler-test.com/logo.png",
            "https://crawler-test.com/banner.jpg",
            "https://example.com/photo.png"
        ]
        self.assertEqual(actual, expected)


    def test_get_images_from_html_missing_src(self):
        input_url = "https://crawler-test.com"
        input_body = """
        <html><body>
            <img alt="Missing source">
            <img src="/logo.png">
        </body></html>
        """
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)


    def test_get_images_from_html_no_images(self):
        input_url = "https://crawler-test.com"
        input_body = "<html><body><p>No images here</p></body></html>"
        actual = get_images_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)


    def test_get_images_from_html_empty(self):
        input_url = "https://crawler-test.com"
        input_body = ""
        actual = get_images_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()