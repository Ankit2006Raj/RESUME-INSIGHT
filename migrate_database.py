"""
Database Migration Script
Adds Cloudinary-related columns to the Resume table
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import ProgrammingError

# Load environment variables
load_dotenv()

# Get database URL
DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL and DATABASE_URL.startswith('postgres://'):
    DATABASE_URL = DATABASE_URL.replace('postgres://', 'postgresql://', 1)

print(f"Connecting to database...")
engine = create_engine(DATABASE_URL)

# Migration SQL
migrations = [
    """
    ALTER TABLE resume 
    ADD COLUMN IF NOT EXISTS cloudinary_public_id VARCHAR(500);
    """,
    """
    ALTER TABLE resume 
    ADD COLUMN IF NOT EXISTS cloudinary_url VARCHAR(500);
    """,
    """
    ALTER TABLE resume 
    ADD COLUMN IF NOT EXISTS file_size INTEGER;
    """,
    """
    ALTER TABLE resume 
    ADD COLUMN IF NOT EXISTS file_format VARCHAR(10);
    """
]

print("Running migrations...")
with engine.connect() as conn:
    for i, migration in enumerate(migrations, 1):
        try:
            conn.execute(text(migration))
            conn.commit()
            print(f"✓ Migration {i}/{len(migrations)} completed successfully")
        except ProgrammingError as e:
            print(f"⚠ Migration {i}/{len(migrations)} skipped (column may already exist): {e}")
            conn.rollback()
        except Exception as e:
            print(f"✗ Migration {i}/{len(migrations)} failed: {e}")
            conn.rollback()
            raise

print("\n✓ All migrations completed!")
print("You can now restart your Flask application.")
