from __future__ import annotations

import argparse
import sys
from pathlib import Path
from repo_runtime import confined_path

from .formats import dump_data
from .registry_loader import RegistryLoaderError
from .selection_engine import STATUS_TO_EXIT, select_from_paths

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_OUTPUT_ROOTS = [Path('/.aos-tmp'), ROOT / '.aos-tmp']


def _safe_output_path(path: Path) -> Path:
    target = path if path.is_absolute() else ROOT / path
    for root in ALLOWED_OUTPUT_ROOTS:
        try:
            return confined_path(root, target)
        except (ValueError, OSError, RuntimeError):
            continue
    raise SystemExit(50)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog='pattern_selection')
    sub = ap.add_subparsers(dest='command', required=True)
    sp = sub.add_parser('select', help='deterministically select and compose solution patterns')
    sp.add_argument('--request', required=True)
    sp.add_argument('--registry', required=True)
    sp.add_argument('--output')
    sp.add_argument('--json', action='store_true')
    sp.add_argument('--pretty', action='store_true')
    sp.add_argument('--force', action='store_true')
    args = ap.parse_args(argv)
    if args.command != 'select':
        return 0
    try:
        outcome = select_from_paths(Path(args.request), Path(args.registry))
    except RegistryLoaderError:
        return STATUS_TO_EXIT['INVALID_REGISTRY']
    except Exception:
        return STATUS_TO_EXIT['INVALID_REQUEST']
    payload = outcome.to_dict()
    text = dump_data(payload, json_mode=args.json, pretty=args.pretty)
    if args.output:
        out = _safe_output_path(Path(args.output))
        if out.exists() and not args.force:
            raise SystemExit(50)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + ('\n' if not text.endswith('\n') else ''), encoding='utf-8')
    else:
        sys.stdout.write(text)
        if not text.endswith('\n'):
            sys.stdout.write('\n')
    return outcome.exit_code


if __name__ == '__main__':
    raise SystemExit(main())
