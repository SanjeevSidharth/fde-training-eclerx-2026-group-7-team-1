"""Results are up to date with the data, and every document agrees with them."""

import re
import zipfile

import check_method
import cost_model
import profile_data
import pytest
import rule_baseline
import score_options
import sync_numbers
import value_model
from common import RESULTS, ROOT, read_json

DOCS = [ROOT / "README.md", ROOT / "CLAUDE.md", ROOT / "data/README.md", *sorted((ROOT / "docs").rglob("*.md"))]


@pytest.mark.parametrize(
    ("name", "build"),
    [
        ("baseline", profile_data.profile),
        ("rule_baseline", rule_baseline.evaluate),
        ("cost_model", cost_model.build),
        ("value_model", value_model.build),
        ("options", score_options.build),
    ],
)
def test_saved_results_match_a_fresh_run(name, build):
    assert read_json(RESULTS / f"{name}.json") == build()


@pytest.mark.parametrize(
    ("path", "module", "name"),
    [
        ("01-discovery/data-profile.md", profile_data, "baseline"),
        ("01-discovery/rule-baseline.md", rule_baseline, "rule_baseline"),
        ("02-value/cost-model.md", cost_model, "cost_model"),
        ("02-value/roi-model.md", value_model, "value_model"),
        ("03-options/options-matrix.md", score_options, "options"),
    ],
)
def test_generated_documents_are_current(path, module, name):
    assert (ROOT / "docs" / path).read_text(encoding="utf-8") == module.report(read_json(RESULTS / f"{name}.json"))


def test_numbers_in_documents_match_results():
    assert sync_numbers.main(check=True) == 0


def test_profiler_finds_the_hidden_values():
    for name, truth, _, ci in check_method.compare():
        assert ci[0] <= truth <= ci[1], name


def test_weights_add_up_to_100():
    for w in [score_options.WEIGHTS.values(), *score_options.OTHER_WEIGHTS.values()]:
        assert sum(w) == 100


def test_cost_of_option_b_by_hand():
    m = cost_model.build()
    i = m["inputs"]
    usd = (
        i["classify_share"] * (123 * 2.2 + 4 * 11)
        + (255 + i["extra_sop_tokens"]) * 2.2
        + 197 * 11
        + i["draft_share"] * (158 * 2.2 + 405 * 11)
    ) / 1e6
    assert m["options"]["B"]["model_usd_per_break"] == pytest.approx(usd, abs=5e-5)


def test_links_between_documents_work():
    broken = []
    for doc in DOCS:
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", doc.read_text(encoding="utf-8")):
            if not target.startswith(("http", "mailto")) and not (doc.parent / target).exists():
                broken.append(f"{doc.relative_to(ROOT)} -> {target}")
    assert not broken


def test_deck_uses_the_current_numbers():
    with zipfile.ZipFile(ROOT / "docs/readout/sprint1-readout.pptx") as z:
        slides = [n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]
        text = " ".join(" ".join(re.findall(r"<a:t>([^<]*)</a:t>", z.read(n).decode("utf-8"))) for n in slides)
    b, v, o = (read_json(RESULTS / f"{n}.json") for n in ("baseline", "value_model", "options"))
    expected = [
        f"{b['volume']['mean']:,}",
        f"{b['effort']['mean']}",
        f"{b['escalation']['pct']}%",
        f"{b['late']['pct']}%",
        f"{v['options']['B']['saved_minutes']}",
        f"{v['options']['B']['payback_months']}",
        f"{v['pilot']['share_pct']}%",
        *[f"{t:.2f}" for t in o["totals"].values()],
    ]
    assert not [x for x in expected if x not in text]
