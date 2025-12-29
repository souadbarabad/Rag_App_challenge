import faiss
import pickle
import os
from sentence_transformers import SentenceTransformer
from huggingface_hub import InferenceClient
from dotenv import load_dotenv




load_dotenv()
print("HF_TOKEN loaded:", bool(os.getenv("HF_TOKEN")))

VECTORSTORE_PATH = "vectorstore"
TOP_K = 3

client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct", 
                         token=os.getenv("HF_TOKEN"))

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index(f"{VECTORSTORE_PATH}/index.faiss")

with open(f"{VECTORSTORE_PATH}/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


def ask_question(question: str):
    try : 

        # Embed question
        question_embedding = model.encode([question])

        # Search
        distances, indices = index.search(question_embedding, TOP_K)

        retrieved_chunks = [chunks[i] for i in indices[0]]

        context = "\n\n".join(retrieved_chunks)

        # Prompt simple (important pour un test)
        messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant. Answer ONLY using the provided context."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{question}"
            }
        ]

        response = client.chat_completion(
            messages=messages, 
            max_tokens=200,
            temperature=0.2)
        
        answer = response.choices[0].message.content

        return {
            "answer": answer.strip(),
            "sources": ["Schatzinsel_E.pdf"]
        }
    
    except Exception as e: 
        print("RAG ERROR:", e)
        raise e

