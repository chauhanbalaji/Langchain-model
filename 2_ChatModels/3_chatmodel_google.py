from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv

load_dotenv()


## actually isuuse was on model and i change a model it automatically work
model = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

response = model.invoke("What is the capital of India?")
print(response.content)