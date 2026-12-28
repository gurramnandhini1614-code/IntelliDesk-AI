import json
from pathlib import Path
from uuid import uuid4
from datetime import datetime

ticket_file = Path("tickets.json")


def create_support_ticket(issue):

    if ticket_file.exists():
        tickets = json.loads(
            ticket_file.read_text(encoding="utf-8")
        )
    else:
        tickets = []

    ticket = {
        "ticket_id": f"IT-{uuid4().hex[:12].upper()}",
        "issue": issue,
        "status": "Open",
        "created_at": datetime.now().isoformat()
    }

    tickets.append(ticket)

    ticket_file.write_text(
        json.dumps(tickets, indent=4),
        encoding="utf-8"
    )

    return ticket