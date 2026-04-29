from connect import connect
import json

# ---------------- ADD CONTACT ----------------
def add_contact():
    conn = connect()
    cur = conn.cursor()

    name = input("Name: ")
    email = input("Email: ")
    birthday = input("Birthday (YYYY-MM-DD): ")

    cur.execute("""
    INSERT INTO contacts(name, email, birthday)
    VALUES (%s, %s, %s)
    ON CONFLICT (name) DO NOTHING
    """, (name, email, birthday))

    conn.commit()
    cur.close()
    conn.close()


# ---------------- ADD PHONE ----------------
def add_phone():
    conn = connect()
    cur = conn.cursor()

    name = input("Contact name: ")
    phone = input("Phone: ")
    type_ = input("Type (home/work/mobile): ")

    cur.execute("CALL add_phone(%s,%s,%s)", (name, phone, type_))
    conn.commit()

    cur.close()
    conn.close()


# ---------------- MOVE GROUP ----------------
def move_group():
    conn = connect()
    cur = conn.cursor()

    name = input("Contact: ")
    group = input("Group: ")

    cur.execute("CALL move_to_group(%s,%s)", (name, group))
    conn.commit()

    cur.close()
    conn.close()


# ---------------- SEARCH ----------------
def search():
    conn = connect()
    cur = conn.cursor()

    word = input("Search: ")

    cur.execute("SELECT * FROM search_contacts(%s)", (word,))
    rows = cur.fetchall()

    for r in rows:
        print(r)

    cur.close()
    conn.close()


# ---------------- FILTER GROUP ----------------
def filter_group():
    conn = connect()
    cur = conn.cursor()

    group = input("Group: ")

    cur.execute("""
    SELECT c.name, g.name
    FROM contacts c
    JOIN groups g ON c.group_id = g.id
    WHERE g.name = %s
    """, (group,))

    for r in cur.fetchall():
        print(r)

    cur.close()
    conn.close()


# ---------------- EXPORT JSON ----------------
def export_json():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    SELECT c.name, c.email, ph.phone
    FROM contacts c
    LEFT JOIN phones ph ON c.id = ph.contact_id
    """)

    data = cur.fetchall()

    with open("contacts.json", "w") as f:
        json.dump(data, f)

    print("Exported!")

    cur.close()
    conn.close()


# ---------------- IMPORT JSON ----------------
def import_json():
    conn = connect()
    cur = conn.cursor()

    with open("contacts.json", "r") as f:
        data = json.load(f)

    for name, email, phone in data:
        cur.execute("""
        INSERT INTO contacts(name, email)
        VALUES (%s,%s)
        ON CONFLICT (name) DO NOTHING
        """, (name, email))

    conn.commit()
    cur.close()
    conn.close()


# ---------------- MENU ----------------
def menu():
    while True:
        print("""
1 Add Contact
2 Add Phone
3 Move Group
4 Search
5 Filter by Group
6 Export JSON
7 Import JSON
8 Exit
""")

        ch = input("Choose: ")

        if ch == "1":
            add_contact()
        elif ch == "2":
            add_phone()
        elif ch == "3":
            move_group()
        elif ch == "4":
            search()
        elif ch == "5":
            filter_group()
        elif ch == "6":
            export_json()
        elif ch == "7":
            import_json()
        elif ch == "8":
            break


menu()