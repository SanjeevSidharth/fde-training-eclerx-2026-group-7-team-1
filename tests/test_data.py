"""The data has the right size, its files fit together, and it is repeatable."""

import ast
import json

import generate_data
from common import BREAK_TYPES, DATA, KEY, ROOT, read_csv, read_json


def test_row_counts():
    assert len(read_csv(DATA / "tickets.csv")) == 300
    assert len(read_csv(DATA / "daily_volume.csv")) == 60
    assert len(read_csv(DATA / "trades.csv")) == 5000
    assert len(read_csv(DATA / "ssi.csv")) == 150
    assert len((DATA / "emails.jsonl").read_text(encoding="utf-8").splitlines()) == 120
    assert len(list((DATA / "sops").glob("*.md"))) == 12


def test_files_link_together():
    trades = {t["trade_id"]: t for t in read_csv(DATA / "trades.csv")}
    ssi = {s["counterparty_id"] for s in read_csv(DATA / "ssi.csv")}
    tickets = {t["ticket_id"]: t for t in read_csv(DATA / "tickets.csv")}
    assert len(ssi) == 150 and len(tickets) == 300
    assert all(t["counterparty_id"] in ssi for t in trades.values())
    assert all(trades[t["trade_id"]]["counterparty_id"] == t["counterparty_id"] for t in tickets.values())
    emails = [json.loads(line) for line in (DATA / "emails.jsonl").read_text(encoding="utf-8").splitlines()]
    assert all(e["ticket_id"] in tickets for e in emails)
    assert {k["ticket_id"] for k in read_csv(KEY / "tickets_key.csv")} == set(tickets)
    assert {k["true_break_type"] for k in read_csv(KEY / "tickets_key.csv")} == set(BREAK_TYPES)


def test_same_seed_gives_same_files(tmp_path, monkeypatch):
    monkeypatch.setattr(generate_data, "DATA", tmp_path)
    monkeypatch.setattr(generate_data, "KEY", tmp_path / "_answer_key")
    generate_data.main()
    made = [p for p in tmp_path.rglob("*") if p.is_file()]
    assert len(made) == 8
    for path in made:
        assert path.read_bytes() == (DATA / path.relative_to(tmp_path)).read_bytes(), path.name


def test_hidden_values_stay_within_30_percent_of_the_brief():
    hidden = read_json(KEY / "hidden_values.json")
    for name in ("breaks_per_day", "escalation_rate", "open_after_t2"):
        assert 0.7 <= hidden[name] / generate_data.BRIEF[name] <= 1.3


def test_profiler_never_looks_at_the_answers():
    source = (ROOT / "scripts/profile_data.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import | ast.ImportFrom) for a in n.names}
    modules = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    assert "KEY" not in imported and "generate_data" not in imported | modules
    code_without_docstring = source.split('"""', 2)[2]
    assert "_answer_key" not in code_without_docstring


def test_two_sops_contradict_each_other():
    old = (DATA / "sops/SOP-04-allocation.md").read_text(encoding="utf-8")
    new = (DATA / "sops/SOP-05-institutional-block-allocation.md").read_text(encoding="utf-8")
    assert "hold the whole block" in old
    assert "Do not hold the whole block" in new
