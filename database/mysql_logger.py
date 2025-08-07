# MySQL Logger setup

# database/mysql_logger.py
import mysql.connector
from datetime import datetime

# Replace with your actual MySQL credentials
MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "yourpassword",
    "database": "secureauthx_logs"
}

def log_event(user_identifier: str, action: str, details: str = ""):
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS user_logs (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_identifier VARCHAR(255),
        action VARCHAR(100),
        details TEXT,
        timestamp DATETIME
    )
    """
    cursor.execute(create_table_query)

    insert_query = """
    INSERT INTO user_logs (user_identifier, action, details, timestamp)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(insert_query, (user_identifier, action, details, datetime.now()))
    conn.commit()
    cursor.close()
    conn.close()
