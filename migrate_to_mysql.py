import sqlite3
import sqlalchemy
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
import asyncio
from backend.app.database import engine as mysql_engine, Base
from backend.app.models import Hospital, Donor, Recipient, Organ, Transplant, Admin

# Load environment variables
load_dotenv()

# SQLite connection
SQLITE_DB_PATH = 'odms.db'

async def migrate_data():
    # 1. Create tables in MySQL if they don't exist
    async with mysql_engine.begin() as conn:
        # We need to drop if we want a fresh start, but for now let's just create
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    
    # 2. Connect to SQLite
    sqlite_conn = sqlite3.connect(SQLITE_DB_PATH)
    sqlite_conn.row_factory = sqlite3.Row
    sqlite_cursor = sqlite_conn.cursor()

    # 3. Connect to MySQL (Sync for data migration simplicity)
    # Using the sync version of the URL for data pump
    mysql_url = os.getenv("DATABASE_URL", "mysql+aiomysql://odms_user:odms_password@localhost:3306/odms_db")
    sync_mysql_url = mysql_url.replace("mysql+aiomysql://", "mysql+pymysql://")
    
    # Check if pymysql is available
    try:
        import pymysql
    except ImportError:
        print("Installing pymysql for migration...")
        os.system("pip install pymysql")
        import pymysql

    sync_engine = create_engine(sync_mysql_url)
    Session = sessionmaker(bind=sync_engine)
    session = Session()

    tables = [
        ('hospitals', Hospital),
        ('admins', Admin),
        ('donors', Donor),
        ('recipients', Recipient),
        ('organs', Organ),
        ('transplants', Transplant)
    ]

    try:
        for table_name, model_class in tables:
            print(f"Migrating table: {table_name}...")
            sqlite_cursor.execute(f"SELECT * FROM {table_name}")
            rows = sqlite_cursor.fetchall()
            
            for row in rows:
                data = dict(row)
                # Create a model instance
                instance = model_class(**data)
                session.merge(instance) # Use merge to handle existing records
            
            session.commit()
            print(f"Successfully migrated {len(rows)} records for {table_name}.")

        print("\nMigration complete! You can now see the data in MySQL Workbench.")
    except Exception as e:
        print(f"Error during migration: {e}")
        session.rollback()
    finally:
        session.close()
        sqlite_conn.close()

if __name__ == "__main__":
    asyncio.run(migrate_data())
