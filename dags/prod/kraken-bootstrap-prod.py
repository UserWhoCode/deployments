from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='45 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:7925eccea2f7f84ecb8bd964e98c2cb61249b1a7'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-bootstrap@sha256:ba8202b36064599297f26ac3da240d18511d1ccb6bfdf96597952cdb3d2c1db3',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
