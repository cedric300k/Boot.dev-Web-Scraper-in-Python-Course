from urllib.parse import urlsplit

def normalize_url(input_url: str) -> str:
    split_result = urlsplit(input_url)
    normalized = split_result.netloc + split_result.path
    return normalized
