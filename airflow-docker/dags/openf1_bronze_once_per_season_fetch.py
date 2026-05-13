from airflow.sdk import DAG
from datetime import datetime, timedelta
from airflow.providers.standard.operators.bash import BashOperator

BRONZE_ENV = {
    "SEASON": "2026",
    "GCS_BUCKET": "complete-f1",
    "GCS_MEDAL_PUSH": "bronze",
    "GOOGLE_APPLICATION_CREDENTIALS": "/opt/airflow/secrets/airflow-gcp.json",
}

MEETINGS_SCRIPT = "/opt/airflow/scripts/bronze/meetings.py"
SESSIONS_SCRIPT = "/opt/airflow/scripts/bronze/sessions.py"

with DAG(
    dag_id="openf1_bronze_once_per_season_fetch",
    description="Fetch Meetings, Sessions, and Drivers for the current season",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
        "env": BRONZE_ENV,
    },
    tags=["bronze", "openf1"],
) as dag:
    meetings = BashOperator(
        task_id="bronze_meetings_to_gcs",
        bash_command=f'python "{MEETINGS_SCRIPT}"',
        env=BRONZE_ENV,
    )
    sessions = BashOperator(
        task_id="bronze_sessions_to_gcs",
        bash_command=f'python "{SESSIONS_SCRIPT}"',
        env=BRONZE_ENV,
    )

    meetings >> sessions
