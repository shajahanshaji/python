import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "your_mysql_user",
    "password": "your_mysql_password",
    "database": "address_book_db" 
}

def setup_database():
    """Connects and sets up the database and table."""
    try:
        cnx = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"]
        )
        cursor = cnx.cursor()

        db_name = DB_CONFIG["database"]
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"Database '{db_name}' ensured.")

        cnx.close()
        cnx = mysql.connector.connect(**DB_CONFIG)
        cursor = cnx.cursor()

        create_table_query = """
        CREATE TABLE IF NOT EXISTS contacts (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            phone VARCHAR(20),
            email VARCHAR(100)
        )
        """
        cursor.execute(create_table_query)
        print("Table 'contacts' ensured.")

        return cnx, cursor

    except mysql.connector.Error as err:
        print(f"Database setup error: {err}")
        return None, None

def add_contact(cursor, cnx, name, phone, email):
    """Inserts a new contact into the address book."""
    add_contact_query = (
        "INSERT INTO contacts (name, phone, email) "
        "VALUES (%s, %s, %s)"
    )
    contact_data = (name, phone, email)

    try:
        cursor.execute(add_contact_query, contact_data)
        cnx.commit() 
        print(f"Contact '{name}' added successfully.")
    except mysql.connector.Error as err:
        print(f"Error adding contact: {err}")

def view_contacts(cursor):
    """Retrieves and prints all contacts."""
    try:
        cursor.execute("SELECT id, name, phone, email FROM contacts")
        print("\n--- Address Book Contacts ---")
        for (id, name, phone, email) in cursor:
            print(f"ID: {id}, Name: {name}, Phone: {phone}, Email: {email}")
        print("-----------------------------")
    except mysql.connector.Error as err:
        print(f"Error viewing contacts: {err}")

if __name__ == "__main__":
    cnx, cursor = setup_database()

    if cnx and cursor:
        add_contact(cursor, cnx, "Alice Smith", "555-1234", "alice@example.com")
        add_contact(cursor, cnx, "Bob Johnson", "555-5678", "bob@example.com")

        view_contacts(cursor)

        cursor.close()
        cnx.close()
        print("MySQL connection closed.")