#!/usr/bin/env python3
"""Build the web and GitHub editions of Financial Agent Atlas with Python 3.9+."""

import argparse
import json
import re
from datetime import date
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MARKER = "__ATLAS_DATA__"
AREAS = ["Research agents", "Market data", "Portfolios", "Backtesting",
         "Execution", "Agent infrastructure"]
REQUIRED = {"id", "name", "area", "url", "purpose", "question", "evidence", "updated"}
OPTIONAL = {"via", "notes", "reference", "category", "caption"}
HTTPS = re.compile(
    r"https://(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
    r"(?!(?:local|localhost|internal|lan|home)\b)[a-z]{2,63}"
    r"(?:[/?#](?:[A-Za-z0-9._~:/?#@!$&'*+,=-]|%[0-9A-Fa-f]{2})*)?"
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"Duplicate JSON field {key!r}")
        obj[key] = value
    return obj


def fields(obj, required, label, optional=()):
    require(isinstance(obj, dict), f"{label} must be an object")
    missing = required.difference(obj)
    extra = set(obj).difference(required, optional)
    require(not missing, f"{label} is missing {sorted(missing)}")
    require(not extra, f"{label} has unexpected fields {sorted(extra)}")


def check_date(value, label):
    try:
        if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            return date.fromisoformat(value)
    except ValueError:
        pass
    raise ValueError(f"{label} must be a calendar date in YYYY-MM-DD format")


def validate(data):
    fields(data, {"updated", "featured", "areas", "tools"}, "Atlas")
    updated = check_date(data["updated"], "Atlas updated")
    require(data["areas"] == AREAS, f"Expected areas in this order {AREAS}")
    require(isinstance(data["tools"], list) and data["tools"], "Expected a nonempty tools list")
    seen = {"id": set(), "name": set(), "url": set()}
    for i, tool in enumerate(data["tools"]):
        label = f"tools[{i}]"
        fields(tool, REQUIRED, label, OPTIONAL)
        for key, value in tool.items():
            require(isinstance(value, str) and value and value == value.strip() and value.isprintable(),
                    f"{label}.{key} must contain a single line of trimmed text")
        label = tool["id"]
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", label), f"Invalid tool ID {label!r}")
        require(tool["area"] in AREAS, f"{label} has an unknown area")
        require(tool["evidence"] in ("Project repository", "Benchmark study",
                                      "Provider documentation", "Product page"), f"{label} has invalid evidence")
        require(tool["question"].endswith("?"), f"{label} needs a question ending in ?")
        require(check_date(tool["updated"], label) <= updated, f"{label} is newer than the atlas")
        for key in ("url", "reference", "via"):
            if key in tool:
                require(HTTPS.fullmatch(tool[key]), f"{label}.{key} must be a public HTTPS URL")
        if "via" in tool:
            require(re.fullmatch(r"https://x\.com/[A-Za-z0-9_]{1,15}/status/[0-9]+", tool["via"]),
                    f"{label}.via must link directly to an X post")
        for key, values in seen.items():
            value = tool[key].rstrip("/") if key == "url" else tool[key].casefold()
            require(value not in values, f"Duplicate {key} at {label}")
            values.add(value)

    featured = data["featured"]
    require(isinstance(featured, list) and len(featured) == 3
            and all(isinstance(item, str) and item in seen["id"] for item in featured)
            and len(set(featured)) == 3, "Featured must list three distinct existing tool IDs")
    for tool in data["tools"]:
        if tool["id"] in featured:
            require("category" in tool and "caption" in tool,
                    f"Featured tool {tool['id']} needs a category and caption")


def markdown(text):
    return re.sub(r"([\\`*_\[\]~])", r"\\\1", escape(text, quote=False))


def directory(data):
    links = [f"[{area}](#{area.lower().replace(' ', '-')})" for area in data["areas"]]
    lines = ["# Financial Agent Atlas", "",
             f"{len(data['tools'])} tools · Updated {data['updated']}", "", " · ".join(links), ""]
    lines.extend(["Entries identify the kind of public source consulted. "
                  "Dates refer to the underlying research notes. Tool behavior and investment results are unverified.", ""])
    tools = sorted(data["tools"], key=lambda tool: tool["name"].casefold())
    for area in data["areas"]:
        lines.extend([f"## {area}", ""])
        for tool in tools:
            if tool["area"] != area:
                continue
            lines.extend([f"### [{markdown(tool['name'])}]({tool['url']})", "",
                          markdown(tool["purpose"]), ""])
            if "notes" in tool:
                lines.extend([markdown(tool["notes"]), ""])
            lines.extend([f"**Research question** · {markdown(tool['question'])}", ""])
            details = [tool["evidence"], tool["updated"]]
            if "reference" in tool:
                details.append(f"[Additional reference]({tool['reference']})")
            if "via" in tool:
                author = tool["via"].split("/")[3]
                details.append(f"[Original post by @{author}]({tool['via']})")
            lines.extend([" · ".join(details), ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files are stale")
    args = parser.parse_args()
    try:
        data = json.loads((ROOT / "atlas.json").read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        validate(data)
        template = (ROOT / "template.html").read_text(encoding="utf-8")
        require(template.count(MARKER) == 1, f"Expected exactly one {MARKER} in template.html")
        literal = json.dumps(data, separators=(",", ":"))
        literal = literal.translate(str.maketrans({"<": r"\u003c", ">": r"\u003e", "&": r"\u0026"}))
        outputs = {"index.html": template.replace(MARKER, literal), "DIRECTORY.md": directory(data)}
        stale = []
        for name, text in outputs.items():
            path = ROOT / name
            if args.check:
                if not path.is_file() or path.read_bytes() != text.encode("utf-8"):
                    stale.append(name)
            else:
                path.write_bytes(text.encode("utf-8"))
        if args.check:
            readme = (ROOT / "README.md").read_text(encoding="utf-8")
            require(f"**{len(data['tools'])} tools " in readme, "Refresh the tool count in README.md")
            for tool in data["tools"]:
                if tool["id"] in data["featured"]:
                    require(tool["url"] in readme, f"Update README.md for {tool['id']}")
        require(not stale, f"Run python3 build.py to regenerate {', '.join(stale)}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Build failed — {error}\n")
    print("Checked" if args.check else "Built", "index.html and DIRECTORY.md")


if __name__ == "__main__":
    main()
