# Zero to Gen AI

From NLP fundamentals to production-ready agentic pipelines — six progressive, self-contained modules.

## Learning Map

```mermaid
flowchart LR
    classDef trunk  fill:#1e293b,stroke:#334155,color:#f8fafc,font-weight:bold
    classDef m1node fill:#1a7fd4,stroke:#1d4ed8,color:#ffffff,font-weight:bold
    classDef m2node fill:#059669,stroke:#047857,color:#ffffff,font-weight:bold
    classDef m3node fill:#7c3aed,stroke:#6d28d9,color:#ffffff,font-weight:bold
    classDef m4node fill:#d97706,stroke:#b45309,color:#ffffff,font-weight:bold
    classDef m5node fill:#e11d48,stroke:#be123c,color:#ffffff,font-weight:bold
    classDef m6node fill:#0891b2,stroke:#0e7490,color:#ffffff,font-weight:bold
    classDef m7node fill:#0d9488,stroke:#0f766e,color:#ffffff,font-weight:bold

    S([ Start ]):::trunk
    S      ==>|"text fundamentals"|  M1["① Gen AI Basics"]:::m1node
    M1     ==>|"sequence models"|    M2["② NLP"]:::m2node
    M2     ==>|"attention"|          M3["③ Transformer Models"]:::m3node
    M3     ==>|"LLM pipelines"|      M4["④ LangChain"]:::m4node
    M4     ==>|"stateful graphs"|    M7["⑦ LangGraph"]:::m7node
    M7     ==>                       E([ Production Agents ]):::trunk
    M3     -->|"declarative LLMs"|   M5["⑤ DSPy"]:::m5node
    M3     -->|"multi-agent"|        M6["⑥ AutoGen"]:::m6node


```

<br>

---

## 1. Gen AI Basics

Core building blocks: how text becomes vectors, how vectors enable search, how search powers generation.

```mermaid
flowchart LR
    classDef step fill:#dbeafe,stroke:#1a7fd4,color:#1e3a5f

    A["NLP Basics\nBoW · TF-IDF"]:::step
    --> B["word2vec\nNER"]:::step
    --> C["Chunking and\nEmbeddings"]:::step
    --> D["Semantic Search\nJob Postings"]:::step
    --> E["ChromaDB\nVector Store"]:::step
    --> F["RAG Metrics\nPerplexity"]:::step
```

<details>
<summary><b>Notebooks (5)</b></summary>
<br>

- [**NLP Basics**](Gen%20AI%20Basics/00%20a%20NLP%20Basics.ipynb) · [**TF-IDF**](Gen%20AI%20Basics/00%20b%20NLP%20Basics%20TFIDF.ipynb) · [**word2vec**](Gen%20AI%20Basics/00%20b%20NLP%20word2vec.ipynb) · [**NER**](Gen%20AI%20Basics/00%20c%20NLP%20Basics%20NER.ipynb) — Case folding, tokenization, stop words, N-grams, BoW, TF-IDF, word2vec, NER
- [**Chunking, Embeddings and Semantic Search**](Gen%20AI%20Basics/01%20Chunking%20Embeddings%20%26%20Semantic%20Search%20on%20Wikipedia%20Pages.ipynb) — Chunk large text, generate embeddings, run semantic search with a vector DB
- [**Semantic Search with Job Postings**](Gen%20AI%20Basics/02%20Semantic%20Search%20Example%20with%20Job%20postings%20Data.ipynb) — Apply semantic retrieval to job descriptions and resume matching
- [**Vector Store Notes**](Gen%20AI%20Basics/03%20Embeddings%20%26%20Retrieval%20with%20ChromaDB.ipynb) — Storing and retrieving text embeddings with ChromaDB
- [**PPL Metric in LLM Evaluation**](Gen%20AI%20Basics/08%20RAG%20Metrics%20-%20Intrinsic%20Score.ipynb) — Perplexity as an intrinsic metric — lower PPL = better fluency and token confidence

</details>

<br>

---

## 2. NLP

Practical sequence modeling with recurrent architectures.

```mermaid
flowchart LR
    classDef step fill:#d1fae5,stroke:#059669,color:#064e3b

    A["LSTM\nSequential Patterns"]:::step --> B["GRU\nGated Sequences"]:::step
```

<details>
<summary><b>Notebooks (2)</b></summary>
<br>

- [**LSTM**](NLP/NLP_%28LSTM_Practicals%29.ipynb) — Sequential pattern learning
- [**GRU**](NLP/NLP_%28GRU_Practicals%29.ipynb) — Efficient gated sequence modeling

</details>

<br>

---

## 3. Transformer Models

Fine-tuned and pre-trained transformer models across five NLP tasks.

```mermaid
flowchart LR
    classDef step fill:#ede9fe,stroke:#7c3aed,color:#4c1d95

    A["BERT\nFine-tuning"]:::step
    --> B["RoBERTa\nSentiment"]:::step
    --> C["Zero-Shot\nBART-MNLI"]:::step
    --> D["NLI\nEntailment"]:::step
    --> E["SBERT\nSearch"]:::step
    --> F["Text\nClustering"]:::step
    --> G["QA with\nBERT"]:::step
    --> H["GPT-2\nGeneration"]:::step
```

