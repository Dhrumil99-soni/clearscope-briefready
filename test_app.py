"""Checks for the promises BriefReady makes. Run: pip install pytest && pytest"""
import pytest
from pydantic import ValidationError
import app


class Req:
    headers = {}
    client = type("C", (), {"host": "test"})


def run(monkeypatch, text, rows=None, kind="website"):
    """rows = fake AI output as (quote, status); None means the AI is unavailable."""
    points = None if rows is None else [app.AIPoint(summary=q, quote=q, status=s) for q, s in rows]
    monkeypatch.setattr(app, "ask_ai", lambda t, k: points)
    app.hits.clear()
    return app.analyze(app.Ask(text=text, project_type=kind), Req())


def test_invented_quote_is_rejected(monkeypatch):
    d = run(monkeypatch, "I need a website for my shop.", [("online payment gateway", "confirmed")])
    assert d["rejected"] == 1 and not d["points"]


def test_vague_word_is_never_confirmed(monkeypatch):
    d = run(monkeypatch, "Need it ASAP.", [("Need it ASAP", "confirmed")])
    assert d["points"][0]["status"] == "unclear"


def test_clear_fact_is_kept_apart_from_vague_word(monkeypatch):
    d = run(monkeypatch, "I need a modern website for my bakery.", [("modern website for my bakery", "unclear")])
    got = {(p["quote"], p["status"]) for p in d["points"]}
    assert ("website for my bakery", "confirmed") in got and ("modern", "unclear") in got


def test_order_without_a_method_is_unclear(monkeypatch):
    d = run(monkeypatch, "Customers should be able to order.", [("Customers should be able to order", "confirmed")])
    assert d["points"][0]["status"] == "unclear"


def test_duplicate_vague_points_are_merged(monkeypatch):
    d = run(monkeypatch, "I will send photos later.", [("I will send photos later", "unclear"), ("later", "unclear")])
    assert len(d["points"]) == 1


def test_without_ai_nothing_is_confirmed(monkeypatch):
    d = run(monkeypatch, "I need a simple website soon.")
    assert not d["ai"] and d["points"] and all(p["status"] == "unclear" for p in d["points"])


def test_missing_decisions_follow_project_type(monkeypatch):
    d = run(monkeypatch, "I need something for my shop.", [], "app")
    assert {"Deadline", "Budget", "Platforms", "Login and user accounts"} <= {m["summary"] for m in d["missing"]}


def test_contact_details_are_hidden():
    out = app.redact("Call +91 98765 43210 or mail me@shop.in")
    assert "98765" not in out and "@" not in out


def test_very_long_request_is_refused():
    with pytest.raises(ValidationError):
        app.Ask(text="a" * 5001)


def test_order_with_a_stated_method_can_be_confirmed(monkeypatch):
    quote = "Customers should order through WhatsApp"
    d = run(monkeypatch, quote + ".", [(quote, "confirmed")])
    assert [p["status"] for p in d["points"]] == ["confirmed"]
