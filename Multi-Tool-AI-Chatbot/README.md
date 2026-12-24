# Multi-Tool AI Chatbot

A collection of AI agent and RAG experiments using Python, LangChain, LangGraph, Groq, OpenAI, LangSmith, MongoDB, Arxiv, Wikipedia and Tavily.

## Notebooks

- chatbot.ipynb — chatbot, retrieval-augmented generation, and evaluation experiments.
- langgraph_multi_tool_chatbot.ipynb — tool-routing workflow with research/search tools.
- mongodb_rag.ipynb — PDF loading, embedding and MongoDB vector-search experiments.

## Local setup

Install dependencies with pip install -r requirements.txt, copy .env.example to .env, and configure your own API keys, MongoDB URI and authorized local PDF path. The notebooks call external APIs and may incur usage charges; review before running. Never commit real API keys, connection strings or document contents. Outputs and hard-coded credentials were removed. No external services were called during preparation; runtime compatibility is untested.
