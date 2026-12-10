B8 Answer

The scheduling window is from Monday, 7 December 2026 at 00:00 through
Saturday, 12 December 2026 at 23:59**, Asia/Kolkata. With `catchup=True`,
Airflow creates the scheduled runs in that window.

| Schedule | Runs | Scheduled run times (Asia/Kolkata) |
|---|---:|---|
| i) `CronTriggerTimetable("0 9 * * MON-FRI", ...)` | **5** | Dec 7, 8, 9, 10, and 11 at 09:00 |
| ii) `CronTriggerTimetable("0 9 * *I", ...)` | **Invalid as written** | The cron expression is malformed. If the intended expression was `0 9 * * *` (daily at 09:00), it creates **6** runs: Dec 7–12 at 09:00. If the final `I` was meant to be `1` (Monday), the valid expression is `0 9 * * 1`, which creates **1** run: Dec 7 at 09:00. |
| iii) `DeltaTriggerTimetable(timedelta(days=2))` | **3** | Dec 7, 9, and 11 at 00:00 |

`B8.py` prints these run dates. It uses Python's standard library so the
date calculation can be run without an Airflow installation.
