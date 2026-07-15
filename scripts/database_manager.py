import sqlite3
import json

DATABASE = "database/ena.db"
JSON_FILE = "data/sample_metadata.json"


def connect():
    return sqlite3.connect(DATABASE)


def create_connection():
    return connect()


def insert_sample():

    with open(JSON_FILE) as f:
        sample = json.load(f)

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO samples
        (sample_name,
         organism,
         sequencing_platform,
         collection_date,
         country)

        VALUES (?, ?, ?, ?, ?)
    """,
    (
        sample["sample_name"],
        sample["organism"],
        sample["sequencing_platform"],
        sample["collection_date"],
        sample["country"]
    ))

    conn.commit()
    conn.close()

    print("Sample inserted successfully.")


def show_samples():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM samples")

    rows = cursor.fetchall()

    print("\nENA Sample Database")
    print("------------------------------")

    for row in rows:
        print(row)

    conn.close()


def main():

    insert_sample()

    show_samples()


if __name__ == "__main__":
    main()
