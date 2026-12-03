from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-python-dev',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:2cdb0e1f01f6c5562dedb6fe02f1bbbec1ffc0b4'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-sample-python@sha256:2c7bbbc2cd741e641ab0b27d0636f9b67237eff9c24bdcdd89acf34f0d5103a6',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
