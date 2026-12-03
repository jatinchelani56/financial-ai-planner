# Financial AI Planner

An AI-powered personal financial planning application designed to help users understand their finances, manage savings, and plan their financial goals.

This project is being developed step by step, starting with core financial calculations and gradually expanding into an AI-powered planning system.

## Current Features

- Financial profile creation using Pydantic
- Input validation for financial information
- Monthly savings calculation
- Required monthly savings calculation for financial goals
- Basic financial health assessment
- Financial goal feasibility check

## Tech Stack

**Current:**
- Python
- Pydantic
- python-dotenv
- Git and GitHub

**Planned:**
- FastAPI
- SQLAlchemy
- PostgreSQL
- LLM APIs
- Multi-agent architecture
- AWS

## Project Structure

```text
financial-ai-planner/
├── docs/
├── notebooks/
├── src/
│   └── financial_ai_planner/
│       ├── __init__.py
│       ├── financial_profile.py
│       ├── financial_calculator.py
│       └── main.py
├── tests/
├── pyproject.toml
├── README.md
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/jatinchelani56/financial-ai-planner.git
cd financial-ai-planner
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install the project

```bash
python -m pip install -e .
```

### 5. Run the application

```bash
python -m financial_ai_planner.main
```

## Development Roadmap

- [x] Project setup and package structure
- [x] Financial profile and input validation
- [x] Basic financial calculations
- [ ] Improved financial validation and edge-case handling
- [ ] Automated testing
- [ ] Financial goal planning
- [ ] AI-powered financial recommendations
- [ ] Multi-agent system
- [ ] FastAPI backend
- [ ] Database integration
- [ ] Cloud deployment

## Project Status

Currently under active development. New features and improvements will be added incrementally.

## Disclaimer

This project is an educational software project and does not provide professional financial advice.