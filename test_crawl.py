import unittest
from crawl import normalize_url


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


if __name__ == "__main__":
    unittest.main()