from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gtp-4")

result = model.invoke("what is a capital of iindia ?")

print(result);

