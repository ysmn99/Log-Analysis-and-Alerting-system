"""Alert engine: turns imported failed logins into alerts using the rules in the database."""
from datetime import datetime
from database.alerts import get_enabled_rules, get_failed_login_events, insert_alert, resolve_alert


def run_alerts(import_id):
    rules = get_enabled_rules()
    rows = get_failed_login_events(import_id)

    # group the failure times by IP: {"1.2.3.4": [time1, time2, ...]}
    times_by_ip = {}
    for row in rows:
        ip = row["source_ip"]
        when = datetime.strptime(row["event_time"], "%Y-%m-%d %H:%M:%S")
        if ip not in times_by_ip:
            times_by_ip[ip] = []
        times_by_ip[ip].append(when)

    for rule in rules:
        n = rule["threshold"]              # how many failures make an alert
        window = rule["window_minutes"]    # ... inside how many minutes
        for ip, times in times_by_ip.items():
            # slide a group of n consecutive failures along the sorted times;
            # if the first and last of a group are within the window, it is a burst
            for i in range(len(times) - n + 1):
                span = times[i + n - 1] - times[i]
                if span.total_seconds() <= window * 60:
                    triggered_at = times[i + n - 1].strftime("%Y-%m-%d %H:%M:%S")
                    details = f"{n} failed logins within {window} minutes"
                    insert_alert(rule["rule_id"], import_id, ip, triggered_at, details)
                    break   # one alert per IP per rule is enough


def resolve(alert_id, user_id):
    """Called by the GUI: records who resolved the alert and when."""
    resolved_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    resolve_alert(alert_id, user_id, resolved_at)
