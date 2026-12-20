from database.connection import get_connection

def get_or_create_host(host_name):
    name_h = host_name.strip()
    conn = get_connection()
    command = "SELECT host_id FROM hosts WHERE host_name = ? "
    row = conn.execute(command, (name_h,)).fetchone()
    if row == None:
        command2 = "INSERT INTO hosts (host_name) VALUES (?)"
        cursor = conn.execute(command2, (name_h,))
        conn.commit()
        host_id = cursor.lastrowid
    else:
        host_id = row["host_id"]

    conn.close()
    return host_id

def insert_import(host_id, file_name, imported_by, imported_at):
    conn = get_connection()
    command = "INSERT INTO log_imports (host_id, file_name, imported_by, imported_at) VALUES (?, ?, ?, ?)"
    cursor = conn.execute(command, (host_id, file_name, imported_by, imported_at,))    
    conn.commit()
    import_id = cursor.lastrowid
    conn.close()
    return import_id

def insert_events(import_id, events):
    conn = get_connection()
    command = "INSERT INTO events (import_id, event_time, event_type, username, source_ip, raw_line) VALUES (?, ?, ?, ?, ?, ?)"
    for event in events:
        conn.execute(command, (import_id, event["event_time"], event["event_type"],
                               event["username"], event["source_ip"], event["raw_line"]))
    conn.commit()
    conn.close()

def update_import_counts(import_id, lines_total, lines_parsed):
    conn = get_connection()
    command = "UPDATE log_imports SET lines_total = ?, lines_parsed = ? WHERE import_id = ?"
    conn.execute(command, (lines_total, lines_parsed, import_id))
    conn.commit()
    conn.close()




