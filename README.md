# AI Learning Project

A machine learning training framework with standardized development environment.

## Features

- Standard Python project structure
- CLI-based training command
- Test automation with pytest
- Code quality tools (ruff, mypy)
- Jupyter notebook support
- Docker support

## Installation

### One-command installation

```bash
# Using uv (recommended)
uv sync

# Using pip
pip install -e .
```

### Development installation

```bash
uv sync --group dev
```

## Usage

### Run training from command line

```bash
ai-learning train
```

Or use Python:

```bash
python -m ai_learning train
```

### Run tests

```bash
pytest
```

### Code quality checks

```bash
# Run ruff linter
ruff check .

# Run mypy type checker
mypy src/
```

### Jupyter Notebook

```bash
jupyter lab
# or
jupyter notebook
```

## Project Structure

```
ai-learning/
├── src/                 # Source code
│   └── ai_learning/
├── tests/              # Test files
├── notebooks/          # Jupyter notebooks
├── experiments/        # Experiment tracking
├── reports/             # Analysis reports
├── data/               # Data storage
├── pyproject.toml      # Project configuration
├── Dockerfile          # Docker configuration
└── README.md
```

## Docker

Build and run with Docker:

```bash
docker build -t ai-learning .
docker run ai-learning train
```