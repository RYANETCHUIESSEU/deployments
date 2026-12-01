from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

IMAGE = "ghcr.io/ryanetchuiesseu/kraken-bootstrap:112976b0013dbd4c746c4f4004400c4eda8b4bef"

with DAG(
    dag_id="kraken_bootstrap",
    schedule="30 7 * * *",
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken"],
):
    DockerOperator(
        task_id="run_job",
        image=IMAGE,
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )




















