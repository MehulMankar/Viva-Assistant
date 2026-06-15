#PDF reader

from pypdf import PdfReader

reader = PdfReader("data/Ann Notes.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text

print(text[:1000])

#Divides Pdf into chunks

chunks = []

for i in range(0, len(text), 500):
    chunks.append(text[i:i+500])

print("Number of chunks:", len(chunks))

print("\nFirst Chunk:\n")
print(chunks[0])

#Embedding

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

print("Embedding shape:", embeddings.shape)
print(embeddings.shape)

#Makes pdf searchable

import faiss

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("Indexed chunks:", index.ntotal)




def get_answer(question):



    query_embedding = model.encode([question])

    distances, indices = index.search(
        query_embedding,
        3
    )

    print("Top matching chunks:\n")

    context = ""

    for i in indices[0]:
        context += chunks[i]
        context += "\n\n"

    prompt = f"""
    Answer using only the context below.

    Context:
    {context}

    Question:
    {question}
    """

    from dotenv import load_dotenv
    from google import genai
    import os

    load_dotenv()

    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    print(response.text)

    return response.text