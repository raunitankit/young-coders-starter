"""
Day 3 — Address Book
Save and load contacts using JSON.

What you'll learn today:
- Lists of dictionaries
- Reading and writing files
- JSON (a way to save data your program can read back later)
"""

import json
from pathlib import Path

CONTACTS_FILE = Path("contacts.json")


def load_contacts() -> list:
    """Read contacts from file. Return [] if the file doesn't exist yet."""
    if not CONTACTS_FILE.exists():
        return []
    with CONTACTS_FILE.open("r") as f:
        return json.load(f)


def save_contacts(contacts: list) -> None:
    """Write contacts to file (overwrites)."""
    with CONTACTS_FILE.open("w") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts: list) -> None:
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print(f"✅ Saved {name}.")


def list_contacts(contacts: list) -> None:
    if not contacts:
        print("(No contacts yet.)")
        return
    for i, c in enumerate(contacts, start=1):
        print(f"  {i}. {c['name']} — {c['phone']}")


def main():
    contacts = load_contacts()
    print(f"📇 Address Book — {len(contacts)} contact(s) on file.")

    while True:
        print()
        print("1) Add contact")
        print("2) List contacts")
        print("3) Quit")
        choice = input("> ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("(Pick 1, 2, or 3.)")


if __name__ == "__main__":
    main()


# ─── Stretch goals ──────────────────────────────────────────────────────
# 1. Add a "search by name" option (case-insensitive).
# 2. Add a "delete contact" option.
# 3. Add an email field. (Handle missing emails in old saved contacts!)
