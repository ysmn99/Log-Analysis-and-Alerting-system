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
