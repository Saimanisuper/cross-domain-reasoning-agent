# Cross-Domain Reasoning Agent (Scripted Engine)

A powerful, multi-agent reasoning system designed to resolve complex tech industry conflicts through structured, expert-led debates. This project abandon AI-model dependencies in favor of a high-quality, curated reasoning engine.

## 🚀 Overview

The **Cross-Domain Reasoning Agent** simulates a high-stakes board meeting where specialized agents (Legal, Ethics, Engineering, and Business) clash over nuanced industry questions. Unlike standard chatbots, this system uses a deterministic **Argument Graph Engine** to track claims, evidence, and conflicts, ensuring every decision has a clear, logical lineage.

## 🧠 Core Features

- **10 Nuanced Industry Scenarios**: Pre-scripted expert debates on topics ranging from proprietary LLMs to Brain-Computer Interface standards.
- **Multi-Agent Conflict Resolution**: Agents don't just state opinions; they specifically challenge each other's claims based on their domain expertise.
- **Persistent Cognitive Memory**: Uses an **MCP (Model Context Protocol) Server** to store every argument, conflict, and final decision in structured JSON format.
- **Decision Synthesis**: Consolidates messy debates into a clean outcome (Approve/Reject/Conditional) with clear rationale and conditions.

## 🛠️ Project Structure

```text
mcp/
├── main.py              # Entry point (Interactive UI)
├── QUESTIONS.md         # Reference list of supported questions
├── src/
│   ├── agents/
│   │   ├── domain_agents.py   # Expert agent definitions
│   │   └── moderator.py       # Debate orchestration logic
│   ├── mcp_server.py          # Persistent memory layer
│   └── graph_engine.py        # Argument relationship tracking
├── data/                # Persistent JSON session records
└── WALKTHROUGH.md       # Technical guide for developers
```

## 📖 How to Use

1. **Start the Engine**:
   ```bash
   python main.py
   ```
2. **Select a Question**: Choose from the 10 industry-relevant questions displayed on the screen.
3. **Watch the Debate**: Observe agents presenting claims, evidence, and rebuttals.
4. **Review Results**: Examine the final synthesis and check the `data/` folder for the full reasoning trace.

## ⚠️ Limitations

As a scripted reasoning engine, the system has the following limitations:

1. **Closed Knowledge Base**: The system can only analyze the 10 pre-defined questions. It cannot generate reasoning for new, arbitrary questions.
2. **Deterministic Flow**: While the reasoning is deep and nuanced, the debates follow a fixed expert path to ensure industry relevance and safety.
3. **Static Evidence**: The evidence cited by agents reflects curated industry knowledge but does not update automatically with real-time news or events.
4. **No Real-Time Learning**: Successive runs of the same question will yield the same result unless the `knowledge_base.py` is manually updated.

## ⚖️ License
This project is designed for educational and strategic simulation purposes.
