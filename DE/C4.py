# C4 - Airflow branching DAG : gym_reminder
# runs every monday 8:00 AM (India time), catchup = False

import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator, BranchPythonOperator
from airflow.operators.bash import BashOperator

local_tz = pendulum.timezone("Asia/Kolkata")   # so 8 AM means 8 AM IST, not UTC


# ---------- python functions ----------
def check_visits():
    # returning a dict -> it gets pushed to XCom automatically
    return {"member": "Neel", "visits": 6}


def decide(ti):
    data = ti.xcom_pull(task_ids="check_visits")
    print("data received:", data)
    if data["visits"] < 8:
        return "send_reminder"      # task_id of the path to follow
    else:
        return "send_thanks"


def update_dashboard(ti):
    data = ti.xcom_pull(task_ids="check_visits")
    print(f"Dashboard updated for {data['member']} with {data['visits']} visits")


# ---------- DAG ----------
with DAG(
    dag_id="gym_reminder",
    start_date=pendulum.datetime(2026, 12, 1, tz=local_tz),
    schedule="0 8 * * 1",           # min=0, hour=8, any day, any month, monday(1)
    catchup=False,
    tags=["gym", "branching"],
) as dag:

    t1_check = PythonOperator(
        task_id="check_visits",
        python_callable=check_visits,
    )

    t2_decide = BranchPythonOperator(
        task_id="decide",
        python_callable=decide,
    )

    t3_reminder = BashOperator(
        task_id="send_reminder",
        bash_command='echo "Hi Neel, you visited only 6 times. Come to the gym more often!"',
    )

    t4_thanks = BashOperator(
        task_id="send_thanks",
        bash_command='echo "Thanks Neel for being regular at the gym!"',
    )

    t5_dashboard = PythonOperator(
        task_id="update_dashboard",
        python_callable=update_dashboard,
        # default is all_success -> it would get skipped because one branch is always skipped
        trigger_rule="none_failed_min_one_success",
    )

    t1_check >> t2_decide >> [t3_reminder, t4_thanks] >> t5_dashboard
