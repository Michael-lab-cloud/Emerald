
from database import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

cursor.execute("""
IF OBJECT_ID('dbo.ResumeAnalysis', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.ResumeAnalysis (
        id INT IDENTITY(1,1) PRIMARY KEY,
        blob_name NVARCHAR(500) NOT NULL,
        skills NVARCHAR(MAX),
        matched_jobs NVARCHAR(MAX),
        created_at DATETIME2 DEFAULT SYSUTCDATETIME()
    )
END
""")

conn.commit()
conn.close()

print("Emerald ResumeAnalysis table created successfully!")
