import mysql.connector
from mysql.connector import Error


def test_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root1234'
        )

        # FIXED: typo 'is_connected'
        if connection.is_connected():
            db_info = connection.get_server_info()
            # FIXED: added 'f' before the string
            print(f"Connection to the database is successful {db_info}")

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
    finally:
        if connection and connection.is_connected():
            connection.close()
            # FIXED: removed the colon at the end
            print("MySQL connection is closed")


if __name__ == "__main__":
    test_connection()
