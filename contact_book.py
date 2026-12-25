import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("contacts.json")


def load_contacts():
    """Load contacts. A missing or invalid JSON file starts with an empty list."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Notice: contacts.json has an unexpected format. Starting with an empty contact book.")
            return []

        # Keep only valid contact records.
        contacts = []
        for item in data:
            if isinstance(item, dict) and all(key in item for key in ("id", "name", "phone", "email")):
                contacts.append(item)
        return contacts

    except (json.JSONDecodeError, OSError):
        print("Notice: contacts.json is missing or damaged. Starting with an empty contact book.")
        return []


def save_contacts(contacts):
    """Save safely so an interrupted write is less likely to damage the data file."""
    temporary_file = DATA_FILE.with_suffix(".tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4, ensure_ascii=False)
    temporary_file.replace(DATA_FILE)


def next_contact_id(contacts):
    numeric_ids = [c["id"] for c in contacts if isinstance(c.get("id"), int)]
    return max(numeric_ids, default=0) + 1


def add_contact(contacts):
    print("\n--- Add Contact ---")
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Phone: ").strip()
    email = input("Email (optional): ").strip()

    contacts.append({
        "id": next_contact_id(contacts),
        "name": name,
        "phone": phone,
        "email": email
    })
    save_contacts(contacts)
    print("Contact added successfully.")


def list_contacts(contacts):
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found.")
        return

    for contact in sorted(contacts, key=lambda c: c["name"].casefold()):
        print(
            f'ID: {contact["id"]} | Name: {contact["name"]} | '
            f'Phone: {contact["phone"]} | Email: {contact["email"] or "-"}'
        )


def search_contacts(contacts):
    print("\n--- Search Contacts ---")
    query = input("Enter all or part of a name: ").strip().casefold()
    if not query:
        print("Please enter a name to search.")
        return

    matches = [c for c in contacts if query in c["name"].casefold()]
    if not matches:
        print("No matching contacts found.")
        return

    for contact in matches:
        print(
            f'ID: {contact["id"]} | Name: {contact["name"]} | '
            f'Phone: {contact["phone"]} | Email: {contact["email"] or "-"}'
        )


def find_contact_by_id(contacts, contact_id):
    return next((c for c in contacts if c["id"] == contact_id), None)


def edit_contact(contacts):
    print("\n--- Edit Contact ---")
    try:
        contact_id = int(input("Enter contact ID to edit: ").strip())
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    contact = find_contact_by_id(contacts, contact_id)
    if contact is None:
        print("Contact not found.")
        return

    print("Press Enter to keep the current value.")
    new_name = input(f'Name [{contact["name"]}]: ').strip()
    new_phone = input(f'Phone [{contact["phone"]}]: ').strip()
    new_email = input(f'Email [{contact["email"]}]: ').strip()

    if new_name:
        contact["name"] = new_name
    if new_phone:
        contact["phone"] = new_phone
    if new_email:
        contact["email"] = new_email

    save_contacts(contacts)
    print("Contact updated successfully.")


def delete_contact(contacts):
    print("\n--- Delete Contact ---")
    try:
        contact_id = int(input("Enter contact ID to delete: ").strip())
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    contact = find_contact_by_id(contacts, contact_id)
    if contact is None:
        print("Contact not found.")
        return

    confirmation = input(f'Delete {contact["name"]}? (y/n): ').strip().casefold()
    if confirmation == "y":
        contacts.remove(contact)
        save_contacts(contacts)
        print("Contact deleted successfully.")
    else:
        print("Delete cancelled.")


def main():
    contacts = load_contacts()

    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add contact")
        print("2. List contacts")
        print("3. Search contacts")
        print("4. Edit contact")
        print("5. Delete contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Contact book closed. Your saved contacts will be available next time.")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
