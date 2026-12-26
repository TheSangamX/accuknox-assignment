# Assignment 3

Project: [neo-rag](https://github.com/TheSangamX/neo-rag)

1. My chatbot is supposed to write its sources like `[1]`, but sometimes the LLM wrote `【1】` or `【1†source】` instead.
2. My code looked only for `[1]`. The answer still came, but its source was missing from the list below it.
3. I added a rule in the prompt to use normal square brackets. An LLM does not follow the prompt every time, so `rag.py` also changes `【1】` to `[1]` before it reads the sources.