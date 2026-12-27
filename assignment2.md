# Assignment 2

## Q1. Self rating

| Topic | Rating | Proof |
|---|---|---|
| LLM | B | I built [neo-rag](https://github.com/TheSangamX/neo-rag), a chatbot that answers from a set of documents and shows its sources. |
| Deep Learning | C | I know the basic idea, but I have not made a project in TensorFlow or PyTorch yet. |
| AI | B | I can pick an approach for a problem, but I still need help when I build it. |
| ML | B | I built [credit_risk_predictor](https://github.com/TheSangamX/credit_risk_predictor), which predicts the chance that a person will not repay a loan. |

## Q2. LLM chatbot architecture

I am using my own project, neo-rag, as the example. It answers questions about an insurance broker, and all it knows comes from 85 public documents.

### Diagram

```mermaid
flowchart LR
    U[User] --> W[Website]
    W --> A[FastAPI: check input]
    A --> S[Chroma: find 8 closest documents]
    S --> P[Prompt: rules + documents + question]
    P --> L[LLM on Groq]
    L --> C[Match citations with sources]
    C --> W
```

Before any of this works, `ingest.py` has to run once. It makes embeddings of the 85 documents and saves them in Chroma.

### Components

1. The user types a question on the website.
2. FastAPI receives it and rejects it if it is too short or too long.
3. Gemini turns the question into an embedding, which is a list of numbers. Texts with a similar meaning get similar numbers.
4. Chroma compares those numbers with the saved ones and returns the 8 closest documents.
5. The documents and the question go into one prompt. The prompt tells the LLM to answer only from the documents and to give a source for each fact.
6. The LLM (gpt-oss-120b on Groq) writes the answer.
7. My code reads the citation numbers in the answer, like [1], so the user sees only the sources that were used.

### What it has and what is missing

The prompt asks the chatbot to answer only from the provided documents, but it can still sometimes give incorrect answers. I created the evaluation script with the help of AI to test the document retrieval process. It ran 35 questions, and for all 35 the search found at least one correct document. The script does not check the final answer, so I still have no test for that part.

There is also no login, no rate limit, and no memory of earlier questions.

### Security

A document may contain hidden instructions that can trick the chatbot into following them. A prompt alone is not enough, so documents should be treated only as data and collected from trusted sources.

A question must be 2 to 500 characters long. This check has a small gap: if someone sends two spaces, it passes, because my code removes the spaces only after checking the length.

All the documents are public, so there is nothing private to leak today. If I add private documents later, I will have to check the user's permission before the search runs.

When something fails, the user sees a simple message and the real error stays in the server log.

The API is the weakest part. Without a rate limit, one person can use up my whole Groq limit. CORS also allows every website by default, and even a strict CORS setting would not replace a login.

### What I would add next

I would start with login and a rate limit, because right now anyone can call the API as many times as they want. After that I would add memory for follow-up questions. Memory has to come after login, otherwise one user could see another user's chat.

## Q3. Vector database

### What it is

A normal search looks for the same words. A vector database looks for a similar meaning. It saves text as lists of numbers called embeddings, and when two texts mean similar things, their numbers are close to each other.

### Problem

Suppose a customer of a digital bank writes, "My money is stuck." The help page they need is called "Failed UPI transaction and refund time". The two have no words in common, so a keyword search can miss the page. A vector search can still find it because the meaning is close.

### Who can see what

| Data | Who can see it |
|---|---|
| How to open a savings account | Everyone |
| Branch timings and holiday list | Everyone |
| Staff guide for finding fraud | Staff only |
| Internal rules for loan approval | Staff only |
| Aadhaar and PAN numbers | Never added to search |
| Account balance | Never added to search |

Customers should still be able to see their own balance after login, but that has to come from the main banking system.

### My choice: Chroma

I have already used Chroma in neo-rag, and it is easy to run on one machine. I am assuming about 500 help documents, which is small enough for it.

I would make two collections, one public and one for staff. After login, the server checks the user's role and decides which collection to search.

The risk is that this check lives in my own code. If I make a mistake there, a customer could see staff documents, so I would write a test for it.

I also looked at three other options:

- FAISS is only a search library, so I would have to build more things myself.
- Pinecone is a paid cloud service, and the bank's documents would go to another company.
- pgvector is my second choice. If the bank already uses PostgreSQL, I would pick it over Chroma, because the database itself can control who sees which row.