import unittest
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html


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

if __name__ == "__main__":
    unittest.main()