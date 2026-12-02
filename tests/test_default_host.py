"""The default LLM host is Ollama on this machine: no network's address is part of the library."""
from pathlib import Path

import embodiplan
from embodiplan import DEFAULT_HOST
from embodiplan.base import BasePlanner

PACKAGE = Path(embodiplan.__file__).parent


def test_the_default_host_is_ollama_on_this_machine():
    assert DEFAULT_HOST == "http://localhost:11434"


def test_a_planner_without_host_uses_it():
    assert embodiplan.cot(model="m").host == DEFAULT_HOST
    assert embodiplan.get("Direct", model="m").host == DEFAULT_HOST
    assert BasePlanner.__init__.__defaults__[0] == DEFAULT_HOST     # the signature default, not only the factories


def test_a_host_given_is_kept():
    assert embodiplan.cot(host="http://10.0.0.5:11434", model="m").host == "http://10.0.0.5:11434"


def test_no_site_address_is_left_in_the_package():
    hits = [str(p.relative_to(PACKAGE)) for p in PACKAGE.rglob("*.py") if "aistations" in p.read_text(encoding="utf-8")]
    assert hits == []
