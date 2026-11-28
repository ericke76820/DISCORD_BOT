import logging
import webbrowser
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SAFE_DOMAINS = {
    "lmstudio.ai",
    "github.com",
    "google.com",
    "wikipedia.org",
    "weather.com",
    "stackoverflow.com",
    "python.org",
    "docs.python.org",
}

def is_valid_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False

def open_safe_url(url: str) -> dict:
    try:
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url

        if not is_valid_url(url):
            logger.error(f"Invalid URL format: {url}")
            return {"status": "error", "message": f"Invalid URL format: {url}"}

        parsed_url = urlparse(url)
        domain = parsed_url.netloc.lower()
        base_domain = ".".join(domain.split(".")[-2:])

        logger.info(f"Parsed URL: {url}, Domain: {domain}, Base Domain: {base_domain}")

        if base_domain in SAFE_DOMAINS:
            webbrowser.open(url)
            logger.info(f"Opened {url} in browser")
            return {"status": "success", "message": f"Opened {url} in browser"}
        else:
            logger.error(f"Domain {domain} not in allowed list")
            return {"status": "error", "message": f"Domain {domain} not in allowed list"}
    except Exception as e:
        logger.error(f"Error opening URL: {str(e)}")
        return {"status": "error", "message": str(e)}


