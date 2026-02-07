import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
from app.services.website_validator import is_official_company_url, normalize_url
import logging

logger = logging.getLogger(__name__)

def discover_companies(query: str, max_results: int = 10):
    """
    Finds potential company leads based on a search query.
    """
    search_url = f"https://www.google.com/search?q={quote_plus(query)}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        logger.info(f"Discovering companies with query: {query}")
        # Note: In a real production app, scraping Google is not recommended. 
        # Use an official API like Google Search API, SerpApi, or similar.
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        companies = []
        # Find containers that usually hold business listings or search results
        for g in soup.find_all('div', class_='g'):
            link = g.find('a', href=True)
            title_node = g.find('h3')
            
            if not title_node:
                continue
                
            name = title_node.get_text()
            website = None
            
            if link:
                href = link['href']
                # Basic cleaning of Google redirect URLs
                if href.startswith("/url?q="):
                    website = href.split("/url?q=")[1].split("&")[0]
                elif href.startswith("http"):
                    website = href
            
            # Even if website is not ideal, we keep the name for later discovery
            companies.append({
                "name": name,
                "website": website
            })
            
            if len(companies) >= max_results:
                break
                
        logger.info(f"Discovered {len(companies)} initial company leads.")
        return companies
    except Exception as e:
        logger.error(f"Error discovering companies: {e}")
        return []
