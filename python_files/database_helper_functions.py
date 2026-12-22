import pyodbc
import pandas as pd
import logging
from typing import Any

logger = logging.getLogger(__name__)


def database_conn_string(
    database_name: str,
    database_server: str
) -> str:
    """
    Build a SQL Server connection string.

    Args:
        database_name: SQL Server database name.
        database_server: SQL Server instance name.

    Returns:
        SQL Server ODBC connection string.

    Raises:
        ValueError: If input parameters are invalid.
        RuntimeError: If no suitable SQL Server driver exists.
    """

    # Validate inputs
    if not database_name or not database_name.strip():
        raise ValueError("Database name is required")

    if not database_server or not database_server.strip():
        raise ValueError("Database server is required")

    # Find installed SQL Server ODBC drivers
    available_drivers = pyodbc.drivers()
    drivers = [d for d in available_drivers if "SQL Server" in d or "ODBC Driver" in d]
    drivers.sort(reverse=True)
    

    if drivers is None:
        raise RuntimeError(
            "No supported SQL Server ODBC driver found. "
            "Please install ODBC Driver 17 or 18."
        )
    
    driver = drivers[0]

    # Build connection string
    conn_str = (
        f"DRIVER={{{driver}}};"
        f"SERVER={database_server.strip()};"
        f"DATABASE={database_name.strip()};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    return conn_str


def execute_sql(
    database_name: str,
    database_server: str,
    sql_script: str
) -> list[dict[str, Any]]:
    """
    Execute a SQL Server query and return records.

    Args:
        database_name: SQL Server database name.
        database_server: SQL Server instance name.
        sql_script: SQL query to execute.

    Returns:
        List of dictionaries containing query results.

    Raises:
        ValueError: If input parameters are invalid.
        pyodbc.Error: If SQL execution fails.
    """

    if not sql_script or not sql_script.strip():
        raise ValueError("SQL script cannot be empty")

    conn = None

    try:

        # Build connection string
        conn_str = database_conn_string(
            database_name,
            database_server
        )

        # Establish connection
        conn = pyodbc.connect(conn_str)

        cursor = conn.cursor()

        # Execute SQL
        cursor.execute(sql_script)

        # Fetch results when available
        if cursor.description:

            columns = [
                column[0]
                for column in cursor.description
            ]

            records = [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        else:
            records = []

        logger.info("SQL script executed successfully")

        return records

    except pyodbc.Error:

        logger.exception("SQL execution failed")
        raise

    finally:

        if conn:
            conn.close()



def execute_non_query(
    database_name: str,
    database_server: str,
    sql_script: str,
    params: tuple | list = ()
) -> int:

    conn_str = database_conn_string(database_name, database_server)

    with pyodbc.connect(conn_str) as conn:
        cursor = conn.cursor()

        try:
            cursor.execute(sql_script, params)
            row_count = cursor.rowcount
            conn.commit()
            return row_count

        except Exception:
            conn.rollback()
            raise

        finally:
            cursor.close()