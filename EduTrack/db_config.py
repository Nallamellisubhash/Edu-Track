import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pandu@12345",   # ← Replace with your MySQL password
        database="edutrack"
    )
