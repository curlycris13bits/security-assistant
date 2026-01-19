# Security Assistant

AI-powered security assistant for threat analysis, MITRE ATT&CK mapping, and security document Q&A.

## Installation

```bash
pip install -e ".[dev]"
export ANTHROPIC_API_KEY="your-key"
```

## Usage

```bash
secassist chat                              # Interactive session
secassist analyze "threat description"      # Analyze threats
secassist map-mitre "behavior description"  # Map to ATT&CK
secassist technique T1566                   # Lookup technique
secassist docs ./reports --query "question" # Query documents
```
