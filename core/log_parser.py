import re
from datetime import datetime
from pathlib import Path


def parser(path):

    lines_total = 0
    events = []

    with open(path, encoding="utf-8") as logFile:#
    
        for line in logFile:
            if not line.strip():
                continue
            
            lines_total += 1
            raw_line = line.rstrip("\n")
            parts = raw_line.split(" ", 3)

            if len(parts) < 4:
                continue
            if not parts[2].startswith("sshd"):     #sshd is the server used to generate logs so 
                continue                                   #other lines are not relevant
               

            try:
                date_time = datetime.fromisoformat(parts[0])
                date_time = date_time.strftime("%Y-%m-%d %H:%M:%S")
            except ValueError:
                continue

            infoV1 = re.match(r"Failed password for (\S+) from (\S+) port", parts[3])
            infoV2 = re.match(r"Invalid user (\S+) from (\S+) port",parts[3])
            infoV3 = re.match(r"Failed password for invalid user (\S+) from (\S+) port", parts[3])

            infoV4 = re.match(r"Accepted password for (\S+) from (\S+) port", parts[3])
            match = infoV1 or infoV3

            #regex matchs to relevanl found lines in the imported logs

            if match:
                event_type = "failed_login"
                username = match.group(1)
                source_ip = match.group(2)
            elif infoV2:
                event_type = "invalid_user"
                username = infoV2.group(1)
                source_ip = infoV2.group(2)
            elif infoV4:
                event_type = "successful_login"
                username = infoV4.group(1)
                source_ip = infoV4.group(2)
            else:
                continue
            events.append({
                "event_time" : date_time,
                "event_type" : event_type,
                "username" : username,
                "source_ip" : source_ip,
                "raw_line" : raw_line
            })
    
    return events, lines_total

if __name__ == "__main__":
    PROJECT_ROOT = Path(__file__).parent.parent
    LOG_PATH = PROJECT_ROOT / "sample_logs" / "synthetic_auth.log"
    events, lines_total = parser(LOG_PATH)

    print("lines_total: ", lines_total)
    print("lines_parsed: ", len(events))
    
    counts = {}
    for event in events:    #counts accurance of each event مبنستعملهاش دي كانت للتست فقط
        kind = event["event_type"]
        counts[kind] = counts.get(kind, 0) + 1
    print(counts)
