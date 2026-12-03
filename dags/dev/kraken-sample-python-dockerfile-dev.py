from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-python-dockerfile-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:8e6847860d0cdc7fc8347076d5ca0c52063da151'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-sample-python-dockerfile@sha256:be1e9d4972cc0ef6680ce47d1b4d717e2ecba3b97c186db39313d959d1df9c23',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
