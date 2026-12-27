from __future__ import annotations

import argparse
import sys
from pathlib import Path
from repo_runtime import confined_path

from .formats import dump_data
from .review_engine import STATUS_TO_EXIT, review_from_paths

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
    ap = argparse.ArgumentParser(prog='ux_knowledge')
    sub = ap.add_subparsers(dest='command', required=True)
    rp = sub.add_parser('review', help='review a project ux skeleton against the advisory ux library')
    rp.add_argument('--request', required=True)
    rp.add_argument('--ux-registry', required=True)
    rp.add_argument('--solution-registry', required=True)
    rp.add_argument('--output')
    rp.add_argument('--json', action='store_true')
    rp.add_argument('--pretty', action='store_true')
    rp.add_argument('--force', action='store_true')
    args = ap.parse_args(argv)
    if args.command != 'review':
        return 0
    outcome = review_from_paths(Path(args.request), Path(args.ux_registry), Path(args.solution_registry))
    payload = outcome.to_dict()
    text = dump_data(payload, json_mode=args.json, pretty=args.pretty)
    if args.output:
        out = _safe_output_path(Path(args.output))
        if out.exists() and not args.force:
            raise SystemExit(50)
        out.parent.mkdir(parents=True, exist_ok=True)
        suffix = '\n' if not text.endswith('\n') else ''
        out.write_text(text + suffix, encoding='utf-8')
    else:
        sys.stdout.write(text)
        if not text.endswith('\n'):
            sys.stdout.write('\n')
    return outcome.exit_code


if __name__ == '__main__':
    raise SystemExit(main())
