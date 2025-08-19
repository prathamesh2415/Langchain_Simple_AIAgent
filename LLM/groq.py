from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()


def get_llm():
    llm = ChatGroq(   # or groq/llama3-70b-4096
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model=os.getenv("MODEL_NAME"),verify_ssl=False

                   )
    result = llm.invoke("Hello")
    print(result.content)
    return llm