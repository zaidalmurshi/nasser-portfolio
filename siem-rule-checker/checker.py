import json
import sys
from collections import Counter
from pathlib import Path


def check_events(events: list[dict]) -> list[str]:
    alerts = []
    auth_failures = Counter()

    for ev in events:
        if ev.get("event_type") == "privilege_escalation":
            alerts.append(
                f"[CRITICAL] privilege_escalation from {ev.get('src_ip')} user={ev.get('user')}"
            )
        if ev.get("event_type") == "auth_failed":
            auth_failures[ev.get("src_ip")] += 1

    for ip, count in auth_failures.items():
        if count >= 3:
            alerts.append(f"[HIGH] {count} auth_failed events from {ip}")

    return alerts


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 checker.py <events.json>")
        sys.exit(1)

    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    events = data.get("events", [])
    alerts = check_events(events)

    print(f"Analyzed {len(events)} events -> {len(alerts)} alerts")
    for alert in alerts:
        print(" -", alert)


if __name__ == "__main__":
    main()
