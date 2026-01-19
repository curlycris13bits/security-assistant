"""MITRE ATT&CK framework mapping functionality."""

import json

import enterpriseattack
import pandas as pd

from ..client import SecurityAssistant


class MitreMapper:
    """Map threats and behaviors to MITRE ATT&CK framework."""

    def __init__(self, assistant: SecurityAssistant | None = None):
        self.assistant = assistant or SecurityAssistant()
        self._attack_data: enterpriseattack.Attack | None = None

    @property
    def attack(self) -> enterpriseattack.Attack:
        """Lazy-load ATT&CK data."""
        if self._attack_data is None:
            self._attack_data = enterpriseattack.Attack()
        return self._attack_data

    def map_description(self, description: str) -> str:
        """Map a threat description to ATT&CK techniques."""
        tactics_info = self._get_tactics_summary()

        return self.assistant.analyze(
            description,
            context=f"""Map this threat description to MITRE ATT&CK techniques.

Available tactics: {tactics_info}

For each identified technique, provide:
1. Technique ID (e.g., T1566)
2. Technique name
3. Tactic category
4. Confidence level (high/medium/low)
5. Relevant mitigations""",
        )

    def get_technique_info(self, technique_id: str) -> dict | None:
        """Get detailed information about a specific technique."""
        for tactic in self.attack.tactics:
            for technique in tactic.techniques:
                if technique.id == technique_id:
                    return {
                        "id": technique.id,
                        "name": technique.name,
                        "tactic": tactic.name,
                        "description": getattr(technique, "description", ""),
                        "sub_techniques": [
                            {"id": st.id, "name": st.name} for st in technique.sub_techniques
                        ],
                    }
        return None

    def export_framework(self, output_path: str = "mitre_attack_export.csv") -> str:
        """Export the full ATT&CK framework to CSV."""
        rows = []
        for tactic in self.attack.tactics:
            for technique in tactic.techniques:
                rows.append(
                    {
                        "Tactic": tactic.name,
                        "Technique_ID": technique.id,
                        "Technique": technique.name,
                        "Subtechnique_ID": "",
                        "Subtechnique": "",
                    }
                )
                for sub in technique.sub_techniques:
                    rows.append(
                        {
                            "Tactic": tactic.name,
                            "Technique_ID": technique.id,
                            "Technique": technique.name,
                            "Subtechnique_ID": sub.id,
                            "Subtechnique": sub.name,
                        }
                    )

        df = pd.DataFrame(rows)
        df.to_csv(output_path, index=False)
        return output_path

    def _get_tactics_summary(self) -> str:
        """Get a summary of all tactics for context."""
        return ", ".join(t.name for t in self.attack.tactics)
