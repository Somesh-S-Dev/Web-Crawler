import sqlite3
import json
from datetime import datetime

class Repository:
    def __init__(self, db_path="crawler.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            # Crawls table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS crawls (
                    id TEXT PRIMARY KEY,
                    status TEXT,
                    companies_scanned INTEGER DEFAULT 0,
                    jobs_found INTEGER DEFAULT 0,
                    created_at TIMESTAMP
                )
            ''')
            # Jobs table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    crawl_id TEXT,
                    company TEXT,
                    website TEXT,
                    job_title TEXT,
                    location TEXT,
                    job_link TEXT,
                    match_score INTEGER,
                    FOREIGN KEY (crawl_id) REFERENCES crawls (id)
                )
            ''')
            conn.commit()

    def create_crawl(self, crawl_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO crawls (id, status, created_at) VALUES (?, ?, ?)',
                           (crawl_id, 'started', datetime.now()))
            conn.commit()

    def update_crawl_status(self, crawl_id, status=None, companies_scanned=None, jobs_found=None):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            if status:
                cursor.execute('UPDATE crawls SET status = ? WHERE id = ?', (status, crawl_id))
            if companies_scanned is not None:
                cursor.execute('UPDATE crawls SET companies_scanned = ? WHERE id = ?', (companies_scanned, crawl_id))
            if jobs_found is not None:
                cursor.execute('UPDATE crawls SET jobs_found = ? WHERE id = ?', (jobs_found, crawl_id))
            conn.commit()

    def save_job(self, crawl_id, job_data):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO jobs (crawl_id, company, website, job_title, location, job_link, match_score)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (crawl_id, job_data['company'], job_data['website'], job_data['job_title'], 
                  job_data['location'], job_data['job_link'], job_data['match_score']))
            conn.commit()

    def get_crawl_status(self, crawl_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT status, companies_scanned, jobs_found FROM crawls WHERE id = ?', (crawl_id,))
            row = cursor.fetchone()
            if row:
                return {"status": row[0], "companies_scanned": row[1], "jobs_found": row[2]}
            return None

    def get_crawl_results(self, crawl_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT company, website, job_title, location, job_link, match_score FROM jobs WHERE crawl_id = ?', (crawl_id,))
            rows = cursor.fetchall()
            return [
                {"company": r[0], "website": r[1], "job_title": r[2], "location": r[3], "job_link": r[4], "match_score": r[5]}
                for r in rows
            ]
