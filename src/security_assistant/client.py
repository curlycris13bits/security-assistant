"""Anthropic client wrapper for security analysis."""

import os

from anthropic import Anthropic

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
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            messages=self.conversation_history,
        )

        assistant_message = response.content[0].text
        self.conversation_history.append({"role": "assistant", "content": assistant_message})

        return assistant_message

    def clear_history(self) -> None:
        """Clear conversation history."""
        self.conversation_history = []
