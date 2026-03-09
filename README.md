# MLops Pipeline

End-to-end ML pipeline for training, versioning, and deploying machine learning models.

## Features
- Data ingestion and preprocessing
- Model training and versioning with MLflow
- Scheduled workflow with Airflow
- Automatic logging of metrics and model performance
- Dockerized services for easy deployment

## Architecture
Data source → Preprocessing → Training → MLflow Registry → Deployment

## Example Use Case
- Sentiment analysis on IMDB Movie Reviews
- Versioned models automatically registered
- Ready to deploy via REST API

## Run
1. Start services with Docker Compose
2. Access Airflow UI at `http://localhost:8080`
3. Run pipeline DAG to train and register model