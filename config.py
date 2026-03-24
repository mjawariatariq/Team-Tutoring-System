# config.py

from dotenv import load_dotenv
import os

load_dotenv()  # loads variables from .env file

API_KEY = os.getenv('API_KEY')
MODEL_NAME = os.getenv('MODEL_NAME')

GEN_CONFIG = {
    "temperature": 0.5,
}
