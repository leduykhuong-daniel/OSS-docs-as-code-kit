"""Shared helpers for the docs-as-code lifecycle scripts.

Python 3 standard library only — no pyyaml. A deliberately small frontmatter
parser that handles exactly what the product-docs templates use:
  - top-level `key: value`
  - `key:` followed by indented `- item` lists
  - a nested `traceability:` block with `upstream:` / `downstream:` lists
Inline YAML comments (`# ...`) on scalar values are stripped.
"""

import os
import re

ARTIFACT_GLOB_DIRS = ("product-docs", "contracts")
ID_RE = re.compile(r"^[A-Z]+-\d+")  # e.g. BRD-001, FR-014, CONTRACT-... (see is_id)


def _strip_comment(value):
    """Remove a trailing ` # comment` from an unquoted scalar."""
    v = value.strip()
    if v[:1] in ("'", '"'):
        return v.strip("'\"")
    # split on whitespace+hash (inline comment), keep the left side
    return re.split(r"\s+#", v, 1)[0].strip().strip("'\"")


def parse_frontmatter(text):
    """Return a dict of the YAML frontmatter block, or {} if none.

    Lists become Python lists; `traceability` becomes a dict with
    `upstream`/`downstream` list values.
    """
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    block = text[3:end].strip("\n")
    data = {}
    cur_key = None          # current top-level list key
    in_trace = False        # inside the traceability: block
    trace_sub = None        # 'upstream' | 'downstream'
    for raw in block.split("\n"):
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        stripped = raw.strip()

        # list item
        if stripped.startswith("- "):
            item = _strip_comment(stripped[2:])
            if in_trace and trace_sub is not None:
                data["traceability"][trace_sub].append(item)
            elif cur_key is not None:
                data.setdefault(cur_key, [])
                if isinstance(data[cur_key], list):
                    data[cur_key].append(item)
            continue

        # key: ... line
        if ":" not in stripped:
            continue
        key, _, val = stripped.partition(":")
        key = key.strip()
        val = val.strip()

        if indent == 0:
            in_trace = (key == "traceability")
            trace_sub = None
            cur_key = key
            if in_trace:
                data["traceability"] = {"upstream": [], "downstream": []}
            elif val == "":
                data.setdefault(key, [])  # a list will follow
            else:
                data[key] = _strip_comment(val)
        elif in_trace and key in ("upstream", "downstream"):
            trace_sub = key
            data["traceability"].setdefault(key, [])
    return data


def is_id(token):
    """True if a traceability entry looks like an artifact id (not prose)."""
    return bool(ID_RE.match(token.strip()))


def short_id(token):
    """`PRD-001-refunds` -> `PRD-001`; `CONTRACT-bff-refund` -> `CONTRACT-bff-refund`."""
    t = token.strip()
    m = re.match(r"^([A-Z]+-\d+)", t)
    return m.group(1) if m else t


def iter_doc_files(root):
    """Yield every .md under a product-docs/ or contracts/ tree below root."""
    for dirpath, _dirs, files in os.walk(root):
        if ".git" in dirpath:
            continue
        rel = dirpath.replace(root, "")
        if not any(seg in rel for seg in ARTIFACT_GLOB_DIRS):
            continue
        for f in files:
            if f.endswith(".md") and not f.startswith("_TEMPLATE") and f != "README.md":
                yield os.path.join(dirpath, f)


def load_artifacts(root):
    """Return list of dicts: {path, id, short, fm} for each artifact .md."""
    out = []
    for path in iter_doc_files(root):
        try:
            with open(path, encoding="utf-8") as fh:
                fm = parse_frontmatter(fh.read())
        except OSError:
            continue
        aid = fm.get("id") or os.path.splitext(os.path.basename(path))[0]
        out.append({"path": path, "id": aid, "short": short_id(aid), "fm": fm})
    return out
