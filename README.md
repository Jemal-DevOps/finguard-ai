# ️ FinGuard AI: Financial Threat Detection

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests: Passing](https://img.shields.io/badge/tests-9%2F9%20passing-brightgreen.svg)](https://github.com/Jemal-DevOps/finguard-ai)

**Protecting Ethiopia's Digital Financial Infrastructure through AI.**

## 📖 About
FinGuard AI is an advanced Natural Language Processing (NLP) tool designed to monitor digital communications for financial crimes. Built for the INSA Summer Camp 2026 Hackathon, it specifically targets two critical issues in Ethiopia's digital transformation:
1. **Mobile Money Fraud:** Protecting unbanked and newly banked citizens from Telebirr/CBE scams.
2. **Black Market Forex:** Flagging illicit parallel market currency solicitations on platforms like Telegram.

## 🏗️ Architecture & Design
This project is built using a **Senior-Level Modular Architecture** with strict Separation of Concerns:
- **`src/ai/`**: Handles model loading, caching, and zero-shot classification inference.
- **`src/ui/`**: Manages the Streamlit frontend, components, and styling.
- **`src/utils/`**: Contains logging, input validation, and helper utilities.
- **`tests/`**: Comprehensive `pytest` suite ensuring 100% reliability of core logic.

## 🛠️ Tech Stack
- **Frontend:** Streamlit (Python)
- **AI/ML:** Hugging Face Transformers (`facebook/bart-large-mnli` for Zero-Shot Classification)
- **Backend:** Python 3.10+, PyTorch
- **Testing:** Pytest
- **Packaging:** `pyproject.toml` (PEP 621 compliant)

##  Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Jemal-DevOps/finguard-ai.git
cd finguard-ai