from datetime import datetime 
from pathlib import Path
from core.log_parser import parser
from core.alerts import run_alerts
from database.imports import get_or_create_host, insert_import, insert_events, update_import_counts

def import_log(path, host_name, user_id):
    events, lines_total = parser(path)

    if not events:
        raise ValueError("no valid log lines")

    host_id = get_or_create_host(host_name)

    when = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    import_id = insert_import(host_id, Path(path).name, user_id, when)
    insert_events(import_id, events)
    update_import_counts(import_id, lines_total, len(events))
    run_alerts(import_id)
    return import_id