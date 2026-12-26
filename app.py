"""Bounded plan-search-rank agent for local catalogs or the arXiv Atom API."""
import argparse
import json
import re
import time
import xml.etree.ElementTree as ET
from urllib.parse import urlencode
from urllib.request import urlopen


def arxiv(query):
    params = urlencode({"search_query": " AND ".join("all:"+t for t in query),
                        "max_results": 10, "start": 0})
    with urlopen("https://export.arxiv.org/api/query?"+params, timeout=20) as response:
        root = ET.fromstring(response.read(2_000_000))
    return [{k: " ".join(entry.findtext("{*}"+k, "").split())
             for k in ("id", "title", "summary")} for entry in root.findall("{*}entry")]


def tokens(text):
    return list(dict.fromkeys(re.findall(r"[a-z0-9]+", text.lower())))


def research(topic, tool, limit=3):
    query = tokens(topic)[:6]
    if not query:
        raise ValueError("Supply an English research topic")
    seen, trace = {}, []
    while query and len(trace) < 3:
        if trace and tool is arxiv:
            time.sleep(3.2)
        rows = tool(query)
        for row in rows:
            if not row.get("id") or not row.get("title"):
                continue
            words = set(tokens(row["title"]+" "+row["summary"]))
            score = len(words & set(tokens(topic)))
            if score:
                seen[row["id"]] = (score, row)
        trace.append((list(query), len(seen)))
        if len(seen) >= limit:
            break
        query = query[:-1]
    ranked = sorted(seen.values(), key=lambda pair: (-pair[0], pair[1]["id"]))
    return trace, [row for _, row in ranked[:limit]]


def report(topic, trace, papers):
    lines = [f"# {topic}", "", "Search log (query / cumulative matches)"]
    lines.extend(f"- {' '.join(q)} / {n}" for q, n in trace)
    for p in papers:
        lines.extend(["", "## "+p["title"], p["id"], "", p["summary"][:300]])
    if not papers:
        lines.append("No evidence found.")
    return "\n".join(lines)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("topic", nargs="?", default="concept drift detection")
    p.add_argument("--live", action="store_true")
    args = p.parse_args()
    if args.live:
        tool = arxiv
    else:
        with open("catalog.json", encoding="utf-8") as stream:
            rows = json.load(stream)

        def tool(q):
            return [r for r in rows if set(q) <= set(tokens(r["title"]+" "+r["summary"]))]

    print(report(args.topic, *research(args.topic, tool)))
