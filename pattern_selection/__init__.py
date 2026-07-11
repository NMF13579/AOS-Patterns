"""Deterministic Pattern Selection and Composition Engine.

The package is intentionally named ``pattern_selection`` to avoid shadowing
Python's standard-library ``selectors`` module.
"""

from .selection_engine import STATUS_TO_EXIT, select, select_from_paths
from .registry_loader import load_registry, load_selection_request

__all__ = [
    'STATUS_TO_EXIT',
    'load_registry',
    'load_selection_request',
    'select',
    'select_from_paths',
]
