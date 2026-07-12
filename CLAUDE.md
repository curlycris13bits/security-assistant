# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI-powered security assistant for threat analysis, MITRE ATT&CK mapping, and document-based security Q&A. Uses the Anthropic API for analysis.

## Commands

```bash
# Install in development mode
pip install -e ".[dev]"

# Run CLI
secassist --help
secassist analyze "suspicious PowerShell downloading from external URL"
secassist map-mitre "attacker used spearphishing to gain initial access"
secassist technique T1566
secassist docs ~/Desktop/PRC\ Resources --query "What TTPs are mentioned?"
secassist export-mitre -o attack_framework.csv
secassist chat

# Run tests
pytest
pytest tests/test_mitre.py -v
pytest -k "test_get_technique"

# Lint and type check
ruff check src/
ruff format src/
mypy src/
```

## Architecture

```
src/security_assistant/
├── client.py          # Anthropic API wrapper with security-focused system prompt
├── cli.py             # Click-based CLI (entry point: secassist)
├── analysis/          # Threat analysis and incident response
│   └── threats.py     # ThreatAnalyzer class
├── mitre/             # MITRE ATT&CK integration
│   └── mapper.py      # MitreMapper using enterpriseattack library
└── rag/               # Document Q&A
    └── documents.py   # DocumentStore for PDF/text ingestion
```

**Key patterns:**
- All modules accept an optional `SecurityAssistant` instance for shared conversation context
- The `MitreMapper.attack` property lazy-loads ATT&CK data (can be slow on first use)
- Document RAG truncates files >50k chars to fit context windows

## Environment

Requires `ANTHROPIC_API_KEY` environment variable, or pass `api_key` to `SecurityAssistant()`.

## Definition of Done

Run before considering any change complete:

```bash
ruff check src/ && mypy src/ && pytest
```
