CREATE TABLE samples (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sample_name TEXT NOT NULL,
    organism TEXT NOT NULL,
    sequencing_platform TEXT NOT NULL,
    collection_date TEXT NOT NULL,
    country TEXT NOT NULL
);
