from datetime import datetime, time, timedelta, timezone


IST = timezone(timedelta(hours=5, minutes=30), name="IST")
START = datetime(2026, 12, 7, 0, 0, tzinfo=IST)
END = datetime(2026, 12, 12, 23, 59, tzinfo=IST)


def cron_runs(day_matches):
    runs = []
    current_day = START.date()
    while current_day <= END.date():
        run_time = datetime.combine(current_day, time(9, 0), tzinfo=IST)
        if START <= run_time <= END and day_matches(current_day):
            runs.append(run_time)
        current_day += timedelta(days=1)
    return runs


def delta_runs(delta):
    runs = []
    run_time = START
    while run_time <= END:
        runs.append(run_time)
        run_time += delta
    return runs


def print_runs(label, runs):
    print("{}: {} run(s)".format(label, len(runs)))
    for run_time in runs:
        print("  {}".format(run_time.strftime("%a %d %b %Y %H:%M %Z")))


print_runs(
    'i) "0 9 * * MON-FRI"',
    cron_runs(lambda day: day.weekday() < 5)
)

print('ii) "0 9 * *I": invalid cron expression as written')
print_runs(
    '   If intended as daily ("0 9 * * *")',
    cron_runs(lambda day: True)
)
print_runs(
    '   If I was intended as Monday ("0 9 * * 1")',
    cron_runs(lambda day: day.weekday() == 0)
)

print_runs(
    "iii) DeltaTriggerTimetable(timedelta(days=2))",
    delta_runs(timedelta(days=2))
)
