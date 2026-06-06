from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-MiniLM-L6-v2')

# text = "Delhi is the capital of India"
document = [
    "My name is Akash",
    "I am a good boy",
    "My college is IIIT UNA"

]

vector = embedding.embed_documents(document)

print(str(vector))