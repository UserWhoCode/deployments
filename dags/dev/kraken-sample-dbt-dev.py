from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-dbt-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:19b33568408e1e66eb50c43baa264217694ded1c'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-sample-dbt@sha256:1592c4d78a2f6fec63990f24a0e8c797b5ecae529a057f3b00ea7036ec591be3',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
