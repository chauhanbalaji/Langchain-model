from langchain_huggingface import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-3-small", dimensions=32)

documents = ["Document 1 content", "Document 2 content", "Document 3 content"]

query = "Tell about Virat Kohli"

# Embed the documents and the query
doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

# Calculate cosine similarity
score = cosine_similarity([query_embedding], doc_embeddings)[0]

# Find the document with the highest similarity
index, highest_score = sorted(enumerate(score), key=lambda x: x[1], reverse=True)[0]

print(f"Most similar document index: {index}")
print(f"Cosine similarity score: {highest_score}")
