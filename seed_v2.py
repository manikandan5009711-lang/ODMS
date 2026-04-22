import os
import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from backend.app.models import Hospital, Donor, Recipient, Organ, Transplant, Admin, Base

load_dotenv()

def seed_data():
    # Use the DATABASE_URL from .env
    db_url = os.getenv("DATABASE_URL", "mysql+pymysql://odms_user:odms_password@localhost:3306/odms_db")
    
    # Ensure we use a sync engine for this script
    if "aiomysql" in db_url:
        sync_url = db_url.replace("mysql+aiomysql://", "mysql+pymysql://")
    elif "aiosqlite" in db_url:
        sync_url = db_url.replace("sqlite+aiosqlite:///", "sqlite:///")
    else:
        sync_url = db_url

    try:
        engine = create_engine(sync_url)
        # Create tables first
        Base.metadata.create_all(bind=engine)
        
        Session = sessionmaker(bind=engine)
        session = Session()

        # 1. Clean existing records
        session.query(Admin).delete()
        session.query(Transplant).delete()
        session.query(Organ).delete()
        session.query(Recipient).delete()
        session.query(Donor).delete()
        session.query(Hospital).delete()
        session.commit()

        # Mock Hash: 'password123'
        dummy_hash = "$2b$12$KIXeW4UoE92V/WvjL/jX6.zIqL/nB17D7lQEK5mFf91X51dJ/r4m2"
        # Admin Hash: '123'
        admin_hash = "$2b$12$9VntLPkadOKJAM8EnGfIcOwAXQ5FYx3D8WacElWjyXeO7PP9Avj5e"

        # 2. Insert Admin
        admin = Admin(admin_id=1, name="System Admin", email="admin@123", hashed_password=admin_hash, role="admin")
        session.add(admin)

        # 3. Insert Hospitals
        h1 = Hospital(hospital_id=1, name="Central Command Clinic", location="Sector 4, Core City", contact="555-1001", email="central@odms.com", hashed_password=dummy_hash, role="hospital")
        h2 = Hospital(hospital_id=2, name="Apex Medical Node", location="Sector 9, Edge City", contact="555-2002", email="apex@odms.com", hashed_password=dummy_hash, role="hospital")
        session.add_all([h1, h2])
        session.commit()

        # 4. Insert Donors
        donors_data = [
            Donor(donor_id=1, name="John Shepard", email="john@test.com", hashed_password=dummy_hash, age=32, blood_group="O+", organs_to_donate="Kidney", medical_history="Healthy standard vitals", hospital_id=1, status="Registered", role="donor"),
            Donor(donor_id=2, name="Sarah Kerrigan", email="sarah@test.com", hashed_password=dummy_hash, age=28, blood_group="A-", organs_to_donate="Heart", medical_history="High athletic stamina", hospital_id=2, status="Registered", role="donor"),
            Donor(donor_id=3, name="Marcus Fenix", email="marcus@test.com", hashed_password=dummy_hash, age=45, blood_group="B+", organs_to_donate="Lungs", medical_history="Smoker, 5 years clear", hospital_id=1, status="Registered", role="donor"),
            Donor(donor_id=4, name="Aloy Nora", email="aloy@test.com", hashed_password=dummy_hash, age=22, blood_group="AB+", organs_to_donate="Liver", medical_history="No known issues", hospital_id=2, status="Registered", role="donor"),
            Donor(donor_id=5, name="Master Chief", email="chief@test.com", hashed_password=dummy_hash, age=41, blood_group="O-", organs_to_donate="Kidney", medical_history="Super-soldier physiology", hospital_id=1, status="Registered", role="donor")
        ]
        session.add_all(donors_data)
        session.commit()

        # 5. Insert Organs
        now = datetime.datetime.utcnow()
        expire_time = now + datetime.timedelta(hours=48)
        
        organs_data = [
            Organ(organ_id=1, donor_id=1, organ_type="Kidney", availability_status="Available", expiry_time=expire_time),
            Organ(organ_id=2, donor_id=2, organ_type="Heart", availability_status="Available", expiry_time=expire_time),
            Organ(organ_id=3, donor_id=3, organ_type="Lungs", availability_status="Available", expiry_time=expire_time),
            Organ(organ_id=4, donor_id=4, organ_type="Liver", availability_status="Available", expiry_time=expire_time),
            Organ(organ_id=5, donor_id=5, organ_type="Kidney", availability_status="Available", expiry_time=expire_time)
        ]
        session.add_all(organs_data)
        session.commit()

        # 6. Insert Recipients
        recipients_data = [
            Recipient(recipient_id=1, name="Isaac Clarke", age=39, blood_group="O+", required_organ="Kidney", urgency_level=8, emergency_flag=True, hospital_id=1),
            Recipient(recipient_id=2, name="Gordon Freeman", age=40, blood_group="A-", required_organ="Heart", urgency_level=10, emergency_flag=True, hospital_id=2),
            Recipient(recipient_id=3, name="Lara Croft", age=31, blood_group="B+", required_organ="Lungs", urgency_level=5, emergency_flag=False, hospital_id=1),
            Recipient(recipient_id=4, name="Nathan Drake", age=38, blood_group="AB+", required_organ="Liver", urgency_level=7, emergency_flag=False, hospital_id=2),
            Recipient(recipient_id=5, name="Arthur Morgan", age=36, blood_group="A+", required_organ="Kidney", urgency_level=9, emergency_flag=True, hospital_id=1),
            Recipient(recipient_id=6, name="Commander Shepard", age=33, blood_group="O-", required_organ="Kidney", urgency_level=10, emergency_flag=True, hospital_id=2)
        ]
        session.add_all(recipients_data)
        session.commit()

        print("MySQL Database successfully seeded with medical data.")
        session.close()

    except Exception as e:
        print(f"Failed to seed data: {e}")

if __name__ == "__main__":
    seed_data()
