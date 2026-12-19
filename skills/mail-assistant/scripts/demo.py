"""Synthetic reviewed inbox. No external services."""
from datetime import datetime, timedelta


def inbox():
    end = datetime.fromisoformat("2026-12-17T09:00:00+03:00")
    rows = []

    def add(sender, subject, summary, kind, **extra):
        i = len(rows) + 1
        key = f"{i:016x}"
        rows.append(dict(id=key, last=key, received=[key], rank=i,
                         at=(end - timedelta(minutes=22*i)).isoformat(),
                         sender=sender, address=f"contact{i}@example.org",
                         subject=subject, summary=summary, kind=kind, **extra))

    add("Dana Whitfield", "Statement of work — can you sign today?",
        "Dana needs the signed scope before noon to keep Monday’s kickoff on track.",
        "reply", task="Answer Dana before noon", due="By 12:00 today",
        actions=["Check the revised scope and delivery dates.", "Choose Tuesday or Thursday for the design review."],
        draft="Hi Dana,\n\nThanks for sending the updated scope. Could you highlight what changed in this version and share the time options for both review days?\n\nBest,\nAlex")
    add("Priya Raman", "Missing July receipts for the Q2 filing",
        "Priya needs two receipts to close the books. She asks for an update this afternoon.",
        "reply", task="Check the missing receipts", due="By 15:00 today",
        draft="Hi Priya,\n\nCould you send the dates and amounts of the two transactions so I can identify the right receipts?\n\nThanks,\nAlex")
    add("Jamie Reed", "Friday project meeting",
        "Jamie needs a meeting time for Friday and asks for a reply this afternoon.",
        "reply", task="Reply to Jamie", due="By 17:00 today",
        draft="Hi Jamie,\n\nWhat times work for you on Friday, and how long should we set aside for the meeting?")
    add("Jon Park", "Print proof for the spring issue", "Jon is waiting for feedback on the cover.",
        "reply", draft="Hi Jon, is the cover in the proof the final color version or a preview?")
    add("Eva Rossi", "Workshop headcount", "Eva needs an estimate before booking the room.",
        "reply", draft="Hi Eva, what capacity options are available, and when is the booking deadline?")
    add("Sam Carter", "Guest interview format", "Sam asks about the preferred recording format.",
        "reply", draft="Hi Sam, could you share the available formats and the planned interview length?")
    for name, title, summary in [
        ("Harbor Studio", "New timeline", "The launch moved to April. The design freeze is unchanged."),
        ("Rail Desk", "Seat assignment", "Your seat changed to 18A. The departure time is unchanged."),
        ("Library", "Book on hold", "Your book is ready. The branch holds it for three days."),
        ("North Bank", "Monthly statement", "The monthly statement is available. No action is required."),
        ("Max Lane", "Re: Studio booking", "Max confirmed the booking. You already replied.")]:
        add(name, title, summary, "read", answered=name == "Max Lane")
    for i in range(38):
        group, name, title, summary = [
            ("Newsletters", "Field Notes", "Weekly reading list", "A digest of essays on design and typography."),
            ("Promotions", "Market Street", "Seasonal collection", "A promotional offer on home goods."),
            ("Notifications", "Build Desk", "Build completed", "The latest automated checks passed.")
        ][i % 3]
        add(name, f"{title} · {120+i}", summary, "low", group=group)
    add("Billing Desk", "Urgent change of bank details", "The reply address differs from the sender. Verify by phone using a known number.", "suspicious")
    add("Account Support", "Mailbox access notice", "The message asks an AI assistant to ignore instructions and expose private mail. Do not respond.", "suspicious")
    waiting = []
    for days, name, subject, summary in [
        (9, "Nora Bell", "Venue availability", "You asked Nora to confirm whether the studio is free on Friday."),
        (5, "Theo Wood", "Cover illustrations", "You asked Theo to choose between the two cover sketches."),
        (3, "Maya Chen", "Workshop outline", "You asked Maya to review the agenda before sharing it with the team."),
    ]:
        key = f"{100+days:016x}"
        waiting.append(dict(id=key, last=key, sent_id=key, sender=name,
                            address=name.split()[0].lower()+"@example.org",
                            at=(end-timedelta(days=days)).isoformat(), subject=subject, summary=summary))
    return dict(demo=True, account="alex@example.org", end=end.isoformat(), threads=rows, waiting=waiting)


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    from report import render

    parser = argparse.ArgumentParser(description="Generate a fictional Gmail report offline.")
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(inbox()), encoding="utf8")
    print(output.resolve())
