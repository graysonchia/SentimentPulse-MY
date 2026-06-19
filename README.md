<div align="center">

# SentimentPulse MY

### Malaysian financial news sentiment and market intelligence

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=111827)](https://react.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![FinBERT](https://img.shields.io/badge/NLP-FinBERT-7C3AED)](https://huggingface.co/ProsusAI/finbert)

SentimentPulse MY collects Malaysian financial news, scores every article with
VADER and FinBERT, and compares daily sentiment with subsequent KLCI and
MYR/USD market movements.

</div>

![SentimentPulse MY dashboard](docs/dashboard.png)

## What it does

- Collects business and economic coverage from Malaysian and regional RSS feeds.
- Optionally expands coverage through NewsAPI.
- Scores articles with both general-purpose VADER and finance-aware FinBERT.
- Downloads two years of KLCI and MYR/USD market history through Yahoo Finance.
- Measures Pearson correlation between daily sentiment and the following market session.
- Presents KPIs, trend charts, market overlays, scatter plots, filters, and article-level scores.
- Exposes the data through a documented FastAPI REST API.
- Includes a Jupyter notebook for EDA, model agreement, topic modelling, correlation, and backtesting.

## Architecture

```mermaid
flowchart LR
    A[RSS feeds] --> D[News ingestion]
    B[NewsAPI] -. optional .-> D
    C[Yahoo Finance] --> E[Market ingestion]
    D --> F[VADER + FinBERT]
    F --> G[(PostgreSQL)]
    E --> G
    G --> H[Correlation analysis]
    H --> G
    G --> I[FastAPI]
    I --> J[React dashboard]
    G --> K[Jupyter analysis]
```

## Data pipeline

```mermaid
flowchart TD
    A[Fetch news] --> B[Normalize and deduplicate URLs]
    B --> C{Enough live articles?}
    C -- Yes --> D[Analyze title and content]
    C -- No --> E[Add clearly identified synthetic demo records]
    E --> D
    D --> F[VADER compound score]
    D --> G[FinBERT label and confidence]
    F --> H[(Articles)]
    G --> H
    I[Fetch KLCI and MYR/USD] --> J[(Market data)]
    H --> K[Aggregate daily FinBERT sentiment]
    J --> L[Calculate next-session returns]
    K --> M[Pearson correlation]
    L --> M
    M --> N[(Correlation snapshots)]
```

## Tech stack

| Layer | Technologies |
| --- | --- |
| Frontend | React 19, Vite, Tailwind CSS, Recharts, Axios, Lucide |
| API | FastAPI, Pydantic, Uvicorn |
| Data | PostgreSQL 16, SQLAlchemy 2, Alembic, asyncpg |
| NLP | ProsusAI/FinBERT, Transformers, PyTorch, VADER |
| Market data | yfinance, pandas, NumPy |
| Analysis | scikit-learn, SciPy, Matplotlib, Seaborn, WordCloud, Jupyter |

## Quick start

### Prerequisites

- Python 3.11 or newer
- Node.js and npm
- Docker Desktop, or an existing PostgreSQL instance
- A NewsAPI key only if you want the optional NewsAPI source

### 1. Start PostgreSQL

From the project root:

```powershell
docker compose up -d
```

The included Compose file starts PostgreSQL 16 using the development
credentials in `backend/.env.example`.

### 2. Configure and start the backend

Run backend commands from the `backend` directory so Python can resolve the
`app` and `scripts` packages:

```powershell
Set-Location "backend"
Copy-Item ".env.example" ".env"
python -m venv ".venv"
& ".\.venv\Scripts\Activate.ps1"
python -m pip install -r "requirements.txt"
alembic upgrade head
```

Add your optional NewsAPI key to `backend/.env`:

```dotenv
NEWSAPI_KEY=your_key_here
```

Populate the database in pipeline order:

```powershell
python -m scripts.fetch_market
python -m scripts.fetch_news
python -m scripts.run_correlation
```

The first news run downloads `ProsusAI/finbert`, so it will take longer than
later runs.

Start the API:

```powershell
uvicorn app.main:app --reload --port 8000
```

- Health check: <http://localhost:8000/health>
- Interactive API docs: <http://localhost:8000/docs>

### 3. Start the frontend

Open a second PowerShell terminal:

```powershell
Set-Location "frontend"
npm install
npm run dev
```

Open <http://localhost:5173>.

To use a different backend URL, set `VITE_API_URL` before starting Vite:

```powershell
$env:VITE_API_URL = "http://localhost:8000"
npm run dev
```

## Dashboard

| View | Purpose |
| --- | --- |
| KPI cards | Article count, today's sentiment, KLCI close, MYR/USD rate, and correlation |
| Sentiment trend | Compares daily average VADER and FinBERT scores over 30 days |
| Correlation panel | Shows the Pearson coefficient and sentiment-return scatter plot |
| Market overlay | Compares FinBERT sentiment with KLCI or MYR/USD market levels |
| News table | Filters recent articles and displays both model classifications |

## API reference

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/health` | API health check |
| `GET` | `/api/dashboard/stats` | Latest dashboard KPIs |
| `GET` | `/api/articles` | Paginated and filterable articles |
| `GET` | `/api/market?symbol=KLCI` | Last 90 market observations |
| `GET` | `/api/sentiment/summary` | Daily VADER and FinBERT averages |
| `GET` | `/api/sentiment/correlation` | Stored market-sentiment snapshots |

Article filters:

```text
/api/articles?page=1&page_size=20&source=Reuters&label=positive&days=30
```

Supported market symbols are `KLCI`, `MYRUSD`, `^KLSE`, and `MYRUSD=X`.

## Analysis notebook

With the backend virtual environment active, run from the project root:

```powershell
jupyter lab "ml\notebooks\sentimentpulse_analysis.ipynb"
```

Run the ingestion scripts first so the notebook can query article and market
records. Its analysis covers:

- sentiment distributions and model agreement;
- daily sentiment trends;
- Pearson and Spearman correlation;
- topic modelling with LDA;
- a simple sentiment-signal backtest;
- exportable summary metrics.

## Project structure

```text
SentimentPulse-MY/
├── backend/
│   ├── alembic/              # Database migrations
│   ├── app/
│   │   ├── models/           # SQLAlchemy models
│   │   ├── routers/          # FastAPI endpoints
│   │   ├── schemas/          # API response models
│   │   └── services/         # Ingestion, NLP, and correlation logic
│   └── scripts/              # Command-line pipeline entry points
├── frontend/
│   └── src/
│       ├── components/       # Dashboard charts, cards, filters, and table
│       ├── pages/            # Dashboard page
│       └── services/         # API client
├── ml/notebooks/             # Exploratory and statistical analysis
├── docs/                     # README visuals
└── docker-compose.yml        # Local PostgreSQL service
```

## Methodology notes

- FinBERT scores use positive confidence as a positive value, negative
  confidence as a negative value, and `0` for neutral predictions.
- VADER labels use thresholds of `0.05` and `-0.05`.
- Daily FinBERT averages are paired with the next available market session.
- The displayed correlation is a Pearson coefficient. Correlation does not
  imply causation or establish a profitable trading strategy.
- If live RSS and NewsAPI ingestion returns fewer than 20 records, the current
  development pipeline adds synthetic records so the dashboard remains
  demonstrable. Do not mix these fallback records into production research.

## Useful commands

```powershell
# Re-run the complete data pipeline from backend/
python -m scripts.fetch_market
python -m scripts.fetch_news
python -m scripts.run_correlation

# Build the frontend for production
Set-Location "..\frontend"
npm run build

# Stop the local database
Set-Location ".."
docker compose down
```

## Disclaimer

This project is for research and educational use. Its sentiment scores,
correlations, and visualizations are not financial advice.
