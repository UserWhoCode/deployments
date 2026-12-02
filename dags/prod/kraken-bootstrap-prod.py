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
        image='ghcr.io/userwhocode/kraken-bootstrap@sha256:b6d5831f536b028b3c33d23e90a4c480581b80acb84032cb34a720a17cb5193e',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
