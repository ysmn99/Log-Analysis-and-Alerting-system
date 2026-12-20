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
