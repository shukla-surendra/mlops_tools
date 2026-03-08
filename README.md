# mlops-cli-tool

Minimal Python package scaffold that exposes a CLI command.

## Setup

```bash
python -m pip install -e .
```

## Usage

```bash
mtool greet
mtool greet Surendra
mtool version
```

## Development Run (without install)

```bash
PYTHONPATH=src python -m mlops_cli_tool.cli greet Surendra
```
