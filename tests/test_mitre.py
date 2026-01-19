"""Tests for MITRE ATT&CK mapper."""

import pytest

from security_assistant.mitre import MitreMapper


class TestMitreMapper:
    def test_get_technique_info_exists(self) -> None:
        mapper = MitreMapper()
        info = mapper.get_technique_info("T1566")
        assert info is not None
        assert info["id"] == "T1566"
        assert "Phishing" in info["name"]

    def test_get_technique_info_not_found(self) -> None:
        mapper = MitreMapper()
        info = mapper.get_technique_info("T9999")
        assert info is None

    def test_tactics_summary(self) -> None:
        mapper = MitreMapper()
        summary = mapper._get_tactics_summary()
        assert "Initial Access" in summary
        assert "Execution" in summary
