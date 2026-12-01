from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:ac965780473c4ae7f65ed8d7fee80a6cc146ba7f'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-bootstrap:ac965780473c4ae7f65ed8d7fee80a6cc146ba7f',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
