import os

from dotenv import load_dotenv

from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings
)

load_dotenv()

#note: models/embedding=001 is the only embedding model available at the moment 

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


def generate_embeddings(chunks):
    """
    Generate embeddings for resume chunks.
    """

    embeddings = embedding_model.embed_documents(chunks)

    return embeddings