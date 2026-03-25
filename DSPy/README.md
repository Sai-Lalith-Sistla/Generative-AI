# 🧠 DSPy

A comprehensive journey through **DSPy** - Microsoft's framework for programming LLM pipelines with signatures, modules, and built-in optimizers.

---

> 💡 DSPy replaces fragile prompt engineering with programmatic, modular abstractions that automatically compile and optimize for your specific task.

---

## 📚 Contents

### 0 Intro
DSPy fundamentals including signatures, modules, and building custom agents.

**What you'll learn:**
- DSPy Signatures - Define input/output contracts for LLM calls
- DSPy Modules - `Predict`, `ChainOfThought`, `React`
- Custom Agents - Build interactive agents with sub-modules
- Adapters & Persistence - Format prompts, save/load programs

### 1 Debugging with MLflow
Debug complex DSPy programs using MLflow tracing for full interpretability.

**What you'll learn:**
- MLflow Tracing - Record inputs/outputs of intermediate functions
- React Agents - Build agents with reasoning + tool calling
- Airline Customer Service Demo - Book/monitor flights with DSPy
- Hierarchical Tracing - Inspect module hierarchy, prompts, and LM responses

---

## 🔑 Core Concepts

| Concept | Description |
|---------|-------------|
| **Signature** | Input/output contract for LM interactions |
| **Module** | Building block that utilizes signatures (e.g., `dspy.Predict`, `dspy.React`) |
| **Adapter** | Formats prompts and parses LM responses |
| **Tracing** | Records execution flow for debugging and interpretability |

---

## 🚀 Quick Start

```python
import dspy

class Sentiment(dspy.Signature):
    """Classify sentiment of text."""
    text = dspy.InputField(desc="user review")
    sentiment = dspy.OutputField(desc="rating 0-10", ge=0, le=10)

llm = dspy.LM("openai/gpt-4o-mini")
dspy.configure(lm=llm)

cot = dspy.ChainOfThought(Sentiment)
result = cot(text="Great product!")
print(result.sentiment)
```
