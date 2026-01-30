import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

# Configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'port': os.getenv('DB_PORT')
}
DB_NAME = os.getenv('DB_NAME')


def get_connection(use_database=True):
    try:
        if use_database:
            return mysql.connector.connect(**DB_CONFIG, database=DB_NAME)
        else:
            return mysql.connector.connect(**DB_CONFIG)

    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None


def add_task(task_name):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = "INSERT INTO tasks (task_name) VALUES (%s)"
        cursor.execute(query, (task_name,))
        conn.commit()
        conn.close()
        return True
    return False


def remove_task(task_id):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = "DELETE FROM tasks WHERE task_id = %s"
        cursor.execute(query, (task_id,))
        conn.commit()
        conn.close()
        return True
    return False


def list_tasks():
    conn = get_connection()
    tasks = []
    if conn:
        cursor = conn.cursor()
        query = "SELECT * FROM tasks"
        cursor.execute(query)
        tasks = cursor.fetchall()
        conn.close()
        return tasks
    return False


def mark_task_completed(task_id):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = "UPDATE tasks SET task_status = 'Completed' WHERE task_id = %s"
        cursor.execute(query, (task_id,))
        conn.commit()
        conn.close()
        return True
    return False


def mark_task_ongoing(task_id):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        query = "UPDATE tasks SET task_status = 'Ongoing' WHERE task_id = %s"
        cursor.execute(query, (task_id,))
        conn.commit()
        conn.close()
        return True
    return False
