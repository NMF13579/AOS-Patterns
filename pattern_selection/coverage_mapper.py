from __future__ import annotations

from typing import List

from .models import CoverageItem, SelectionOutcome



def build_coverage_matrix(outcome: SelectionOutcome) -> List[CoverageItem]:
    return list(outcome.report.coverage)
