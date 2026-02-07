import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from app.services.website_validator import is_official_company_url, get_base_domain

CAREER_KEYWORDS = [
    "career", "careers", "jobs",
    "join-us", "work-with-us",
    "opportunities", "hiring",
    "vacancies", "openings"
]

def score_link(url: str, text: str) -> int:
    score = 0
    url_lower = url.lower()
    text_lower = text.lower()
    
    for kw in CAREER_KEYWORDS:
        if kw in url_lower:
            score += 5
        if kw in text_lower:
            score += 3
            
    return score

def find_career_pages(base_url: str):
    """
    Crawls the homepage and finds the most likely career page links.
    """
    try:
        response = requests.get(base_url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        base_domain = get_base_domain(base_url)
        links = soup.find_all('a', href=True)
        
        scored_links = []
        for link in links:
            href = link['href']
            text = link.get_text(strip=True)
            full_url = urljoin(base_url, href)
            
            # Ensure it's an internal link and not a blocked aggregator
            if is_official_company_url(full_url, base_domain):
                score = score_link(full_url, text)
                if score > 0:
                    scored_links.append((full_url, score))
        
        # Sort by score descending and return unique top 2
        scored_links.sort(key=lambda x: x[1], reverse=True)
        
        unique_links = []
        seen = set()
        for url, score in scored_links:
            if url not in seen:
                unique_links.append(url)
                seen.add(url)
                if len(unique_links) >= 2:
                    break
        
        return unique_links
    except Exception as e:
        print(f"Error finding career pages for {base_url}: {e}")
        return []
