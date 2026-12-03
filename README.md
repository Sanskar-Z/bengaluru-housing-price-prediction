# Bengaluru Housing Price Prediction

[![CI](https://github.com/Sanskar-Z/bengaluru-housing-price-prediction/actions/workflows/ci.yml/badge.svg)](https://github.com/Sanskar-Z/bengaluru-housing-price-prediction/actions/workflows/ci.yml)
[![CD](https://github.com/Sanskar-Z/bengaluru-housing-price-prediction/actions/workflows/cd.yml/badge.svg)](https://github.com/Sanskar-Z/bengaluru-housing-price-prediction/actions/workflows/cd.yml)

**EstateIQ — Machine Learning-Based Real Estate Price Prediction and Interactive Housing Analytics Dashboard for Bengaluru.**

## Overview

Bengaluru Housing Price Prediction is a machine learning-based project designed to estimate residential property prices in Bengaluru using property-related features.

The project combines a trained CatBoost regression model, a FastAPI backend, and a Next.js frontend to provide property price predictions and interactive housing market analytics.

The application, called **EstateIQ**, allows users to explore housing market statistics, analyze individual locations, understand model performance, and estimate property prices using their property details.

## Key Features

- **House Price Prediction:** Estimate residential property prices using property characteristics.
- **Interactive Prediction Form:** Enter property details and select locations using a searchable dropdown.
- **Batch Prediction:** Generate predictions for multiple properties through the backend API.
- **Housing Market Analytics:** Explore overall dataset statistics and housing distributions.
- **Location Analytics:** Analyze listing counts, price statistics, and BHK distributions for individual locations.
- **BHK Analytics:** Explore the distribution of properties across different BHK configurations.
- **Area Type Analytics:** Compare property listings across different area types.
- **Location Search:** Browse available Bengaluru housing locations.
- **Model Performance:** View model information, evaluation metrics, and training details.

## Technology Stack

| Component | Technologies |
| --- | --- |
| Machine Learning | Python, CatBoost |
| Backend | FastAPI, Uvicorn |
| Data Processing | Pandas, NumPy |
| Validation | Pydantic |
| Frontend | Next.js 16, React 19, TypeScript |
| Styling | Tailwind CSS |
| Data Visualization | Recharts |
| HTTP Client | Axios |
| Icons | Lucide React |
| Testing | Pytest, HTTPX |

## Project Structure

```text
bengaluru-housing-price-prediction/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── utils/
│   │
│   ├── data/
│   ├── models/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── app/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── types/
│   ├── public/
│   ├── package.json
│   └── .env.local
│
├── docs/
├── .gitignore
└── README.md
```

## Machine Learning Model

The project uses a **CatBoost Regressor** trained on the Bengaluru housing dataset.

### Input Features

The model uses seven property-related features:

1. Area Type
2. Availability
3. Location
4. Bathroom Count
5. Balcony Count
6. BHK Configuration
7. Total Square Feet

### Model Evaluation Results

| Metric | Value |
| --- | ---: |
| R² Score | 0.8087 |
| RMSE | 34.1782 |
| MAE | 19.539 |

**Evaluation note:** The test partition participated in model selection. Therefore, these metrics should be treated as indicative rather than as a fully independent estimate of generalization performance. Further evaluation using an untouched holdout dataset is recommended.

**Price unit:** The price unit has not yet been independently verified against the dataset documentation.

## Backend Setup

### Prerequisites

- Python 3.13
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Sanskar-Z/bengaluru-housing-price-prediction.git
```

```bash
cd bengaluru-housing-price-prediction
```

### 2. Navigate to the backend

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

If the backend provides an `.env.example` file, copy it to `.env` and configure the required values.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

### 7. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

## Frontend Setup

### Prerequisites

- Node.js
- npm

### 1. Navigate to the frontend

Open a new terminal from the project root:

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Configure environment variables

Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

This variable specifies the FastAPI backend URL used by the frontend.

### 4. Start the development server

```bash
npm run dev
```

The frontend will run at:

`http://localhost:3000`

**Important:** Run the backend and frontend in separate terminals.

## API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Once the backend server is running, visit:

`http://127.0.0.1:8000/docs`

### Main API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | API welcome message |
| GET | `/api/v1/health` | Check API and model health |
| GET | `/api/v1/model-info` | Retrieve model metadata |
| POST | `/api/v1/predict` | Predict an individual house price |
| POST | `/api/v1/predict/batch` | Predict prices for multiple houses |
| GET | `/api/v1/summary` | Retrieve overall dataset statistics |
| GET | `/api/v1/locations` | Retrieve available locations |
| GET | `/api/v1/analytics/location/{location}` | Retrieve location-specific analytics |
| GET | `/api/v1/analytics/bhk` | Retrieve BHK analytics |
| GET | `/api/v1/analytics/area-type` | Retrieve area-type analytics |

## Running Tests

From the backend directory, activate the virtual environment and execute:

```bash
ruff check .
pytest -v
```

The backend test suite includes **25 passing automated tests** (API, validation, service, and model artifact integrity checks).

## CI/CD

The repository uses GitHub Actions for continuous integration and continuous deployment:

- **CI (`.github/workflows/ci.yml`):** Runs on pushes and pull requests to `main` with concurrency cancellation and read-only permissions. Uses a change-detection job on pull requests so docs-only PRs report skipped checks cleanly without blocking branch protection:
  - **Backend (`backend`):** Sets up Python 3.13, installs `backend/requirements-dev.txt`, runs `ruff check .`, and executes `pytest -v` from `backend/`.
  - **Frontend (`frontend`):** Sets up Node.js 22, runs `npm ci`, `npm run lint`, `npx tsc --noEmit`, and `npm run build` with `NEXT_PUBLIC_API_URL=http://localhost:8000`.
  - **Docker (`docker`):** Builds `backend/Dockerfile` with Buildx + GitHub Actions cache, starts the container, and verifies `GET /api/v1/health` returns `healthy`.
- **CD (`.github/workflows/cd.yml`):** Triggers on `workflow_run` after `CI` succeeds on a push to `main` (checking out the exact CI-tested commit SHA) or via `workflow_dispatch`. Deploy jobs target the **`production`** GitHub Environment:
  - **Backend (`deploy-backend`):** Logs in to `ghcr.io` using `GITHUB_TOKEN`, builds and pushes `ghcr.io/<owner>/estateiq-backend:<sha>` and `:latest`, and triggers Render via `RENDER_DEPLOY_HOOK_URL`.
  - **Frontend (`deploy-frontend`):** Builds the Next.js app in `frontend/` with `NEXT_PUBLIC_API_URL` from the `BACKEND_URL` repository variable and deploys prebuilt artifacts to Vercel using the Vercel CLI.
  - **Smoke Test (`smoke-test`):** Polls `${BACKEND_URL}/api/v1/health` (waiting up to 5 minutes for free-tier Render cold starts) and sends a sample `POST /api/v1/predict` request to assert a positive numeric price.

### Reproduce CI Locally

**Backend (from `backend/`):**

```bash
pip install -r requirements-dev.txt
ruff check .
pytest -v
```

**Frontend (from `frontend/`):**

```bash
npm ci
npm run lint
npx tsc --noEmit
NEXT_PUBLIC_API_URL=http://localhost:8000 npm run build
```

*(On Windows PowerShell, set `$env:NEXT_PUBLIC_API_URL="http://localhost:8000"` before `npm run build`.)*

### Run Backend with Docker

Build and run the production backend container from the repository root:

```bash
docker build -t estateiq-backend ./backend
docker run --rm -p 8000:8000 estateiq-backend
```

Verify the health endpoint at `http://127.0.0.1:8000/api/v1/health`.

### Required GitHub Secrets and Variables

Configure these in **GitHub Repository Settings → Secrets and variables → Actions** (or inside the **`production`** environment):

| Name | Type | Purpose | Where to Find It |
| --- | --- | --- | --- |
| `RENDER_DEPLOY_HOOK_URL` | Secret | Triggers a Render redeploy after pushing the image | Render Dashboard → your Web Service → **Settings** → **Deploy Hook** |
| `VERCEL_TOKEN` | Secret | Authenticates Vercel CLI deployments | Vercel Dashboard → **Account Settings** → **Tokens** → **Create** |
| `VERCEL_ORG_ID` | Secret | Identifies your Vercel team/personal scope | `frontend/.vercel/project.json` (`orgId`) after running `vercel link`, or Vercel Team/Account Settings |
| `VERCEL_PROJECT_ID` | Secret | Identifies the target Vercel project | Vercel Project → **Settings** → **General** → **Project ID** (or `.vercel/project.json`) |
| `BACKEND_URL` | Variable | Public Render backend URL baked into the Next.js build and used for smoke tests | Render Dashboard → your Web Service URL (e.g., `https://estateiq-api.onrender.com`, no trailing slash) |

### Production Deployment Notes

- **CORS (`FRONTEND_ORIGINS`):** On Render, set the `FRONTEND_ORIGINS` environment variable on the backend service to your production Vercel URL (for example, `https://estateiq.vercel.app`, or a comma-separated list if using custom domains) so browser requests from Vercel are allowed.
- **Vercel Root Directory:** Because the CD workflow runs Vercel CLI commands inside `frontend/` (`working-directory: frontend`), keep Vercel's dashboard **Root Directory** setting empty/`.` to avoid double-nesting paths during `vercel build`.

## Future Enhancements

- Evaluate the model using an untouched holdout dataset or nested cross-validation.
- Improve prediction accuracy and robustness through additional feature engineering.
- Add more detailed housing market visualizations and comparisons.
- Improve application deployment and production configuration.
- Explore containerization and cloud deployment.

## Project Status

- Machine learning model trained and integrated.
- FastAPI backend and REST API endpoints implemented.
- Backend automated tests implemented.
- Next.js frontend dashboard implemented.
- Property price prediction interface implemented.
- Market analytics and location analytics pages implemented.
- Model performance page implemented.
- Deployment and further model evaluation remain future improvements.

## License

No such license as of now exists.
Add the project's chosen license before distributing the project.
