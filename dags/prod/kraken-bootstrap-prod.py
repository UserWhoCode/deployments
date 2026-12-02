from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:a77106aac8e62289d10a58e2ea5e4615688db141'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/userwhocode/kraken-bootstrap@sha256:a02414397f9493381d480120ee91c81ecc73031971e237fb89bf8899845caf1d',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
