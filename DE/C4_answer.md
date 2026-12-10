C4 Output

C4 - Output of gym_reminder DAG


Command used:
    airflow dags test gym_reminder 2026-12-07

(2026-12-07 is a Monday)


Run log (main lines)
--------------------
[DAG TEST] running task gym_reminder.check_visits
[DAG TEST] running task gym_reminder.decide
data received: {'member': 'Neel', 'visits': 6}
Following branch {'send_reminder'}
Skipping tasks [('send_thanks', -1)]
[DAG TEST] running task gym_reminder.send_reminder
Running command: ['/usr/local/bin/bash', '-c', 'echo "Hi Neel, you visited only 6 times. Come to the gym more often!"']
Hi Neel, you visited only 6 times. Come to the gym more often!
Command exited with return code 0
[DAG TEST] running task gym_reminder.update_dashboard
Dashboard updated for Neel with 6 visits
DagRun Finished: dag_id=gym_reminder, logical_date=2026-12-07 00:00:00+00:00, state=success


Final task states
-----------------
task_id          | state
-----------------+--------
check_visits     | success
decide           | success
send_reminder    | success
send_thanks      | skipped
update_dashboard | success


Result
------
visits = 6, and 6 < 8, so decide chose send_reminder.
send_thanks was SKIPPED.
update_dashboard still ran (success) because of
trigger_rule = "none_failed_min_one_success".
