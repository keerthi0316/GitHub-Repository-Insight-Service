# GitHub Repository Insight Service

## Overview
This service stores GitHub repository metadata locally while enriching it using the GitHub public API.

## Use Case
Users submit a GitHub repository URL.  
The system fetches live data, persists it in PostgreSQL, and exposes CRUD APIs.

## Assumptions
- Public GitHub API is available without authentication
- No user authentication required
- External failures handled gracefully

## Design Decisions
- FastAPI for async performance
- PostgreSQL + SQLModel for relational storage
- Clean Architecture separation
- Strict Pydantic validation

## API Endpoints
POST /repositories  
GET /repositories/{id}  
PUT /repositories/{id}  
DELETE /repositories/{id}

## Error Handling
- 404 for missing records
- 422 for validation issues
- 503 for GitHub API downtime

## How to Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
