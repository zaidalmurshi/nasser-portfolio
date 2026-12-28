import argparse
import json
import random
from datetime import datetime, timezone
from pathlib import Path
EVENT_TYPES = [
("auth_failed", "medium", "ssh-auth"),
("port_scan", "low", "net-sensor"),
("web_anomaly", "high", "waf-edge"),
("privilege_escalation", "critical", "host-audit"),
]
SYNTHETIC_IPS = [
"198.51.100.14",
"198.51.100.88",
"203.0.113.42",
"10.250.0.19",
]
SYNTHETIC_USERS = ["analyst_demo", "svc_backup", "ops_test", "admin_check"]
def generate_event(seq: int) -> dict:
event_type, severity, source = random.choice(EVENT_TYPES)
return {
"seq": seq,
"timestamp": datetime.now(timezone.utc).isoformat(),
"source": source,
"event_type": event_type,
"severity": severity,
"src_ip": random.choice(SYNTHETIC_IPS),
"user": random.choice(SYNTHETIC_USERS),
"synthetic": True,
}
def main() -> None:
parser = argparse.ArgumentParser(description="Generate synthetic SIEM events in JSON.")
parser.add_argument("--count", type=int, default=20, help="Number of events to generate")
parser.add_argument("--out", type=str, default="synthetic_events.json", help="Output JSON file")
args = parser.parse_args()
events = [generate_event(i + 1) for i in range(max(1, args.count))]
summary = {}
for ev in events:
sev = ev["severity"]
summary[sev] = summary.get(sev, 0) + 1
payload = {
"generated_count": len(events),
"severity_summary": summary,
"events": events,
}
out_path = Path(args.out)
out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
print(f"Wrote {len(events)} synthetic events to {out_path.resolve()}")
print("Severity summary:", summary)
if name == "main":
main()
