from database.connection import get_connection
def search_events(text, event_type):
    command = "SELECT event_id, event_time, event_type, username, source_ip FROM events WHERE 1=1" 
    values = []
    if text:
        command += " AND (username LIKE ? OR source_ip LIKE ?)"
        pattern = "%" + text + "%"
        values.append(pattern)
        values.append(pattern)

    if event_type and event_type != "All":
        command += " AND event_type = ?"
        values.append(event_type)

    command += " ORDER BY event_time DESC"

    conn = get_connection()
    row = conn.execute(command, values).fetchall()
    return row

