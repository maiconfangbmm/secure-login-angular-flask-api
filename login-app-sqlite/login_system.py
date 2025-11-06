import sqlite3

# 1. Database Connection and Table Creation
def initialize_database():
    """Connects to the database and creates the 'users' table if it doesn't exist."""
    # Connect to the database file (it will be created if it doesn't exist)
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Create the users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    # Commit the changes and close the connection
    conn.commit()
    conn.close()

# 2. Registration Function
def register_user(username, password):
    """Registers a new user into the database."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    try:
        # The '?' are placeholders to prevent SQL Injection
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        print(f"User '{username}' registered successfully!")
        return True
    except sqlite3.IntegrityError:
        print(f"Error: Username '{username}' already exists.")
        return False
    finally:
        conn.close()

# 3. Login Function
def login_user(username, password):
    """Checks if the provided username and password match a record."""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Select the user with the matching username and password
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    
    # fetchone() returns the first row or None if no match is found
    user = cursor.fetchone()
    conn.close()

    if user:
        print(f"Login successful! Welcome, {username}.")
        return True
    else:
        print("Login failed. Invalid username or password.")
        return False

# --- Main Program Execution ---
if __name__ == '__main__':
    # Initialize the database and create the table
    initialize_database()

    print("--- Registration Test ---")
    # Try to register a new user
    register_user("testuser", "securepassword123")
    register_user("testuser2", "anotherpass") # Second user
    register_user("testuser", "someotherpass") # Attempt to register the first user again (will fail)

    print("\n--- Login Test ---")
    # Test successful login
    login_user("testuser", "securepassword123") 
    
    # Test failed login (wrong password)
    login_user("testuser", "wrongpassword")
    
    # Test failed login (wrong username)
    login_user("nonexistent", "anypassword")