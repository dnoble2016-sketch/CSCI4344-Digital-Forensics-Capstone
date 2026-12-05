"""Read a preserved Linux journal using journalctl. Requires Python 3 and systemd."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("journal", type=Path)
args = parser.parse_args()
with args.journal.open("rb") as source:
    digest = hashlib.sha256()
    for block in iter(lambda: source.read(1024 * 1024), b""):
        digest.update(block)
print("Journal SHA-256", digest.hexdigest())
subprocess.run(["journalctl", "--verify", "--file", str(args.journal)], check=True)
output = subprocess.check_output(["journalctl", "--no-pager", "--file", str(args.journal), "-o", "json"])
records = [json.loads(line) for line in output.splitlines()]
print("Entries", len(records))
for record in records:
    service = record.get("SYSLOG_IDENTIFIER", "")
    if service in {"sshd", "sshd-session", "anacron", "CRON", "systemd-timesyncd"}:
        timestamp = datetime.fromtimestamp(int(record["__REALTIME_TIMESTAMP"]) / 1000000, timezone.utc)
        print(timestamp.isoformat(), service, record.get("MESSAGE", ""))