<details>
<summary><b>Notebooks (8)</b></summary>
<br>

**Sentiment Analysis**
- [**Fine-Tune BERT**](Transformer%20models/Fine%20Tuning%20BERT%20for%20Sentiment%20Analysis.ipynb) `BERT` — Supervised fine-tuning on IMDb binary classification
- [**Sentiment with RoBERTa**](Transformer%20models/Sentiment%20Analysis%20with%20RoBERTa.ipynb) `RoBERTa` — Pre-trained contextual classification
- [**Zero-Shot Sentiment**](Transformer%20models/Sentiment%20Analysis%20with%20Zero-shot%20text%20clasification.ipynb) `bart-large-mnli` — No task-specific training required

**Natural Language Inference**
- [**Zero-Shot Text Inference**](Transformer%20models/Zero-Shot%20Text%20inference.ipynb) `bart-large-mnli` — Textual entailment across multiple labels

**Semantic Understanding**
- [**Semantic Search with Sentence Transformers**](Transformer%20models/Semantic%20Search%20with%20Scentence%20Transformers.ipynb) `SBERT` — Dense embeddings + cosine similarity retrieval
- [**Text Clustering**](Transformer%20models/Text%20clustering%20using%20sentence%20Embeddings.ipynb) `SBERT` — KMeans / HDBSCAN on sentence embeddings

**Question Answering**
- [**QA with BERT**](Transformer%20models/Question%20Answering%20with%20BERT.ipynb) `BERT` — Extractive QA from context passages

**Text Generation**
- [**Text Generation with GPT-2**](Transformer%20models/Text%20Generation%20with%20GPT-2.ipynb) `GPT-2` — Greedy, beam search, top-k / top-p sampling

</details>

<br>

---

## 4. LangChain Experiments

Hands-on LangChain: from basic chains to full retrieval-augmented generation pipelines.

```mermaid
flowchart LR
    classDef step fill:#fef3c7,stroke:#d97706,color:#78350f

    A["Basic Chain\nOpenAI Chat"]:::step
    --> B["Integrations\nGoogle · Groq"]:::step
    --> C["Image Gen\nDALL-E"]:::step
    --> D["Chat vs LLM\nComparison"]:::step
    --> E["Memory\nBuffer + Summary"]:::step
    --> F["RAG Pipeline\nFAISS"]:::step
```

<details>
<summary><b>Notebooks (6)</b></summary>
<br>

**Foundations**
- [**OpenAI Chat with LangChain**](Gen%20AI%20Langchain/00%20%20a%20LangChain%20Project%20_%20OpenAI%20_%20chat.ipynb) — Basic chatbot via LangChain + OpenAI
- [**Google Search Integration**](Gen%20AI%20Langchain/00%20%20b%20LangChain%20Project%20_%20Google.ipynb) — Real-time search responses inside a chain
- [**Image Generation with DALL·E**](Gen%20AI%20Langchain/00%20%20d%20LangChain%20Image%20generation%20using%20Dall-E.ipynb) — Prompt-to-image via DALL·E integration

**LLM and Memory**
- [**OpenAI Chat vs Generic LLMs**](Gen%20AI%20Langchain/01%20LangChain%20OpenAI%20Chat%20vs%20LLM.ipynb) — Compare OpenAI and other LLMs under LangChain
- [**LangChain Memory**](Gen%20AI%20Langchain/07%20LangChain%20Memory.ipynb) — `ConversationBufferMemory`, `ConversationSummaryMemory`

**RAG**
- [**Retrieval-Augmented Generation**](Gen%20AI%20Langchain/09%20LangChain%20RAG.ipynb) — Doc loading → embeddings → FAISS → semantic Q&A

</details>

<br>

---

## 5. DSPy

Program LLM pipelines declaratively with signatures, modules, and automatic optimization.
Full notes: [DSPy README](./DSPy/README.md)

```mermaid
flowchart LR
    classDef step  fill:#ffe4e6,stroke:#e11d48,color:#881337
    classDef phase fill:#fecdd3,stroke:#e11d48,color:#4c0519,font-weight:bold

    subgraph P1["Phase 1 · Fundamentals"]
        direction LR
        A["Signatures\nand Modules"]:::step --> B["Predict · CoT\nChainOfThought"]:::step --> C["Custom\nAgents"]:::step
    end
    subgraph P2["Phase 2 · Debugging"]
        direction LR
        D["MLflow\nTracing"]:::step --> E["ReAct\nAgents"]:::step
    end
    subgraph P3["Phase 3 · Optimization"]
        direction LR
        F["Miprov2\nOptimizer"]:::step --> G["Agentic RAG\nColBERT v2"]:::step
    end

    P1 --> P2 --> P3
```

<details>
<summary><b>Notebooks (7)</b></summary>
<br>

