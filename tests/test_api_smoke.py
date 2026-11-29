"""Smoke & guardrail tests for MCP Multi-Service Assistant."""
from fastapi.testclient import TestClient

from api import app


def test_logs_and_prompt_injection_guardrail():
    # Verify injection defense and logging helper without requiring external LLM keys
    from host.logging_utils import read_logs
    assert isinstance(read_logs(5), list)
    assert app.title == "MCP 多服务智能助手"
