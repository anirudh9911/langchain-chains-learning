# LangChain Chains

A hands-on learning project exploring LangChain's LCEL (LangChain Expression Language) chain patterns using OpenAI and Anthropic models.

## Chains Covered

### 1. Simple Chain — `simple_chain.py`
A basic prompt → model → parser pipeline. Generates 5 facts about a given topic and prints the chain's ASCII graph.

**Flow:** `PromptTemplate | ChatOpenAI | StrOutputParser`

---

### 2. Sequential Chain — `sequential_chain.py`
Chains two prompts in sequence — the output of the first becomes the input of the second. Generates a detailed report on a topic, then summarizes it into 5 bullet points.

**Flow:** `Prompt1 | Model | Parser | Prompt2 | Model | Parser`

---

### 3. Parallel Chain — `parallel_chain.py`
Runs two chains simultaneously using `RunnableParallel`, then merges the results. Given a text passage, it generates notes (OpenAI) and a quiz (Anthropic Claude) in parallel, then merges them into a single document.

**Flow:**
```
                ┌── Prompt1 | OpenAI  | Parser → notes ──┐
Input text ─────┤                                         ├── Prompt3 | OpenAI | Parser → merged output
                └── Prompt2 | Claude  | Parser → quiz  ──┘
```

---

### 4. Conditional Chain — `conditional_chain.py`
Routes input through different chains based on a condition using `RunnableBranch`. Classifies customer feedback sentiment with a Pydantic parser, then routes to a positive or negative response chain accordingly.

**Flow:** `ClassifierChain | RunnableBranch → (positive handler | negative handler)`

---

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/anirudh9911/langchain-chains.git
cd langchain-chains
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables**

Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
```

**5. Run any script**
```bash
python simple_chain.py
python sequential_chain.py
python parallel_chain.py
python conditional_chain.py
```

## Tech Stack

- [LangChain](https://python.langchain.com/) — chain orchestration (LCEL)
- [OpenAI GPT](https://platform.openai.com/) — primary LLM
- [Anthropic Claude](https://www.anthropic.com/) — used in parallel chain
- [Pydantic](https://docs.pydantic.dev/) — structured output parsing
- [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variable management
