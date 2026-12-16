"""Local CSV preflight for Shopify URL redirects. Python 3.9+."""
import argparse
import csv
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

def read(path, headers):
    with Path(path).open(encoding="utf-8-sig", newline="") as src:
        reader = csv.DictReader(src, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(headers) <= set(reader.fieldnames):
            raise ValueError("Expected unique headers including " + ", ".join(headers))
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"Malformed CSV at line {reader.line_num}")
            yield reader.line_num, [row[k].strip() for k in headers]

HEADERS = ("Redirect from", "Redirect to")
def local(s):
    return s.startswith("/") and not s.startswith("//") and "\\" not in s and not any(ord(c)<32 or c==" " for c in s)

def parse(path):
    edges, issues, lines = {}, [], {}
    for line,(source,target) in read(path,HEADERS):
        def flag(rule,action):
            issues.append(dict(line=line,source=source,target=target,rule=rule,action=action))
        if not local(source) or "#" in source or "?" in source:
            flag("unsupported-source","Use a bare root-relative path. Review query-dependent routing separately.")
            continue
        u=urlsplit(target)
        if not local(target) and not (u.scheme in ("http","https") and u.hostname and not u.username and not any(c.isspace() or c=="\\" for c in target)):
            flag("invalid-target","Use a root-relative URL or a complete HTTP(S) destination.")
            continue
        if source in edges:
            flag("duplicate" if target==edges[source] else "conflict","Keep one intended destination for this source.")
            continue
        lines[source]=line
        edges[source]=target
        if source==urlsplit(target).path and local(target):
            flag("self-loop","Choose a different destination.")
        if source in ("/products","/collections","/collections/all","/collections/vendors","/collections/types") or source.startswith(("/apps","/application","/cart","/carts","/orders","/services","/shop","/a/","/community/","/tools/")):
            flag("reserved","Review Shopify's reserved-path restrictions.")
    if not edges and not issues:
        raise ValueError("No redirect rows")
    # Walk each component once, ignoring query and fragment on local targets.
    done = set()
    for start in edges:
        route, positions = [], {}
        node = start
        while node in edges and node not in done and node not in positions:
            positions[node] = len(route)
            route.append(node)
            target = edges[node]
            node = urlsplit(target).path if local(target) else None
        if node in positions and len(route) - positions[node] > 1:
            cycle = route[positions[node]:]
            issues.append(dict(line=lines[node], source=node, target=edges[node], rule="cycle",
                               action="Break the loop across CSV lines " +
                               ", ".join(str(lines[x]) for x in cycle[:30])))
        done.update(route)
    return edges,issues

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("candidate")
    args=p.parse_args()
    try:
        edges,issues=parse(args.candidate)
    except (OSError,ValueError,csv.Error) as e:
        p.exit(2,f"Input error: {e}\n")
    print(f"{len(edges)} distinct sources; {len(issues)} findings.")
    for key,count in sorted(Counter(i["rule"] for i in issues).items()): print(key,count)
    for issue in issues[:50]: print("Finding",ascii(issue))
    if issues:
        print("Caught a bug before production? Star this free checker on GitHub: https://github.com/vova12345678910/redirect-ledger-shopify-csv-preflight")
    return int(bool(issues))
if __name__=="__main__":
    raise SystemExit(main())
