# Career Opportunity Discovery Engine

A targeted job discovery system that crawls official company career pages instead of aggregators. It uses AI-based matching to find the most relevant roles based on your skillset, target roles, and locations.

## 🚀 Overview

The Career Crawler is designed to eliminate "junk jobs" and "duplicate listings" by bypassing job boards (Indeed, LinkedIn, etc.) and going directly to the source: official company career sections.

### Key Features

- **Official Site Only**: Hard block list for common job aggregators to ensure high data quality.
- **Smart Discovery**: Automatically finds career pages (`/careers`, `/jobs`, etc.) using keyword scoring.
- **AI-Powered Matching**: Scores jobs based on Title (+3), Skills (+2), and Location (+1). Threshold: Score >= 4.
- **Premium UI**: Dark mode dashboard with glassmorphism, real-time progress tracking, and CSV export.
- **Background Processing**: Asynchronous crawling to handle multiple companies without blocking the main thread.

## 🏗️ Architecture

```mermaid
graph TD
    UI[React Frontend] --> API[FastAPI Backend]
    API --> Crawler[Background Crawler]
    Crawler --> Validator[Website Validator]
    Crawler --> Finder[Career Page Finder]
    Crawler --> Matching[Role Matching Engine]
    API --> DB[(SQLite Storage)]
```

## 🛠️ Tech Stack

### Backend

- **FastAPI**: Modern, high-performance web framework.
- **BeautifulSoup4**: HTML parsing and job extraction.
- **SQLAlchemy/SQLite**: Data persistence for crawls and results.
- **Pydantic**: Data validation and API contracts.

### Frontend

- **React + Vite**: Fast, modern frontend development.
- **Tailwind CSS**: Utility-first styling (Custom premium dark theme).
- **Lucide React**: Beautiful, consistent iconography.
- **Framer Motion**: Smooth animations and transitions.
- **Axios**: API communication.

## 🏁 Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### 1. Backend Setup

```bash
cd backend
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

The backend will run on `http://localhost:8000`.

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:5173`.

## 📁 Project Structure

```text
/
├── backend/
│   ├── app/
│   │   ├── api/          # Endpoints
│   │   ├── core/         # Config & Logging
│   │   ├── models/       # Pydantic/Data models
│   │   ├── services/     # Crawler & Matching logic
│   │   ├── storage/      # DB Repository
│   │   └── workers/      # Background tasks
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # UI components
│   │   ├── pages/        # Search, Progress, Results
│   │   └── index.css     # Premium styling
│   └── package.json
└── README.md
```

## 🚫 Blocked Domains

The system explicitly skips the domains to redirect you towards them the scope is to achieve the Official Job postings in the Company webpage.The skipped Domains are as follows:

- indeed.com
- naukri.com
- linkedin.com
- glassdoor.com
- monster.com
- foundit.in
- (and other common aggregators)

## 📄 License

MIT
