from fastapi import APIRouter, BackgroundTasks, HTTPException
from app.models.crawl_request import CrawlRequest
from app.workers.crawl_worker import run_crawl
from app.storage.repository import Repository
from uuid import uuid4

router = APIRouter()
repo = Repository()

# Optional: keep a small in-memory cache for speed, or just use repo
crawl_statuses = {}

@router.post("/jobs")
async def start_crawl(req: CrawlRequest, background_tasks: BackgroundTasks):
    crawl_id = uuid4().hex
    crawl_statuses[crawl_id] = {
        "status": "started",
        "companies_scanned": 0,
        "jobs_found": 0
    }
    background_tasks.add_task(run_crawl, crawl_id, req, crawl_statuses)
    return {"crawl_id": crawl_id, "status": "started"}

@router.get("/status/{crawl_id}")
async def get_status(crawl_id: str):
    # Try cache first, then repo
    if crawl_id in crawl_statuses:
        return crawl_statuses[crawl_id]
        
    status = repo.get_crawl_status(crawl_id)
    if not status:
        raise HTTPException(status_code=404, detail="Crawl ID not found")
    return status

@router.get("/results/{crawl_id}")
async def get_results(crawl_id: str):
    results = repo.get_crawl_results(crawl_id)
    if not results and not repo.get_crawl_status(crawl_id):
        raise HTTPException(status_code=404, detail="Crawl ID not found")
    return results
