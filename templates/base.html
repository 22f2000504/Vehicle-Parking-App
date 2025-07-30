import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    # Drop old tables if needed
    c.execute("DROP TABLE IF EXISTS reservations")
    c.execute("DROP TABLE IF EXISTS parking_spots")
    c.execute("DROP TABLE IF EXISTS parking_lots")
    c.execute("DROP TABLE IF EXISTS users")

    # Users table
    c.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin', 'user'))
        )
    ''')

    # Parking Lots
    c.execute('''
        CREATE TABLE parking_lots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT,
            pincode TEXT,
            price_per_hour INTEGER NOT NULL,
            capacity INTEGER NOT NULL
        )
    ''')

    # Parking Spots
    c.execute('''
        CREATE TABLE parking_spots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lot_id INTEGER NOT NULL,
            spot_number TEXT,
            status TEXT NOT NULL CHECK(status IN ('A', 'O')),
            FOREIGN KEY (lot_id) REFERENCES parking_lots(id)
        )
    ''')

    # Reservations
    c.execute('''
        CREATE TABLE reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            spot_id INTEGER,
            parking_start TEXT,
            parking_end TEXT,
            cost INTEGER,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (spot_id) REFERENCES parking_spots(id)
        )
    ''')

    # Predefined Admin (username: admin, pass: admin123)
    c.execute("INSERT INTO users (username, password, full_name, role) VALUES (?, ?, ?, ?)", 
              ('admin', 'admin123', 'Super Admin', 'admin'))

    conn.commit()
    conn.close()
