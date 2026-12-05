# Agentic AI: Build Your First Agentic AI System

## Course Notebooks

### V1 Action Autonomy (Router Agent)
**[action_autonomy.ipynb](action_autonomy.ipynb)** - Chapter 3.

### V2 Planning Autonomy (Planning Agent)
**[planning_autonomy.ipynb](planning_autonomy.ipynb)** - Chapter 4. The notebook marks chapter breaks with 🎬 End of Chapter.

## Running the Notebooks Locally

1. **Create a virtual environment and install dependencies** (Python 3.10+):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Add your OpenAI API key**:
   ```bash
   cp .env.example .env
   # then edit .env and set OPENAI_API_KEY=sk-...
   ```
   `.env` is git-ignored. Never commit it.

3. **Open a notebook** in VS Code or Jupyter (`jupyter lab`) from inside this folder, and select the `.venv` kernel.

4. **Run the first cell**. It finds the project root (the folder containing `data/` and `assets/`), loads `.env`, and defines `DATA_DIR` / `DIAGRAMS_DIR`, which later cells use for every path.

5. **Phoenix tracing** starts locally at http://127.0.0.1:6006 when you reach the Phoenix cell.

## Prerequisites

- **OpenAI API Key**: [Get one here](https://platform.openai.com/api-keys). A full run of both notebooks makes roughly 200 API calls.
- **Python 3.10+** and basic familiarity with Jupyter notebooks

## What You'll Build

### V1: Action Autonomy (Router Agent)
A customer support routing agent that:
- Classifies customer messages into appropriate departments
- Uses systematic evaluation to measure baseline performance
- Applies error analysis to discover improvement opportunities
- Implements targeted improvements and validates results

**Key Concepts:**
- Simple prompt engineering
- Systematic evaluation
- Continuous Calibration (CC): Analyzing failures to discover improvements
- Continuous Deployment (CD): Implementing and validating improvements

### V2: Planning Autonomy (Planning Agent)
A multi-step planning agent that:
- Routes messages using V1's proven routing (builds on V1!)
- Retrieves relevant procedures from a knowledge base using BM25
- Generates detailed, multi-step action plans
- Uses custom metrics to measure and improve retrieval and plan quality

**Key Concepts:**
- RAG (Retrieval Augmented Generation) with BM25
- Custom metrics design from observations
- LLM-as-Judge for plan evaluation
- Incremental building (V2 = V1 + new capabilities)

## Course Structure

The course follows a systematic pattern for both autonomy levels:

1. **Build**: Implement the baseline system
2. **Test**: Run evaluation to establish baseline metrics
3. **Calibrate (CC)**: Observe failures, analyze patterns, design metrics
4. **Deploy (CD)**: Make targeted improvements, re-evaluate, validate gains

This CC/CD pattern works for production systems and teaches you how to systematically improve any agentic AI system.

## Repository Structure

```
├── requirements.txt               # Python dependencies
├── .env.example                   # Copy to .env and add your API key
├── action_autonomy.ipynb          # Chapter 3: V1 Action Autonomy
├── planning_autonomy.ipynb        # Chapter 4: V2 Planning Autonomy
├── data/
│   ├── v1_test_cases.csv          # Test cases for V1 evaluation
│   ├── v2_test_cases.csv          # Test cases for V2 evaluation
│   └── sops/                      # Standard Operating Procedures (V2)
│       ├── sop_001.txt
│       ├── sop_002.txt
│       └── ...
└── assets/
    └── diagrams/                  # Architecture diagrams
        ├── autonomy_ladder.png
        ├── v1_architecture.png
        ├── v2_architecture.png
        └── ...
```

## Troubleshooting

### "ModuleNotFoundError"
- Make sure the notebook kernel is the `.venv` you installed `requirements.txt` into.

### "OPENAI_API_KEY is not set"
- Check that `.env` exists in the project root (not just `.env.example`) and contains `OPENAI_API_KEY=...`.

### "Could not find the project root"
- Open/start Jupyter from inside this folder so the setup cell can locate `data/` and `assets/`.

### Phoenix UI not loading
- It may take 30-60 seconds to start. Make sure port 6006 is free. If it isn't, set `PHOENIX_PORT` before the Phoenix cell.

## Additional Resources

- [Arize Phoenix Documentation](https://docs.arize.com/phoenix)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [BM25 Algorithm Explanation](https://en.wikipedia.org/wiki/Okapi_BM25)

## Instructor

**Aishwarya Naresh Reganti**

[0]: # (Replace these placeholder URLs with actual course URLs)

[lil-course-url]: https://www.linkedin.com/learning/agentic-ai-build-your-first-agentic-ai-system
[lil-thumbnail-url]: https://media.licdn.com/dms/image/v2/D4D0DAQETSarROpRJLw/learning-public-crop_675_1200/B4DZvz7obMIQAY-/0/1769324055075?e=2147483647&v=beta&t=0Ba3fWz4aMqr4b-9nk2om4vpy2aS6a8hBMf3BSKBJzk
