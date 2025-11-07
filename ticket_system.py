import sqlite3
from datetime import datetime

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("tickets.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS tickets (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        description TEXT,
                        priority TEXT,
                        status TEXT DEFAULT 'Open',
                        created_at TEXT,
                        updated_at TEXT
                    )''')
    conn.commit()
    conn.close()

# ---------- CREATE TICKET ----------
def create_ticket():
    title = input("Enter ticket title: ")
    description = input("Enter issue description: ")
    priority = input("Enter priority (Low/Medium/High): ")

    conn = sqlite3.connect("tickets.db")
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO tickets (title, description, priority, created_at, updated_at)
                      VALUES (?, ?, ?, ?, ?)''',
                   (title, description, priority, datetime.now(), datetime.now()))
    conn.commit()
    conn.close()
    print("✅ Ticket created successfully!\n")

# ---------- VIEW ALL TICKETS ----------
def view_tickets():
    conn = sqlite3.connect("tickets.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tickets")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No tickets found.\n")
        return

    print(f"\n{'ID':<5}{'Title':<25}{'Priority':<10}{'Status':<10}{'Updated At'}")
    print("-" * 65)
    for row in rows:
        print(f"{row[0]:<5}{row[1][:24]:<25}{row[3]:<10}{row[4]:<10}{row[6]}")
    print()

# ---------- UPDATE TICKET STATUS ----------
def update_ticket_status():
    ticket_id = input("Enter Ticket ID to update: ")
    new_status = input("Enter new status (Open/In Progress/Resolved/Closed): ")

    conn = sqlite3.connect("tickets.db")
    cursor = conn.cursor()
    cursor.execute('''UPDATE tickets
                      SET status = ?, updated_at = ?
                      WHERE id = ?''',
                   (new_status, datetime.now(), ticket_id))
    conn.commit()
    conn.close()
    print("✅ Ticket status updated successfully!\n")

# ---------- DELETE TICKET ----------
def delete_ticket():
    ticket_id = input("Enter Ticket ID to delete: ")

    conn = sqlite3.connect("tickets.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tickets WHERE id = ?", (ticket_id,))
    conn.commit()
    conn.close()
    print("🗑️ Ticket deleted successfully!\n")

# ---------- MAIN MENU ----------
def main():
    init_db()
    while True:
        print("=== IT SUPPORT TICKET SYSTEM ===")
        print("1. Create Ticket")
        print("2. View All Tickets")
        print("3. Update Ticket Status")
        print("4. Delete Ticket")
        print("5. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_tickets()
        elif choice == "3":
            update_ticket_status()
        elif choice == "4":
            delete_ticket()
        elif choice == "5":
            print("Exiting... Have a great day!")
            break
        else:
            print("❌ Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
