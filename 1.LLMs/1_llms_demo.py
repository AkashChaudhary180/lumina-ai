from langchain_openai import OpenAI

from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model="")

result = llm.invoke("What up buddy")

print(result.content)