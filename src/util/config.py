import os
import dotenv


class Config:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///default.db")
