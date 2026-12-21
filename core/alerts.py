from datetime import datetime
from database.alerts import get_enabled_rules, get_failed_login_events, insert_alert
from database.alerts import resolve_alert
def run_alerts(import_id):
    rules = get_enabled_rules()
    rows = get_failed_login_events(import_id)

    times_by_ip = {}
    for row in rows:
        ip = row["source_ip"]
        when = datetime.strptime(row["event_time"], "%Y-%m-%d %H:%M:%S")
        if ip not in times_by_ip:
            times_by_ip[ip] = []
        times_by_ip[ip].append(when)
    for rule in rules:
        n = rule["threshold"]
        window = rule["window_minutes"]
        for ip, time in times_by_ip.items():

            for i in range(len(time) - n + 1):
                span = time[i + n - 1] - time[i]
                if span.total_seconds() <= window * 60:
                    triggered_at = time[i + n - 1].strftime("%Y-%m-%d %H:%M:%S")
                    details = f"{n} failed logins within {window} minutes"
                    insert_alert(rule["rule_id"], import_id, ip, triggered_at, details)
                    break



def resolve(alert_id, user_id):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    resolve_alert(alert_id, user_id, time)