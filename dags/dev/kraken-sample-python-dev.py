from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-python-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:1e159e10d8deea67187ff2b7f4f0f1a86d9268d6'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-sample-python@sha256:e1801ab041ca10370f1d7015168fbfb163b2da1080d73f3e2c5480f74515e124',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
