from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='velos-dbt-dev',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 1, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:97013864a017bde0a27e8b7cd791f04b4d7c60c7'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/velos-dbt@sha256:7aa156c9ad85f14f8642cc82d09aa7fcb47482ba41d44b6fae9d62816ad756b6',
        execution_timeout=timedelta(minutes=60),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
