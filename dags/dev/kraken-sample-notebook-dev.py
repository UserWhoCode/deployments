from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-notebook-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:488e7ac4269b78e611ca92d9b34d3e33af5fd8cb'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-sample-notebook@sha256:21390c541d1b12b342f187e5b8bce835aa086b17e24241453aa1006c55b1abe6',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