**Phase 1 · Fundamentals**
- [**DSPy Signatures**](DSPy/0%20Intro/00%20intro%20to%20DSPy.ipynb) — Input/output contracts for LM calls (class-based and string-based)
- [**DSPy Modules**](DSPy/0%20Intro/00%20intro%20to%20DSPy.ipynb) — `dspy.Predict`, `dspy.ChainOfThought`, custom module composition
- [**Custom Agents**](DSPy/0%20Intro/00%20intro%20to%20DSPy.ipynb) — Interactive agents with sub-modules (Name the Celebrity game)

**Phase 2 · Debugging**
- [**MLflow Tracing**](DSPy/1%20Debug%20DSPy%20Agent%20with%20MLFlow%20Tracing/1%20Debug%20with%20MLFlow.ipynb) — Full interpretability of DSPy programs via MLflow
- [**ReAct Agents**](DSPy/1%20Debug%20DSPy%20Agent%20with%20MLFlow%20Tracing/1%20Debug%20with%20MLFlow.ipynb) — Reasoning + tool calling (Airline Customer Service agent)

**Phase 3 · Optimization**
- [**DSPy Optimizer**](DSPy/2%20Optimizing%20Agents%20with%20DSPy%20Optimizer/2%20Optimisation%20with%20DSPy%20Optimizer.ipynb) — Prompt + few-shot improvement with Miprov2
- [**Agentic RAG**](DSPy/2%20Optimizing%20Agents%20with%20DSPy%20Optimizer/2%20Optimisation%20with%20DSPy%20Optimizer.ipynb) — Self-improving RAG with Wikipedia data, ColBERT v2, DSPy React

</details>

<br>

---

## 6. AI Agents — AutoGen

Multi-agent LLM workflows using Microsoft AutoGen.

```mermaid
flowchart LR
    classDef step fill:#cffafe,stroke:#0891b2,color:#164e63

    A["Multi-Agent\nCollaboration"]:::step
    --> B["Reflection\nand Critique"]:::step
    --> C["Tool Use\nAPIs and Chess"]:::step
    --> D["Code Gen\nFinancial Analysis"]:::step
```

<details>
<summary><b>Notebooks (4)</b></summary>
<br>

- [**Multi-Agent Collaboration**](AI%20Agents%20using%20Autogen/AutoGen%20Multi-Agent_Conversation_and_Stand-up_Comedy.ipynb) — Coordinated agents that communicate and divide tasks
- [**Reflection**](AI%20Agents%20using%20Autogen/AutoGen%20Reflection_and_Blogpost_Writing.ipynb) — Self-evaluation and iterative improvement of agent output
- [**Tool Use**](AI%20Agents%20using%20Autogen/AutoGen%20Tool_Use_and_Conversational_Chess.ipynb) — Extending agent capabilities with external tools and APIs
- [**Code Generation**](AI%20Agents%20using%20Autogen/AutoGen%20Coding_and_Financial_Analysis.ipynb) — Agents that generate, critique, and refine code in a feedback loop

</details>

<br>

---

## 7. LangGraph

Build stateful, cyclical LLM workflows as directed graphs — the foundation of production-grade agentic systems.

```mermaid
flowchart LR
    classDef step fill:#ccfbf1,stroke:#0d9488,color:#134e4a

    A["First Graph\nState · Nodes · Edges"]:::step
    --> B["Loops\nConditional Edges"]:::step
    --> C["Tool Calls\nReAct Agent"]:::step
    --> D["Memory\nInMemorySaver"]:::step
    --> E["Human-in-the-Loop\ninterrupt_before"]:::step
    --> F["Multi-Agent\nSupervisor Pattern"]:::step
```

<details>
<summary><b>Notebooks (6)</b></summary>
<br>

- [**01 · Intro — First Graph**](LangGraph/01_intro_first_graph.ipynb) — `StateGraph`, typed state, nodes, edges, `compile()`, `invoke()`, `stream()`
- [**02 · Loops and Conditionals**](LangGraph/02_loops_and_conditionals.ipynb) — `add_conditional_edges`, router functions, cycles, iteration guards
- [**03 · Tool Calls**](LangGraph/03_tool_calls.ipynb) — `@tool`, `llm.bind_tools()`, `ToolNode`, `tools_condition`, ReAct loop
- [**04 · Memory and Persistence**](LangGraph/04_memory_persistence.ipynb) — `InMemorySaver`, `thread_id`, `get_state()`, checkpoint history
- [**05 · Human-in-the-Loop**](LangGraph/05_human_in_the_loop.ipynb) — `interrupt_before`, `update_state()`, pause/resume workflow
- [**06 · Multi-Agent**](LangGraph/06_multi_agent.ipynb) — Supervisor pattern, specialist nodes, LLM-based routing

</details>

**Provider:** Groq free tier (`openai/gpt-oss-20b`) — no credit expiry.  
**Setup:** `pip install -r LangGraph/requirements.txt` · add `GROQ_API_KEY` to `.env` at repo root.
