from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def ingest():
    print("Data ingestion...")

def preprocess():
    print("Data preprocessing...")

def train_model():
    print("Training model...")

with DAG('ml_pipeline', start_date=datetime(2026,3,9), schedule_interval='@daily') as dag:
    t1 = PythonOperator(task_id='ingest', python_callable=ingest)
    t2 = PythonOperator(task_id='preprocess', python_callable=preprocess)
    t3 = PythonOperator(task_id='train_model', python_callable=train_model)

    t1 >> t2 >> t3