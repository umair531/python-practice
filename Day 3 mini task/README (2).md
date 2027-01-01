# Titanic Summary API

Cleans a public CSV with pandas, loads it into SQLite and serves a summary with FastAPI.

## Data
Titanic passengers (`titanic.csv`), from https://github.com/datasciencedojo/datasets

## Cleaning
- Removed duplicate rows and kept only the needed columns
- Filled missing ages with the median age
- Filled missing boarding ports with the most common port

## Run with Docker
    docker build -t titanic-api .
    docker run -d -p 8000:8000 --name titanic titanic-api

## Endpoint
`GET /summary` returns passengers, survivors, survival percentage and average fare for each class.

Open http://localhost:8000/summary or http://localhost:8000/docs
