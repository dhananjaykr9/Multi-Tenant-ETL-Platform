from datetime import datetime

from airflow.decorators import dag
from airflow.operators.empty import EmptyOperator
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.providers.amazon.aws.operators.glue_crawler import GlueCrawlerOperator
from airflow.providers.amazon.aws.operators.lambda_function import (
    LambdaInvokeFunctionOperator,
)


@dag(
    dag_id="multi_tenant_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["aws", "etl", "multi-tenant"],
)
def multi_tenant_etl_pipeline():

    # Start Task
    start = EmptyOperator(
        task_id="start",
    )

    # Invoke Lambda
    invoke_lambda = LambdaInvokeFunctionOperator(
        task_id="invoke_lambda",
        function_name="multi-tenant-data-generator",
    )

    # Run Glue ETL Job
    run_glue_job = GlueJobOperator(
        task_id="run_glue_job",
        job_name="multi-tenant-etl",
        wait_for_completion=True,
    )

    # Run Glue Crawler
    run_glue_crawler = GlueCrawlerOperator(
        task_id="run_glue_crawler",
        config={
            "Name": "multi-tenant-crawler",
        },
        wait_for_completion=True,
    )

    # End Task
    end = EmptyOperator(
        task_id="end",
    )

    # Task Dependencies
    start >> invoke_lambda >> run_glue_job >> run_glue_crawler >> end


dag = multi_tenant_etl_pipeline()