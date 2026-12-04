from storage import load_contacts, save_contacts

def add_contact(contacts):
    """Add a new contact"""
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email (optional): ").strip()

    if not name:
        print("Name cannot be empty")
        return
    if not phone:
        print("Phone cannot be empty")
        return
    if any(c["phone"] == phone for c in contacts):
        print("This phone number already exists")
        return

    new_id = max((c["id"] for c in contacts), default=0) + 1
    contacts.append({"id": new_id, "name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact added")


def list_contacts(contacts):
    """Show contacts sorted by name"""
    if not contacts:
        print("Your contact book is empty")
        return

    for c in sorted(contacts, key=lambda x: x["name"]):
        email = c["email"] if c["email"] else "-"
        print(f"{c['id']}. {c['name']} — {c['phone']} — {email}")


def search_contacts(contacts):
    """Search by part of name or phone """
    query = input("Part of name or phone: ").strip().lower()
    if not query:
        print("Search term is empty")
        return

    results = [
        c for c in contacts
        if query in c["name"].lower() or query in c["phone"]]

    if not results:
        print("No contacts found")
        return

    for c in results:
        email = c["email"] if c["email"] else "-"
        print(f"{c['id']}. {c['name']} — {c['phone']} — {email}")


def edit_contact(contacts):
    """Edit a contact."""
    cid = get_int("Contact id: ")
    if cid is None:
        return

    for c in contacts:
        if c["id"] == cid:
            new_name = input(f"New name ({c['name']}): ").strip()
            new_phone = input(f"New phone ({c['phone']}): ").strip()
            new_email = input(f"New email ({c['email'] or '-'}): ").strip()

            if new_name:
                c["name"] = new_name
            if new_phone:
                if any(x["phone"] == new_phone and x["id"] != cid for x in contacts):
                    print("This phone belongs to another contact")
                    return
                c["phone"] = new_phone
            if new_email:
                c["email"] = new_email

            save_contacts(contacts)
            print("Contact updated")
            return
    print("Contact id not found")


def delete_contact(contacts):
    """Delete a contact"""
    cid = get_int("Contact id: ")
    if cid is None:
        return

    for i, c in enumerate(contacts):
        if c["id"] == cid:
            confirm = input(f"Delete '{c['name']}'? (y/n): ").strip().lower()
            if confirm == "y":
                del contacts[i]
                save_contacts(contacts)
                print("Contact deleted")
            else:
                print("Cancelled")
            return
    print("Contact id not found")


def get_int(prompt):
    """Read an integer safely"""
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        print("Please enter a valid number")
        return None


def main():
    """Main menu """
    contacts = load_contacts()

    while True:
        print("\n1) Add  2) List  3) Search  4) Edit  5) Delete  6) Exit")
        choice = input("Choose: ").strip()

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
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()