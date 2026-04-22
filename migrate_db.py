import sqlite3

def migrate():
    conn = sqlite3.connect('d:/ODMS_NextGen_Export/odms.db')
    cursor = conn.cursor()
    
    try:
        cursor.execute("ALTER TABLE donors ADD COLUMN contact VARCHAR(50);")
    except sqlite3.OperationalError:
        pass # Column might already exist
        
    try:
        cursor.execute("ALTER TABLE donors ADD COLUMN address VARCHAR(255);")
    except sqlite3.OperationalError:
        pass
        
    try:
        cursor.execute("ALTER TABLE donors ADD COLUMN past_surgeries TEXT;")
    except sqlite3.OperationalError:
        pass
        
    try:
        cursor.execute("ALTER TABLE donors ADD COLUMN medications TEXT;")
    except sqlite3.OperationalError:
        pass

    try:
        cursor.execute("ALTER TABLE donors ADD COLUMN vitals TEXT;")
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()
    print("Database schema successfully migrated.")

if __name__ == "__main__":
    migrate()
