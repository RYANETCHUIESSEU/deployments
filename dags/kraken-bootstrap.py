from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:c470d66cc24b997444d64e63d997b9347f0bb4fe'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/ryanetchuiesseu/kraken-bootstrap:c470d66cc24b997444d64e63d997b9347f0bb4fe',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
