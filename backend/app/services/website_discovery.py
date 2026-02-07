import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import quote_plus
from app.services.website_validator import is_official_company_url, normalize_url
import logging

logger = logging.getLogger(__name__)

def find_official_website(company_name: str) -> str:
    """
    Finds the official website of a company using Google Search fallback.
    """
    query = f"{company_name} official website"
    search_url = f"https://www.google.com/search?q={quote_plus(query)}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        logger.info(f"Searching for official website of: {company_name}")
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Google Search results usually have 'div.g' containers or specific 'a' tags
        for a in soup.find_all('a', href=True):
            href = a['href']
            
            # Filter out non-direct links (Google redirects)
            if href.startswith("/url?q="):
                real_url = href.split("/url?q=")[1].split("&")[0]
            elif href.startswith("http"):
                real_url = href
            else:
                continue

            # Skip common non-company domains
            if "google.com" in real_url or "youtube.com" in real_url:
                continue

            normalized = normalize_url(real_url)
            if normalized and is_official_company_url(normalized):
                # Try to verify if the site is reachable
                try:
                    site_check = requests.head(normalized, timeout=5, allow_redirects=True)
                    if site_check.status_code < 400:
                        logger.info(f"[WEBSITE] Company: {company_name} -> Website: {normalized}")
                        return normalized
                except:
                    # Fallback to GET if HEAD is not supported
                    try:
                        site_check = requests.get(normalized, timeout=5, stream=True)
                        if site_check.status_code < 400:
                            logger.info(f"[WEBSITE] Company: {company_name} -> Website: {normalized}")
                            return normalized
                    except:
                        continue
        
        logger.warning(f"[WEBSITE] Company: {company_name} -> Website: None Found")
        return None
    except Exception as e:
        logger.error(f"Error discovering website for {company_name}: {e}")
        return None
