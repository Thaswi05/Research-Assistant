from groq import Groq

# 🔑 PUT YOUR REAL GROQ API KEY HERE
client = Groq(api_key="gsk_s9KXI0RWVm7rO5Ba3WGdyb3FYpg6MMiRdZejvblpGJlZJ62hs")


# ---------- RETRIEVE DOCS ----------
def retrieve_docs(chunks, query):
    results = []
    query_words = query.lower().split()

    for doc in chunks:
        text = doc.page_content.lower()
        score = sum(1 for word in query_words if word in text)

        if score > 0:
            results.append((score, doc))

    results = sorted(results, key=lambda x: x[0], reverse=True)

    return [doc for _, doc in results[:3]]


# ---------- GENERATE ANSWER ----------
def generate_answer(docs, query):
    if not docs:
        return "No relevant information found."

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
Answer the question based on the context below.

Context:
{context}

Question:
{query}

Answer clearly:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # ✅ WORKING MODEL
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# ---------- SUMMARY ----------
def summarize_docs(docs):
    context = "\n".join([doc.page_content for doc in docs[:5]])

    prompt = f"""
Summarize this research paper in simple points:

{context}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # ✅ WORKING MODEL
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content