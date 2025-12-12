from langchian_openai import EmbeddingOpenAI
from dotenv import load_dotenv

load_dotenv()

model = EmbeddingOpenAI(model="text-embedding-3-small", dimensions=32)

model_response = model.embed_documents("delhi is the capital of india")

print(model_response)

 

# we can do in documents also this embedding and large