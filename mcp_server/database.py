from types import SimpleNamespace
import os
from dotenv import load_dotenv
load_dotenv()
from RAG.database_connection import create_user_engine

connection=SimpleNamespace(
    username=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    host=os.getenv('DB_HOST'),
    port=os.getenv('DB_PORT'),
    database_name=os.getenv('DB_NAME')
)

engine=create_user_engine(connection)

