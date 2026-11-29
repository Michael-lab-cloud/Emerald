
import os
import struct
import pyodbc
from azure.identity import ManagedIdentityCredential

SQL_SERVER = os.getenv(
    "SQL_SERVER",
    "emerald-resume-sql-france26.database.windows.net"
)

SQL_DATABASE = os.getenv(
    "SQL_DATABASE",
    "emerald-resume-db"
)


def get_db_connection():
    credential = ManagedIdentityCredential(
        client_id=os.environ["AZURE_CLIENT_ID"]
    )

    token = credential.get_token(
        "https://database.windows.net/.default"
    ).token

    token_bytes = token.encode("utf-16-le")
    token_struct = struct.pack(
        "<I", len(token_bytes)
    ) + token_bytes

    drivers = pyodbc.drivers()

    if "ODBC Driver 18 for SQL Server" in drivers:
        driver = "ODBC Driver 18 for SQL Server"
    elif "ODBC Driver 17 for SQL Server" in drivers:
        driver = "ODBC Driver 17 for SQL Server"
    else:
        raise RuntimeError("SQL Server ODBC driver not found")

    connection_string = (
        f"Driver={{{driver}}};"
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
