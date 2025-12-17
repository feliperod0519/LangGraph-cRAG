from dotenv import load_dotenv
import os
from graph.graph import app

from graph.state import GraphState

if __name__=='__main__':
    print("Hello cRAG")
    print(app.invoke(input={"question":"what is agent memory?"})) # type: ignore