import pendulum
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator


def notify():
    print("Backup complete")


with DAG(
    dag_id="daily_backup",
    schedule="30 23 * * *",
    start_date=pendulum.datetime(2026, 1, 1, tz="Asia/Kolkata"),
    catchup=False,
) as dag:
    export_data = BashOperator(
        task_id="export_data",
        bash_command="echo 'Exporting data for backup'",
    )

    notify_task = PythonOperator(
        task_id="notify",
        python_callable=notify,
    )

    export_data >> notify_task
