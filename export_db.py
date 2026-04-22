import os
from sqlalchemy import create_engine, inspect, text
from dotenv import load_dotenv

load_dotenv()

def export_db_to_markdown():
    # Use the DATABASE_URL from .env
    db_url = os.getenv("DATABASE_URL", "mysql+pymysql://odms_user:odms_password@localhost:3306/odms_db")
    
    # Ensure we use a sync engine for this script
    if "aiomysql" in db_url:
        db_url = db_url.replace("mysql+aiomysql://", "mysql+pymysql://")
    elif "aiosqlite" in db_url:
        db_url = db_url.replace("sqlite+aiosqlite:///", "sqlite:///")

    try:
        engine = create_engine(db_url)
        inspector = inspect(engine)
        
        output = "# Database Snapshot (MySQL Edition)\n\n"
        
        tables = inspector.get_table_names()
        
        for table in tables:
            output += f"## Table: {table}\n\n"
            
            with engine.connect() as connection:
                result = connection.execute(text(f"SELECT * FROM {table}"))
                columns = result.keys()
                
                # Column headers
                output += "| " + " | ".join(columns) + " |\n"
                output += "| " + " | ".join(["---"] * len(columns)) + " |\n"
                
                # Rows
                for row in result:
                    formatted_row = [str(val) if val is not None else "" for val in row]
                    output += "| " + " | ".join(formatted_row) + " |\n"
            
            output += "\n"
            
        with open('db_snapshot.md', 'w') as f:
            f.write(output)
        print("Database snapshot successfully exported from MySQL to db_snapshot.md")
        
    except Exception as e:
        print(f"Failed to export database: {e}")

if __name__ == "__main__":
    export_db_to_markdown()
