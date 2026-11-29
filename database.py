
import os
import struct
import pyodbc
from azure.identity import DefaultAzureCredential

SQL_SERVER = os.getenv(
    "SQL_SERVER",
    "emerald-resume-sql-france26.database.windows.net"
)
SQL_DATABASE = os.getenv("SQL_DATABASE", "emerald-resume-db")

def get_db_connection():
    credential = DefaultAzureCredential()
    token = credential.get_token(
        "https://database.windows.net/.default"
    ).token

    token_bytes = token.encode("utf-16-le")
    token_struct = struct.pack("<I", len(token_bytes)) + token_bytes

    connection_string = (
        "Driver={ODBC Driver 17 for SQL Server};"
        f"Server=tcp:{SQL_SERVER},1433;"
        f"Database={SQL_DATABASE};"
        "Encrypt=yes;"
        "TrustServerCertificate=no;"
        "Connection Timeout=30;"
    )

    return pyodbc.connect(
        connection_string,
        attrs_before={1256: token_struct}
    )
