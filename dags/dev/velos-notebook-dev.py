from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='velos-notebook-dev',
    schedule='0 7 * * 1',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 0, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:053f4614cfeb3c17ae6ea62dbfdfce5056ae819e'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/velos-notebook@sha256:0ac70b1c8e404eef622595b073e19cd2dfc0153f932f184736e5bafb22395b7c',
        execution_timeout=timedelta(minutes=10),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
