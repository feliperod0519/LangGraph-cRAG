from dotenv import load_dotenv
import os

from langchain_classic import hub
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI


load_dotenv()

key = os.environ.get("OPENAI_API_KEY")
llm = ChatOpenAI()
prompt = hub.pull("rlm/rag-prompt")

generation_chain = prompt | llm | StrOutputParser()