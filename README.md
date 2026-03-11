# 🧪 LLM Service Virtualization

> **Mock any LLM non-deterministic response with deterministic, reproducible outputs. Supports Pydantic structured responses.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/thescalableguy/llm-service-virtualization/pulls)

---

## 🚀 What Is This?

**LLM Service Virtualization** is a lightweight Python tool that lets you **mock LLM API calls** during development and testing. Instead of calling real LLM providers (OpenAI, Anthropic, etc.) and getting unpredictable, non-deterministic responses, this tool intercepts those calls and returns pre-defined, consistent outputs — including full support for **Pydantic-typed structured responses**.

Think of it as [WireMock](https://wiremock.org/) or [VCR.py](https://vcrpy.readthedocs.io/) — but purpose-built for LLMs.

---

## 🎯 Why Use This?

| Problem | Solution |
|---|---|
| LLM responses are non-deterministic | Returns consistent, pre-defined mock responses |
| Running tests hits real APIs (slow & costly) | Intercepts calls locally with zero latency |
| Pydantic models break with unexpected LLM output | Mock responses conform to your exact schema |
| CI/CD pipelines shouldn't depend on external APIs | Fully offline test execution |

---

## ✨ Features

- **🔁 Deterministic Responses** — Define exactly what your LLM should return, every time.
- **📐 Pydantic Support** — Mock structured responses that validate against your Pydantic models.
- **⚡ Fast & Offline** — No network calls, no API keys needed during testing.
- **🧩 Plug-and-Play** — Minimal setup; drop into existing LLM-integrated codebases.
- **🧪 Test-Friendly** — Designed from the ground up for unit and integration testing.

---

## 📁 Project Structure

```
llm-service-virtualization/
├── app/                    # Core virtualization logic
│   ├── ...                 # Mock interceptors, response builders
├── tests/                  # Test suite demonstrating usage
│   ├── ...
├── requirements.txt        # Python dependencies
├── run.sh                  # Convenience script to run the service
└── README.md
```

---

## ⚙️ Installation

### Prerequisites

- Python 3.10+
- pip

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/thescalableguy/llm-service-virtualization.git
cd llm-service-virtualization

# 2. Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Quick Start

### Running the Service

```bash
bash run.sh
```

Or manually:

```bash
python -m app
```
---

# 🔧 Configuration

You can configure mock behavior via environment variables or a config file:

| Variable | Default | Description |
|---|---|---|
| `LLM_MOCK_STRICT` | `false` | If `true`, raises an error when no mock matches |
| `LLM_MOCK_FALLBACK` | `""` | Default response when no mock matches |
| `LLM_MOCK_LOG_CALLS` | `false` | Log all intercepted calls for debugging |

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-new-feature`
3. Make your changes and add tests
4. Run the test suite: `pytest tests/`
5. Commit your changes: `git commit -m 'Add some feature'`
6. Push to the branch: `git push origin feature/my-new-feature`
7. Open a Pull Request

---

## 📄 License

This project is open-source. See the repository for license details.

---

## 🙏 Acknowledgements

Built by [@thescalableguy](https://github.com/thescalableguy) to solve the real-world pain of testing LLM-integrated applications reliably and cheaply.

---
