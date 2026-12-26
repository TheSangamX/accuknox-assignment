# Assignment 2

## Q1. Self rating

| Topic | Rating | Proof |
|---|---|---|
| LLM | B | I built [neo-rag](https://github.com/TheSangamX/neo-rag), a chatbot that answers from documents and shows its sources. I took AI help while building it. |
| Deep Learning | C | I know the basic idea. I have not made a project in TensorFlow or PyTorch yet. |
| AI | B | I can pick an approach for a problem, but I still need help when I build it. |
| ML | B | I built [credit_risk_predictor](https://github.com/TheSangamX/credit_risk_predictor). It predicts the chance that a person will not repay a loan. |

## Q2. LLM chatbot architecture

I will use my own project, neo-rag, as the example. It answers questions about an insurance company, and it only knows what is in 85 public documents.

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

`ingest.py` has to run once before any of this. It makes embeddings of the 85 documents and saves them in Chroma.

### Components

1. The user types a question on the website.
2. FastAPI gets the question and rejects it if it is too short or too long.
3. Gemini turns the question into an embedding, which is a list of numbers. Texts with a similar meaning get similar numbers.
4. Chroma compares those numbers with the saved ones and returns the 8 closest documents.
5. The prompt puts the documents and the question together. It tells the LLM to answer only from the documents and to give a source for each fact.
6. The LLM (gpt-oss-120b on Groq) writes the answer.
7. My code reads numbers like [1] in the answer, so the user sees only the sources that were used.

### What it has and what is missing

Every answer comes from the documents and shows its sources. I also have a script that tests the search. For 35 out of 35 questions, it found at least one correct document. That script checks only the search, so I still have no test for the final answer.

Login, a rate limit and memory of earlier questions are also missing. The website UI was made with AI.

### Security

A question must be 2 to 500 characters long. There is a small gap here: if someone sends two spaces, the check passes, because my code removes the spaces after the check.

The documents are all public, so there is nothing private to leak today. If I add private documents, I have to check the user's permission before the search runs.

When something fails, the user sees a simple message and the real error stays in the server log.

The weakest part is the API. With no rate limit, one person can use up my whole Groq limit. CORS also allows every website by default, and CORS is not a login anyway.

### What I would add next

Login and a rate limit first, because right now anyone can call the API as many times as they want. After that I would add memory for follow-up questions. Memory needs login, otherwise one user could see another user's chat.

## Q3. Vector database

### What it is

A normal search looks for the same words. A vector database looks for a similar meaning. It saves text as numbers called embeddings, and two texts with a similar meaning have numbers that are close to each other.

### Problem

Suppose a customer of a digital bank writes, "My money is stuck." The help page for this is called "Failed UPI transaction and refund time". The two share no words, so a keyword search can miss the page. A vector search can still find it because the meaning is close.

### Who can see what

| Data | Who can see it |
|---|---|
| How to open a savings account | Everyone |
| Branch timings and holiday list | Everyone |
| Staff guide for finding fraud | Staff only |
| Internal rules for loan approval | Staff only |
| Aadhaar and PAN numbers | Never added to search |
| Account balance | Never added to search |

Customers should still see their own balance after login, but that has to come from the main banking system.

### My choice: Chroma

I have already used Chroma in neo-rag, and it is easy to run on one machine. I am assuming about 500 help documents, which is small enough for it.

I would make two collections, one public and one for staff. After login, the server checks the user's role and decides which collection to search.

The risk is that my own code does this check. If I make a mistake there, a customer could see staff documents, so I would write a test for it.

I also looked at three other options. FAISS is only a search library, so I would have to build more things myself. Pinecone is a paid cloud service, and the bank's documents would go to another company. pgvector is my second choice. If the bank already uses PostgreSQL I would pick it over Chroma, because the database itself can control who sees which row.