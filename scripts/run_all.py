"""Rebuild everything in order: data, measurements, models, documents.

uv run python scripts/run_all.py
"""

import check_method
import cost_model
import generate_data
import profile_data
import rule_baseline
import score_options
import sync_numbers
import value_model

if __name__ == "__main__":
    for step in (generate_data, profile_data, rule_baseline, check_method, cost_model, value_model, score_options):
        step.main()
    sync_numbers.main()
