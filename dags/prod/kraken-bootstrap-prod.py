from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:67626ff0210e94de071c31f5fc35a0ad49241735'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-bootstrap@sha256:3ea8e8a477448c58e06dd70a70adcf6fe0b6db3f39edd718cb20f4fb7b773806',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
