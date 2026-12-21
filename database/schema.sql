CREATE TABLE IF NOT EXISTS hosts
(host_id INTEGER NOT NULL PRIMARY KEY,
host_name TEXT NOT NULL COLLATE NOCASE UNIQUE,
description TEXT);

CREATE TABLE IF NOT EXISTS users
(user_id INTEGER PRIMARY KEY,
user_name TEXT NOT NULL UNIQUE,
password_hash TEXT NOT NULL,
password_salt TEXT NOT NULL,
roles TEXT NOT NULL CHECK (roles IN ('admin', 'analyst')),
created_at TEXT NOT NULL);

CREATE TABLE IF NOT EXISTS log_imports
(host_id INTEGER NOT NULL,
import_id INTEGER PRIMARY KEY,
file_name TEXT NOT NULL,
imported_by INTEGER NOT NULL,
imported_at TEXT NOT NULL,
lines_total INTEGER NOT NULL DEFAULT 0,
lines_parsed INTEGER NOT NULL DEFAULT 0,
FOREIGN KEY (host_id) REFERENCES hosts(host_id),
FOREIGN KEY (imported_by) REFERENCES users(user_id));

CREATE TABLE IF NOT EXISTS events
(event_id INTEGER PRIMARY KEY,
import_id INTEGER NOT NULL,
event_time TEXT NOT NULL,
event_type TEXT NOT NULL,
username TEXT NOT NULL,
source_ip TEXT NOT NULL,
raw_line TEXT NOT NULL,
FOREIGN KEY (import_id) REFERENCES log_imports(import_id));

CREATE TABLE IF NOT EXISTS alert_rules
(rule_id INTEGER PRIMARY KEY,
rule_name TEXT NOT NULL,
rule_type TEXT NOT NULL,
threshold INTEGER NOT NULL,
window_minutes INTEGER NOT NULL,
severity TEXT NOT NULL,
enabled INTEGER NOT NULL DEFAULT 1);

CREATE TABLE IF NOT EXISTS alerts
(alert_id INTEGER PRIMARY KEY,
rule_id INTEGER NOT NULL,
import_id INTEGER NOT NULL,
source_ip TEXT NOT NULL,
triggered_at TEXT NOT NULL,
details TEXT NOT NULL,
alert_status TEXT NOT NULL DEFAULT 'open'
CHECK (alert_status IN ('open', 'resolved')),
resolved_by INTEGER,
resolved_at TEXT,
FOREIGN KEY (rule_id) REFERENCES alert_rules(rule_id),
FOREIGN KEY (import_id) REFERENCES log_imports(import_id),
FOREIGN KEY (resolved_by) REFERENCES users(user_id));py -m gui.events_window