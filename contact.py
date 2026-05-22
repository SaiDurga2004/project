import sqlite3


class ContactDB:
    def __init__(self, db_name="contact.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._create_table()

    def _create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT UNIQUE NOT NULL,
                email TEXT
            )
        """)
        self.conn.commit()

    def add_contact(self, name, phone, email=None):
        try:
            self.cursor.execute(
                "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
                (name, phone, email)
            )
            self.conn.commit()
            print("Contact added successfully.")
        except sqlite3.IntegrityError:
            print("Error: Phone number already exists.")

    def view_contacts(self):
        self.cursor.execute("SELECT * FROM contacts")
        rows = self.cursor.fetchall()

        if not rows:
            print("No contacts found.")
            return

        for r in rows:
            print(f"ID: {r[0]} | Name: {r[1]} | Phone: {r[2]} | Email: {r[3]}")

    def search_contact(self, keyword):
        self.cursor.execute("""
            SELECT * FROM contacts
            WHERE name LIKE ? OR phone LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%"))

        rows = self.cursor.fetchall()

        if not rows:
            print("No matching contacts found.")
            return

        for r in rows:
            print(f"ID: {r[0]} | Name: {r[1]} | Phone: {r[2]} | Email: {r[3]}")

    def update_contact(self, contact_id, name=None, phone=None, email=None):
        contact = self.cursor.execute(
            "SELECT * FROM contacts WHERE id = ?",
            (contact_id,)
        ).fetchone()

        if not contact:
            print("Contact not found.")
            return

        new_name = name if name else contact[1]
        new_phone = phone if phone else contact[2]
        new_email = email if email else contact[3]

        try:
            self.cursor.execute("""
                UPDATE contacts
                SET name = ?, phone = ?, email = ?
                WHERE id = ?
            """, (new_name, new_phone, new_email, contact_id))

            self.conn.commit()
            print("Contact updated successfully.")
        except sqlite3.IntegrityError:
            print("Error: Phone number already exists.")

    def delete_contact(self, contact_id):
        self.cursor.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
        self.conn.commit()

        if self.cursor.rowcount == 0:
            print("Contact not found.")
        else:
            print("Contact deleted successfully.")

    def count_contacts(self):
        self.cursor.execute("SELECT COUNT(*) FROM contacts")
        return self.cursor.fetchone()[0]


def main():
    db = ContactDB()

    while True:
        print("\n--- CONTACT BOOK ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Count Contacts")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email (optional): ") or None
            db.add_contact(name, phone, email)

        elif choice == "2":
            db.view_contacts()

        elif choice == "3":
            keyword = input("Search keyword: ")
            db.search_contact(keyword)

        elif choice == "4":
            cid = int(input("Contact ID: "))
            name = input("New name (enter to skip): ") or None
            phone = input("New phone (enter to skip): ") or None
            email = input("New email (enter to skip): ") or None
            db.update_contact(cid, name, phone, email)

        elif choice == "5":
            cid = int(input("Contact ID: "))
            db.delete_contact(cid)

        elif choice == "6":
            print("Total contacts:", db.count_contacts())

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()