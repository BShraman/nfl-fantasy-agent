import os
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

class Config:
    DATA_FILE = os.getenv("data_file", "data/players.csv")

    if os.getenv("MODEL_TYPE") == "ollama":
        llm = ChatOllama(model=os.getenv("OLLAMA_MODEL"), 
                         base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
                         )
    elif os.getenv("MODEL_TYPE") == "openai":
        llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL"),
                        api_key=os.getenv("OPENAI_API_KEY", ""),
                        temperature=0)
    else:
        print("model not supported")

    SALARY_CAP:int = os.getenv("SALARY_CAP", 50000)
    REQUIRED_POSITIONS= os.getenv("REQUIRED_POSITIONS")

config = Config()