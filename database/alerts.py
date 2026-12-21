"""SQL for alert rules, alerts and the reports. No logic here, only queries."""
from database.connection import get_connection


def ensure_default_alert_rule():
    """Insert the starter rule (5 failed logins in 5 minutes) only if no rule exists yet."""
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM alert_rules").fetchone()[0]
    if count == 0:
        command = ("INSERT INTO alert_rules (rule_name, rule_type, threshold, window_minutes, severity) "
                   "VALUES (?, ?, ?, ?, ?)")
        conn.execute(command, ("brute force", "failed_login_burst", 5, 5, "high"))
        conn.commit()
    conn.close()


def get_enabled_rules():
    conn = get_connection()
    rules = conn.execute("SELECT * FROM alert_rules WHERE enabled = 1").fetchall()
    conn.close()
    return rules


def get_failed_login_events(import_id):
    """Failed logins of one import, grouped by IP and in time order (the alert engine relies on this)."""
    conn = get_connection()
    command = ("SELECT source_ip, event_time FROM events "
               "WHERE import_id = ? AND event_type = 'failed_login' "
               "ORDER BY source_ip, event_time")
    rows = conn.execute(command, (import_id,)).fetchall()
    conn.close()
    return rows


def insert_alert(rule_id, import_id, source_ip, triggered_at, details):
    # alert_status is not listed: the table gives it the default 'open'
    conn = get_connection()
    command = ("INSERT INTO alerts (rule_id, import_id, source_ip, triggered_at, details) "
               "VALUES (?, ?, ?, ?, ?)")
    conn.execute(command, (rule_id, import_id, source_ip, triggered_at, details))
    conn.commit()
    conn.close()


def resolve_alert(alert_id, user_id, resolved_at):
    """Mark one OPEN alert as resolved. Already-resolved alerts are left untouched."""
    conn = get_connection()
    command = ("UPDATE alerts SET alert_status = 'resolved', resolved_by = ?, resolved_at = ? "
               "WHERE alert_id = ? AND alert_status = 'open'")
    conn.execute(command, (user_id, resolved_at, alert_id))
    conn.commit()
    conn.close()


def delete_alert(alert_id):
    conn = get_connection()
    conn.execute("DELETE FROM alerts WHERE alert_id = ?", (alert_id,))
    conn.commit()
    conn.close()


def get_alerts():
    """All alerts with their rule name and severity (JOIN through the rule_id foreign key)."""
    conn = get_connection()
    command = ("SELECT alerts.alert_id, alerts.triggered_at, alerts.source_ip, "
               "alert_rules.rule_name, alert_rules.severity, alerts.details, alerts.alert_status "
               "FROM alerts JOIN alert_rules ON alerts.rule_id = alert_rules.rule_id "
               "ORDER BY alerts.triggered_at DESC")
    rows = conn.execute(command).fetchall()
    conn.close()
    return rows


def get_top_failed_ips():
    """Report 1: how many failed logins each source IP has, biggest first."""
    conn = get_connection()
    command = ("SELECT source_ip, COUNT(*) AS failures FROM events "
               "WHERE event_type = 'failed_login' GROUP BY source_ip ORDER BY failures DESC")
    rows = conn.execute(command).fetchall()
    conn.close()
    return rows


def get_events_by_type():
    """Report 2: how many events of each type were imported."""
    conn = get_connection()
    command = "SELECT event_type, COUNT(*) AS total FROM events GROUP BY event_type ORDER BY total DESC"
    rows = conn.execute(command).fetchall()
    conn.close()
    return rows
