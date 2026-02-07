import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from app.services.website_validator import is_official_company_url, get_base_domain

def extract_job_links(career_url: str, base_domain: str):
    """
    Extracts potential job listing links from a career page.
    """
    try:
        response = requests.get(career_url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        links = soup.find_all('a', href=True)
        job_links = []
        
        for link in links:
            href = link['href']
            text = link.get_text(strip=True)
            full_url = urljoin(career_url, href)
            
            # Simple heuristic for a job link: usually contains the title or specific keywords
            # and must be an official company URL
            if is_official_company_url(full_url, base_domain):
                # Filter out obvious non-job links (homepage, contact, etc.)
                if any(kw in full_url.lower() or kw in text.lower() for kw in ["job", "position", "opening", "listing", "detail"]):
                    job_links.append({"url": full_url, "title": text})
                elif len(full_url.split('/')) > 4: # Heuristic for deeper links which are often job details
                     job_links.append({"url": full_url, "title": text})
                     
        return job_links
    except Exception as e:
        print(f"Error extracting jobs from {career_url}: {e}")
        return []

def get_job_details(job_url: str):
    """
    Fetches the content of a job detail page.
    """
    try:
        response = requests.get(job_url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Get all text from the body for skill matching
        return {
            "title": soup.title.string if soup.title else "",
            "description": soup.get_text(separator=' ', strip=True),
            "url": job_url
        }
    except Exception as e:
        print(f"Error fetching job details for {job_url}: {e}")
        return None
