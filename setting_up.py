from database.alerts import get_alerts
rows = get_alerts()
print(len(rows))
for r in rows:
    print(r["alert_id"], r["source_ip"], r["rule_name"], r["severity"], r["alert_status"])