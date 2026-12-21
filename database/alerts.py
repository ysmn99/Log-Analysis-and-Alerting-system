from database.connection import get_connection

def ensure_default_alert_rule():
    conn = get_connection()
    command = "SELECT COUNT(*) FROM alert_rules"
    count = conn.execute(command).fetchone()[0]
    if count == 0:
        command2 = "INSERT INTO alert_rules (rule_name, rule_type, threshold, window_minutes, severity) VALUES (?, ?, ?, ?, ?)"
        conn.execute(command2, ("brute force", "failed_login_burst", 5, 5, "high"))
        conn.commit()
    conn.close()

def get_enabled_rules():
    conn = get_connection()
    command = "SELECT * FROM alert_rules WHERE enabled = 1"
    enabled = conn.execute(command).fetchall()
    conn.close()
    return enabled

def get_failed_login_events(import_id):
    conn = get_connection()
    command = "SELECT source_ip, event_time FROM events WHERE import_id = ? AND event_type = 'failed_login' ORDER BY source_ip, event_time"
    cursor = conn.execute(command, (import_id,)).fetchall()
    conn.close()
    return cursor

def insert_alert(rule_id, import_id, source_ip, triggered_at, details): #alert_status has default
    conn = get_connection()
    command = "INSERT INTO alerts (rule_id, import_id, source_ip, triggered_at, details) VALUES (?, ?, ?, ?, ?)"
    conn.execute(command, (rule_id, import_id, source_ip, triggered_at, details))
    conn.commit()
    conn.close()

def resolve_alert(alert_id, user_id, resolved_at):
    conn = get_connection()
    command = "UPDATE alerts SET alert_status = 'resolved', resolved_by = ?, resolved_at = ? WHERE alert_id = ? AND alert_status = 'open'"
    conn.execute(command, (user_id, resolved_at, alert_id))
    conn.commit()
    conn.close()

def get_top_failed_ips():
    conn = get_connection()
    command = "SELECT source_ip, COUNT(*) AS failures FROM events WHERE event_type = 'failed_login' GROUP BY source_ip ORDER BY failures DESC"
    top_failed = conn.execute(command).fetchall()
    conn.close()
    return top_failed

def get_events_by_type():
    conn = get_connection()
    command = "SELECT event_type, COUNT(*) AS total FROM events GROUP BY event_type ORDER BY total DESC"
    events_t = conn.execute(command).fetchall()
    conn.close()
    return events_t

def get_alerts():
    conn = get_connection()
    command = "SELECT alerts.alert_id, alerts.triggered_at, alerts.source_ip, alert_rules.rule_name, alert_rules.severity, alerts.details, alerts.alert_status FROM alerts JOIN alert_rules ON alerts.rule_id = alert_rules.rule_id ORDER BY alerts.triggered_at DESC"
    g_alerts = conn.execute(command).fetchall()
    conn.close()
    return g_alerts