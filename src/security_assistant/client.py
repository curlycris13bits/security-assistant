"""Anthropic client wrapper for security analysis."""

import os

from anthropic import Anthropic

DEFAULT_MODEL = "claude-sonnet-5-5"

SYSTEM_PROMPT = """You are a cybersecurity expert assistant specializing in:
- Threat intelligence analysis and report interpretation
- MITRE ATT&CK framework mapping and TTP identification
- Malware analysis and incident response guidance
- Security architecture and defensive recommendations

When analyzing threats:
1. Identify relevant TTPs and map them to MITRE ATT&CK
2. Assess severity and potential impact
3. Provide actionable defensive recommendations
4. Reference specific mitigations from the ATT&CK framework

Be precise, technical, and actionable in your responses."""


class SecurityAssistant:
    """Main client for AI-powered security analysis."""

    def __init__(self, api_key: str | None = None):
        self.client = Anthropic(api_key=api_key or os.environ.get("ANTHROPIC_API_KEY"))
        self.conversation_history: list[dict] = []

    def analyze(self, content: str, context: str = "") -> str:
        """Analyze security content and return insights."""
        user_message = content
        if context:
            user_message = f"Context: {context}\n\nContent to analyze:\n{content}"

        self.conversation_history.append({"role": "user", "content": user_message})

        response = self.client.messages.create(
            model=os.environ.get("SECASSIST_MODEL", DEFAULT_MODEL),
            max_tokens=8192,
            system=SYSTEM_PROMPT,
            messages=self.conversation_history,
        )

        # Newer models may return thinking blocks before the text; keep only text.
        assistant_message = "".join(
            block.text for block in response.content if block.type == "text"
        )
        self.conversation_history.append({"role": "assistant", "content": assistant_message})

        return assistant_message

    def clear_history(self) -> None:
        """Clear conversation history."""
        self.conversation_history = []
