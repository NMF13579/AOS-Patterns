from __future__ import annotations

import json
from pathlib import Path
from typing import Any, List, Tuple


class SimpleYAMLParser:
    def __init__(self, text: str):
        self.lines = [line.rstrip("\n") for line in text.splitlines()]
        self.i = 0

    def parse(self) -> Any:
        self._skip_blank()
        if self.i >= len(self.lines):
            return None
        return self._parse_block(0)

    def _skip_blank(self) -> None:
        while self.i < len(self.lines) and not self.lines[self.i].strip():
            self.i += 1

    def _indent(self, line: str) -> int:
        return len(line) - len(line.lstrip(' '))

    def _peek(self) -> Tuple[int, str]:
        self._skip_blank()
        if self.i >= len(self.lines):
            return -1, ''
        line = self.lines[self.i]
        return self._indent(line), line.strip()

    def _parse_block(self, indent: int) -> Any:
        self._skip_blank()
        if self.i >= len(self.lines):
            return {}
        line = self.lines[self.i]
        cur_indent = self._indent(line)
        if cur_indent < indent:
            return {}
        if line[cur_indent:].startswith('- '):
            return self._parse_list(indent)
        return self._parse_map(indent)

    def _parse_map(self, indent: int) -> dict:
        obj = {}
        while self.i < len(self.lines):
            self._skip_blank()
            if self.i >= len(self.lines):
                break
            line = self.lines[self.i]
            cur_indent = self._indent(line)
            if cur_indent < indent:
                break
            stripped = line[cur_indent:]
            if stripped.startswith('- '):
                break
            if ':' not in stripped:
                raise ValueError(f'invalid YAML line: {line}')
            key, value = stripped.split(':', 1)
            key = key.strip()
            value = value.strip()
            self.i += 1
            if value == '':
                obj[key] = self._parse_block(indent + 2)
            else:
                obj[key] = self._parse_scalar(value)
        return obj

    def _parse_list(self, indent: int) -> list:
        out = []
        while self.i < len(self.lines):
            self._skip_blank()
            if self.i >= len(self.lines):
                break
            line = self.lines[self.i]
            cur_indent = self._indent(line)
            stripped = line[cur_indent:]
            if cur_indent < indent or not stripped.startswith('- '):
                break
            content = stripped[2:].strip()
            self.i += 1
            if not content:
                out.append(self._parse_block(indent + 2))
                continue
            if ':' in content:
                key, value = content.split(':', 1)
                item = {key.strip(): self._parse_scalar(value.strip()) if value.strip() else self._parse_block(indent + 2)}
                self._skip_blank()
                if self.i < len(self.lines):
                    nxt_indent = self._indent(self.lines[self.i])
                    if nxt_indent > cur_indent:
                        nested = self._parse_block(cur_indent + 2)
                        if isinstance(nested, dict):
                            item.update(nested)
                        elif nested not in (None, {}, []):
                            item['_'] = nested
                out.append(item)
            else:
                out.append(self._parse_scalar(content))
        return out

    def _parse_scalar(self, value: str) -> Any:
        if value in ('true', 'True'):
            return True
        if value in ('false', 'False'):
            return False
        if value in ('null', 'None', '~'):
            return None
        if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
            return value[1:-1]
        try:
            return int(value)
        except ValueError:
            pass
        return value


def load_data(path: Path) -> Any:
    text = path.read_text(encoding='utf-8')
    if path.suffix.lower() == '.json' or text.lstrip().startswith(('{', '[')):
        return json.loads(text)
    return SimpleYAMLParser(text).parse()


def _dump_scalar(value: Any) -> str:
    if value is True:
        return 'true'
    if value is False:
        return 'false'
    if value is None:
        return 'null'
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    return json.dumps(value, ensure_ascii=False)


def dump_yaml(data: Any, indent: int = 0) -> str:
    sp = ' ' * indent
    if isinstance(data, dict):
        lines = []
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                lines.append(f'{sp}{key}:')
                nested = dump_yaml(value, indent + 2)
                if nested:
                    lines.append(nested)
            else:
                lines.append(f'{sp}{key}: {_dump_scalar(value)}')
        return '\n'.join(lines)
    if isinstance(data, list):
        lines = []
        for item in data:
            if isinstance(item, dict):
                lines.append(f'{sp}-')
                nested = dump_yaml(item, indent + 2)
                if nested:
                    lines.append(nested)
            elif isinstance(item, list):
                lines.append(f'{sp}-')
                nested = dump_yaml(item, indent + 2)
                if nested:
                    lines.append(nested)
            else:
                lines.append(f'{sp}- {_dump_scalar(item)}')
        return '\n'.join(lines)
    return f'{sp}{_dump_scalar(data)}'


def dump_data(data: Any, json_mode: bool = False, pretty: bool = False) -> str:
    if json_mode:
        indent = 2 if pretty else None
        if indent is None:
            return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=False)
        return json.dumps(data, ensure_ascii=False, indent=indent)
    return dump_yaml(data)
