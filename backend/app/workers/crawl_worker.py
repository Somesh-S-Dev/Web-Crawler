import time
import logging
from app.services.maps_discovery import discover_companies
from app.services.website_discovery import find_official_website
from app.services.career_finder import find_career_pages
from app.services.job_extractor import extract_job_links, get_job_details
from app.services.role_matcher import match_job
from app.services.website_validator import get_base_domain, normalize_url
from app.storage.repository import Repository

logger = logging.getLogger(__name__)
repo = Repository()

def run_crawl(crawl_id, req, status_cache=None):
    """
    Main background task function.
    Coordinates discovery, career finding, extraction, and matching.
    """
    print("🔥 CRAWL FUNCTION ENTERED 🔥")
    time.sleep(10)
    print("🔥 STILL RUNNING 🔥")
    try:
        repo.create_crawl(crawl_id)
        logger.info(f"Starting crawl {crawl_id} for roles: {req.roles}")
        
        # 1. Company Discovery
        query = f"{' '.join(req.roles)} companies in {' '.join(req.locations)}"
        raw_companies = discover_companies(query, max_results=req.max_companies)
        
        companies_scanned = 0
        jobs_found_count = 0
        
        for raw_company in raw_companies:
            companies_scanned += 1
            repo.update_crawl_status(crawl_id, companies_scanned=companies_scanned)
            if status_cache and crawl_id in status_cache:
                status_cache[crawl_id]["companies_scanned"] = companies_scanned
            
            company_name = raw_company['name']
            website = raw_company.get('website')
            
            # 2. Website Discovery (Validate/Find)
            logger.info(f"Processing company: {company_name}")
            
            official_website = None
            if website:
                official_website = normalize_url(website)
                
            # Fallback if website is missing or normalization failed
            if not official_website or "google.com" in official_website:
                logger.info(f"Website missing or invalid for {company_name}, searching...")
                official_website = find_official_website(company_name)
            
            if not official_website:
                logger.warning(f"Could not find official website for {company_name}, skipping.")
                continue

            logger.info(f"[WEBSITE] Company: {company_name} -> Website: {official_website}")
            
            # 3. Career Page Discovery
            career_pages = find_career_pages(official_website)
            if not career_pages:
                logger.info(f"No career pages found for {official_website}")
                continue
                
            base_domain = get_base_domain(official_website)
            
            for career_url in career_pages:
                logger.info(f"Scanning career page: {career_url}")
                # 4. Job Link Extraction
                job_links = extract_job_links(career_url, base_domain)
                
                for job_link_data in job_links:
                    # 5. Job Detail Fetching & Matching
                    job_details = get_job_details(job_link_data['url'])
                    if job_details:
                        score = match_job(
                            job_title=job_details['title'] or job_link_data['title'],
                            job_description=job_details['description'],
                            job_location="", 
                            skills=req.skills,
                            roles=req.roles,
                            locations=req.locations
                        )
                        
                        if score >= 4:
                            jobs_found_count += 1
                            logger.info(f"Found relevant job: {job_details['title']} at {company_name} (Score: {score})")
                            repo.save_job(crawl_id, {
                                "company": company_name,
                                "website": official_website,
                                "job_title": job_details['title'] or job_link_data['title'],
                                "location": "Remote/Unknown",
                                "job_link": job_link_data['url'],
                                "match_score": score
                            })
                            repo.update_crawl_status(crawl_id, jobs_found=jobs_found_count)
                            if status_cache and crawl_id in status_cache:
                                status_cache[crawl_id]["jobs_found"] = jobs_found_count
                                
        repo.update_crawl_status(crawl_id, status="completed")
        if status_cache and crawl_id in status_cache:
            status_cache[crawl_id]["status"] = "completed"
            
    except Exception as e:
        logger.error(f"Error in crawl worker: {e}", exc_info=True)
        repo.update_crawl_status(crawl_id, status="failed")
        if status_cache and crawl_id in status_cache:
            status_cache[crawl_id]["status"] = "failed"
