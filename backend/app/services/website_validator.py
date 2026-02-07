from urllib.parse import urlparse

BLOCKED_DOMAINS = {
    "indeed.com",
    "naukri.com",
    "linkedin.com",
    "glassdoor.com",
    "monster.com",
    "foundit.in",
    "timesjobs.com",
    "simplyhired.com",
    "careerbuilder.com",
    "facebook.com",
    "twitter.com",
    "instagram.com",
    "youtube.com",
    "google.com"
}

def normalize_url(url: str) -> str:
    """
    Ensures URL has a protocol and handles basic normalization.
    """
    if not url:
        return None
    
    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url
        
    try:
        parsed = urlparse(url)
        # Ensure we have a netloc
        if not parsed.netloc:
            return None
        return f"{parsed.scheme}://{parsed.netloc}"
    except:
        return None

def is_official_company_url(url: str, base_domain: str = None) -> bool:
    """
    Validates if a URL is likely an official company website and not a blocked aggregator.
    """
    if not url:
        return False
    
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.lower()
    
    # Check if any blocked domain is in the URL
    if any(blocked in domain for blocked in BLOCKED_DOMAINS):
        return False
    
    # If base_domain is provided, ensure it's part of the URL (for internal link validation)
    if base_domain and base_domain.lower() not in domain:
        return False
        
    return True

def get_base_domain(url: str) -> str:
    """
    Extracts the base domain from a URL.
    """
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.lower()
    if domain.startswith("www."):
        domain = domain[4:]
    return domain
