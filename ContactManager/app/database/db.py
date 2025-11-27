import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1998",
        database="contact_db"
    )

def get_all_contacts():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, phone, email FROM contacts")
    contacts = cursor.fetchall()
    conn.close()
    return contacts

def add_contact(name, phone, email):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)", (name, phone, email))
    conn.commit()
    conn.close()

def update_contact(contact_id, name, phone, email):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE contacts SET name = %s, phone = %s, email = %s WHERE id = %s", (name, phone, email, contact_id))
    conn.commit()
    conn.close()

def delete_contact(contact_id):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contacts WHERE id = %s", (contact_id,))
    conn.commit()
    conn.close()
