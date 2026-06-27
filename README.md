# Company Brief Generator

Company Brief Generator is a full-stack MVP that helps consultants prepare for client conversations by turning recent public news into a concise, source-backed company briefing.

The product focuses on one workflow: enter a company name, retrieve recent public news, and generate a structured brief with an executive summary, key developments, business implications, recommended talking points, and source articles.

## Architecture

```text
React frontend
  -> FastAPI backend
    -> News client
      -> NewsAPI
    -> Brief service
      -> filters, ranks, and synthesizes article data
```

The frontend owns the user experience and calls one backend endpoint. The backend owns input validation, external API access, article cleanup, and brief generation. The MVP is stateless and does not require a database.

## Tech Stack

- Frontend: React, Vite, JavaScript, CSS
- Backend: Python, FastAPI, Uvicorn
- External data: NewsAPI
- HTTP client: httpx

## Repository Structure

```text
company-brief-generator/
  README.md
  .gitignore
  .env.example

  backend/
    requirements.txt
    app/
      __init__.py      Python package marker
      main.py          FastAPI app setup and router registration
      routes.py        HTTP endpoints
      models.py        Request and response models
      services.py      Core brief-generation workflow
      news_client.py   External NewsAPI integration

  frontend/
    package.json
    pnpm-lock.yaml
    index.html
    vite.config.js
    src/
      main.jsx         React entry point
      App.jsx          Page orchestration and state management
      components/
        SearchForm.jsx
        LoadingState.jsx
        ErrorState.jsx
        BriefView.jsx
      services/
        api.js
      styles/
        global.css
```

## Environment Variables

Copy `.env.example` and set values for your local environment.

```text
NEWS_API_KEY=your_newsapi_key
NEWS_API_BASE_URL=https://newsapi.org/v2/everything
VITE_API_BASE_URL=http://127.0.0.1:8000
```

`NEWS_API_BASE_URL` is optional and defaults to NewsAPI's `/everything` endpoint.

## Backend Setup

From the project root:

```powershell
cd backend
python -m pip install -r requirements.txt
```

Run the backend:

```powershell
$env:NEWS_API_KEY="your_newsapi_key"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Health check:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health" -Method Get
```

Generate a brief:

```powershell
$body = @{ companyName = "Tesla" } | ConvertTo-Json
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/brief" `
  -Method Post `
  -Body $body `
  -ContentType "application/json"
```

## Frontend Setup

From the project root:

```powershell
cd frontend
pnpm install
```

Run the frontend:

```powershell
$env:VITE_API_BASE_URL="http://127.0.0.1:8000"
pnpm run dev
```

Open the local URL shown by Vite, usually:

```text
http://localhost:5173
```

Build for production:

```powershell
pnpm run build
```

## Future Improvements

- Add company disambiguation for ambiguous names.
- Add caching to reduce repeated NewsAPI calls.
- Add an LLM-backed synthesis option grounded in article sources.
- Add copy/export actions for generated briefs.
- Add lightweight tests for article filtering and brief generation.
- Add deployment configuration for a free hosting target.
