import os
from dotenv import load_dotenv
load_dotenv()
databse_url = os.getenv("DATABASE_URL")
if not databse_url:
    print("DATABASE_URL not set")