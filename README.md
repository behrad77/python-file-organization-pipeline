# Python File Organization & Database Integration Pipeline

Automates categorizing, processing, and indexing **400+ files** with metadata tracking, using Python (`os`, `glob`, `shutil`), SQLAlchemy, and MySQL on Linux.

## What it does
- Organizes files into a structured folder layout based on file prefixes/types
- Stores file/user metadata in MySQL through SQLAlchemy ORM models
- Reduces repetitive manual file handling and record keeping

## Tech stack
Python · SQLAlchemy · MySQL · Linux

## Setup
1. Install dependencies: `pip install sqlalchemy pymysql`
2. Set environment variables (never commit real credentials):
   - `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_NAME`
3. Run: `python organize_files.py`

## Notes
Built as part of internal IT automation work. Credentials are read from environment variables; no secrets are stored in this repository.
