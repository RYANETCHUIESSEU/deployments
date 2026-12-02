from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:40a124ab180b8a09f57c0e0124faad8bf9ba3938'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/ryanetchuiesseu/kraken-bootstrap:40a124ab180b8a09f57c0e0124faad8bf9ba3938',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
