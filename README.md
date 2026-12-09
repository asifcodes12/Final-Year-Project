# CareerMatch AI

A full-stack resume analysis and job matching application built around locally trained machine-learning models.

## Features

- Upload a resume PDF for text extraction
- Predict the resume category
- Extract known skills
- Browse and filter generated job listings
- Compare a resume against a job using the trained matcher
- View matched and missing skills

## Architecture

- `ml-service/`: Flask API and saved category, TF-IDF, Doc2Vec, and matcher models
- `server/`: Express API that loads job data and proxies ML requests
- `client/`: React and Vite web interface
- `Dataset/`: Generated job listings and local resume datasets

## Data handling

Resume PDFs and resume CSVs are intentionally excluded from this repository because they contain personal information. The generated `Dataset/seed_jobs.csv` is included for the jobs API. To retrain the models, provide your own resume dataset locally at `Dataset/resume.csv`; do not commit it.

## Run locally

Create or activate the existing Python environment, then start the ML service:

```powershell
cd ml-service
..\.venv\Scripts\python.exe app.py
```

In a second terminal, start the Express API:

```powershell
cd server
npm install
npm run dev
```

In a third terminal, start the React application:

```powershell
cd client
npm install
npm run dev
```

Open `http://127.0.0.1:5173`.

## API

- `GET /api/health` - checks both services
- `GET /api/jobs` - lists/filter jobs
- `POST /api/analyze` - uploads a PDF resume
- `POST /api/match` - compares resume and job text

The Flask ML service runs on port `5001`; Express runs on port `5000`.
