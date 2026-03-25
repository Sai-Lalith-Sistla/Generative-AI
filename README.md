# 🚀 Zero to Gen AI

A curated journey from foundational GenAI concepts to hands-on implementation of advanced agentic design patterns.

This repository is a personal learning archive and a practical resource for understanding and experimenting with **Generative AI** concepts, including **semantic search**, **transformers**, and **agentic workflows** using tools like BERT, GPT-2, and AutoGen.

---

> 💡 Each notebook is self-contained and annotated for easy understanding. Ideal for experimentation, learning, or extending into production-grade LLM apps.

---


## 📚 Contents

### 🧠 Gen AI Basics

Explore how core GenAI components work behind the scenes.

- ✍️ **NLP Basics**
  Case folding, Special character removal, Contractions, Tokenization, Stop Word Removal, N-grams, Vectorization, Word Embeddings, Bag of Words, TF-IDF, word2vec, NER

- 🔍 **Chunking, Embeddings & Semantic Search on Wikipedia Pages**  
  Learn how to chunk large text, generate embeddings, and run semantic search using vector databases.

- 💼 **Semantic Search with Job Postings**  
  A hands-on use case of semantic retrieval applied to job descriptions and resume relevance.

- 🧾 **Vector Store Notes**  
  Notes and implementation insights on storing and retrieving text embeddings efficiently.

- 📊 **PPL Metric in LLM Evaluation**  
  Understand Perplexity (PPL) as an intrinsic metric for evaluating language models.  
  A lower PPL indicates better fluency and confidence in token prediction.  

---

### 🤖 Transformer Models  
Deep dive into modern NLP using fine-tuned and pre-trained transformer models for various downstream tasks.



####  📊 Sentiment Analysis  
- **Fine-Tune BERT for Sentiment Analysis**  
  Fine-tuning BERT on IMDb movie reviews for binary sentiment classification.

- **Sentiment Analysis with RoBERTa**  
  Leverage a pre-trained RoBERTa model to classify text sentiment with improved contextual understanding.

- **Sentiment Analysis with Zero-Shot Classification**  
  Classify sentiments without task-specific training using zero-shot text classification with models like `facebook/bart-large-mnli`.



####  📚 Natural Language Inference (NLI)  
- **Zero-Shot Text Inference**  
  Perform zero-shot inference to determine textual entailment across multiple labels using `facebook/bart-large-mnli`.



####  🧠 Semantic Understanding  
- **Semantic Search with Sentence Transformers**  
  Build a semantic search system using Sentence-BERT (SBERT) by encoding text into dense embeddings and retrieving results with cosine similarity.

- **Text Clustering using Sentence Embeddings**  
  Cluster semantically similar texts using SBERT embeddings and unsupervised clustering algorithms like KMeans or HDBSCAN.



####  ❓ Question Answering  
- **Question Answering with BERT**  
  Extract precise answers from context passages using a fine-tuned BERT model for extractive QA tasks.



####  ✍️ Text Generation  
- **Text Generation with GPT-2**  
  Generate human-like text using GPT-2 and decoding strategies like greedy search, beam search, and top-k/top-p sampling.

---

### 🧪 LangChain Experiments  
Explore the power of **LangChain** through hands-on demonstrations covering conversational agents, image generation, memory, and retrieval-augmented generation (RAG).


#### 📘 Foundations  
- **OpenAI Chat with LangChain**  
  Create a basic chatbot interface using LangChain and OpenAI models.

- **Google Search Integration**  
  Use LangChain to incorporate Google search for real-time query responses.

- **Image Generation with DALL·E**  
  Generate images from prompts using DALL·E via LangChain integration.


#### 🧠 LLM & Memory  
- **01 – OpenAI Chat vs Generic LLMs**  
  Compare OpenAI models with other LLMs under the LangChain framework.

- **07 – LangChain Memory**  
  Demonstrate conversation continuity using different memory modules (e.g., `ConversationBufferMemory`, `ConversationSummaryMemory`).


#### 📚 RAG Workflow  
- **09 – Retrieval-Augmented Generation (RAG)**  
  End-to-end pipeline demonstrating:
  1. Document loading  
  2. Embedding generation  
  3. Vector storage using FAISS  
  4. Semantic retrieval and answer generation  

  > This notebook showcases how LangChain enables intelligent document-based Q&A using your own data.


---

### 🧩 AI Agentic Design Patterns (AutoGen)

Experimenting with multi-agent LLM-based workflows using **Microsoft AutoGen**.

- 🧑‍🤝‍🧑 **Multi-Agent Collaboration**  
  Build coordinated LLM agents that communicate and divide tasks effectively.

- 🔁 **Reflection**  
  Implement self-evaluation and iterative improvement in agent output.

- 🧰 **Tool Use**  
  Extend agent capabilities using external tools and APIs.

- 💻 **Code Generation**  
  AutoGen agents that can generate, critique, and refine code snippets in a feedback loop.

---

### 🧠 DSPy  
Program LLM pipelines with signatures, modules, and optimizers using **Microsoft DSPy**.

#### 📘 Fundamentals  
- **0 – DSPy Signatures**  
  Define input/output contracts for LM calls using class-based or string-based signatures.

- **0 – DSPy Modules**  
  Build LLM interfaces using `dspy.Predict`, `dspy.ChainOfThought`, and custom modules.

- **0 – Custom Agents**  
  Build interactive agents with sub-modules (e.g., Name the Celebrity game).

#### 🐛 Debugging  
- **1 – MLflow Tracing**  
  Debug complex DSPy programs using MLflow tracing for full interpretability.

- **1 – React Agents**  
  Build agents with reasoning + tool calling (e.g., Airline Customer Service agent).

---