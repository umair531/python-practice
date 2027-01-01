# Titanic Summary API

Cleans the public Titanic CSV with pandas, loads it into SQLite, compares two
decision trees (train/test split, overfitting) and serves one FastAPI endpoint.

Data: https://github.com/datasciencedojo/datasets

## Run with Docker
    docker build -t titanic-final .
    docker run -d -p 8000:8000 --name final titanic-final

Then open http://localhost:8000/summary
