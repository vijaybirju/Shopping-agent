import base64
import json
import os
import sqlite3
from typing import Optional


from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI  

from reviews_api import get_product_ratings

load_dotenv()

DB_PATH = os.path.join(os.path.dirname(__file__),  "store.db")


llm = ChatGoogleGenerativeAI("gemini-2.0-flash-lite")



@tool
def search_products(query:str, max_price: Optional[float] = None,  is_organic: Optional[bool]=None) -> str:


    return 1
