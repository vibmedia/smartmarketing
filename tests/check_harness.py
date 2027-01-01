#!/usr/bin/env python3
"""smartmarketing harness file check (stdlib only). Same rules as anythingharness's `unit:` target, for one repo.

  criteria.json parses; every criterion has id, text, verify and passes; passes:true needs an evidence file newer
  than criteria.json that quotes its id and 'exit code 0'.
  .agent/GATES.md: every gate row names an enforcer.
  PROGRESS.md: only gained lines compared with the last commit (append only).
  harness.lock names repo, ref, commit and profile. init.sh is executable.
  AGENTS.md and the four roles exist.
  Added by anythingharness templates (AH-09): design package present (SYSTEM-DESIGN.md with a Search first section,
  stories/ with EARS and TC rows, masters/), catalog-info.yaml names owns and refuses (H16), limits.json holds numbers
  for steps, tool_calls, minutes, spend_inr and same_call_twice (H2), ledger.jsonl rows carry ts, action, target, undo (H11).
Exit 0 only if all pass. `--selftest` runs each rule on a planted break and must see it fail.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = ".agent"  # harness files live in .agent/ (anythingharness layout)


def committed(root, rel):
    p = subprocess.run(["git", "-C", root, "show", "HEAD:" + rel], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None


def check(root, committed_progress="auto"):
    out = []
    add = lambda name, ok, why="": out.append((name, ok, why))
    # criteria
    cp = os.path.join(root, H, "criteria.json")
    try:
        crit = json.load(open(cp, encoding="utf-8"))
        ok = isinstance(crit, list) and all({"id", "text", "verify", "passes"} <= set(c) for c in crit)
        add("criteria_parse", ok, "" if ok else "each row needs id, text, verify, passes")
    except (OSError, ValueError) as e:
        crit = []; add("criteria_parse", False, str(e)[:80])
    bad = []
    for c in crit:
        if not str(c.get("verify", "")).strip():
            bad.append(c.get("id", "?") + ": empty verify")
        if c.get("passes") is True:
            ev = [f for f in glob.glob(os.path.join(root, H, "evidence", "**", c["id"] + ".txt"), recursive=True)
                  if os.path.getmtime(f) >= os.path.getmtime(cp)]
            if not any(c["id"] in open(f, encoding="utf-8").read() and re.search(r"(?m)^exit code 0\s*$", open(f, encoding="utf-8").read()) for f in ev):
                bad.append(c["id"] + ": passes with no newer evidence showing exit code 0")
    add("criteria_have_evidence", not bad, "; ".join(bad))
    # gates
    gp = os.path.join(root, H, "GATES.md")
    rows = []
    if os.path.isfile(gp):
        for l in open(gp, encoding="utf-8"):
            cells = [x.strip() for x in l.strip().strip("|").split("|")] if l.startswith("|") else []
            if len(cells) == 2 and cells[0] not in ("Rule", "") and not set(cells[0]) <= set("-"):
                rows.append(cells)
    nobody = [r[0][:40] for r in rows if not r[1] or r[1].lower() in ("none", "n/a", "-", "tbd")]
    add("gates_name_enforcers", bool(rows) and not nobody, "no gate rows" if not rows else "; ".join(nobody))
    # progress append-only
    pp = os.path.join(root, H, "PROGRESS.md")
    now = open(pp, encoding="utf-8").read().splitlines() if os.path.isfile(pp) else None
    old = committed(root, H + "/PROGRESS.md") if committed_progress == "auto" else committed_progress
    if now is None:
        add("progress_append_only", False, "PROGRESS.md missing")
    elif old is None:
        add("progress_append_only", True, "not committed yet")
    else:
        it = iter(now)
        add("progress_append_only", all(l in it for l in old.splitlines()), "a committed line was removed or changed")
    # lock, init, roles
    lp = os.path.join(root, H, "harness.lock")
    lock = open(lp, encoding="utf-8").read() if os.path.isfile(lp) else ""
    missing = [k for k in ("repo:", "ref:", "commit:", "profile:") if not re.search(r"(?m)^" + k + r"\s*\S", lock)]
    add("harness_lock", not missing, ", ".join(missing))
    ip = os.path.join(root, "init.sh")
    add("init_executable", os.path.isfile(ip) and os.access(ip, os.X_OK))
    roles = [r for r in ("builder", "checker", "critic", "maintainer") if not os.path.isfile(os.path.join(root, ".kilo", "agent", r + ".md"))]
    add("agents_and_roles", os.path.isfile(os.path.join(root, "AGENTS.md")) and not roles, ", ".join(roles))
    # the checker may run every verify command (1 Jan 2027: a checker with bash denied could prove nothing)
    allow, kp = set(), os.path.join(root, ".kilo", "agent", "checker.md")
    if os.path.isfile(kp):
        for m in re.finditer(r'(?m)^\s+"([^"]+)":\s*allow\s*$', open(kp, encoding="utf-8").read()):
            allow.add(m.group(1))
    def allowed(cmd):
        return any(a == cmd or (a.endswith("*") and cmd.startswith(a[:-1])) for a in allow if a != "*")
    blocked = [c.get("id", "?") for c in crit if str(c.get("verify", "")).strip() and not allowed(c["verify"].strip())]
    add("checker_can_run_verify", not blocked, "checker.md does not allow: " + ", ".join(blocked))
    # AH-09 rules
    sd = os.path.join(root, H, "SYSTEM-DESIGN.md")
    sdt = open(sd, encoding="utf-8").read() if os.path.isfile(sd) else ""
    add("design_has_search_first", bool(re.search(r"(?mi)^#+ .*search first", sdt)), "SYSTEM-DESIGN.md needs a 'Search first' section")
    st = [f for f in glob.glob(os.path.join(root, H, "stories", "*.md")) if os.path.basename(f) != "README.md"]
    weak = [os.path.basename(f) for f in st if not re.search(r"\*\*EARS:\*\*", open(f, encoding="utf-8").read())
            or not re.search(r"(?m)^\| *[A-Z0-9]+-[0-9]+-TC[0-9]+", open(f, encoding="utf-8").read())]
    add("stories_have_ears_and_tcs", bool(st) and not weak, "no story" if not st else "; ".join(weak))
    add("masters_folder", os.path.isdir(os.path.join(root, H, "masters")))
    cat = open(os.path.join(root, "catalog-info.yaml"), encoding="utf-8").read() if os.path.isfile(os.path.join(root, "catalog-info.yaml")) else ""
    miss = [k for k in ("owns:", "refuses:") if not re.search(r"(?m)^\s*" + k + r"\s*(\S|\n\s*-\s*\S)", cat)]
    add("boundary_declared", bool(cat) and not miss, "catalog-info.yaml needs " + ", ".join(miss or ["the file"]))
    try:
        lim = json.load(open(os.path.join(root, H, "limits.json"), encoding="utf-8"))
        nums = [k for k in ("steps", "tool_calls", "minutes", "spend_inr", "same_call_twice")
                if not isinstance(lim.get(k), (int, float)) or isinstance(lim.get(k), bool)]
        add("limits_are_numbers", not nums, "not a number: " + ", ".join(nums))
    except (OSError, ValueError) as e:
        add("limits_are_numbers", False, str(e)[:80])
    lp2, badl = os.path.join(root, H, "ledger.jsonl"), []
    if os.path.isfile(lp2):
        for i, l in enumerate(open(lp2, encoding="utf-8"), 1):
            if not l.strip():
                continue
            try:
                r = json.loads(l)
            except ValueError:
                badl.append("line %d not json" % i); continue
            if not all(str(r.get(k, "")).strip() for k in ("ts", "action", "target", "undo")):
                badl.append("line %d needs ts, action, target, undo" % i)
    add("ledger_rows_have_undo", os.path.isfile(lp2) and not badl, "no ledger.jsonl" if not os.path.isfile(lp2) else "; ".join(badl))
    return out


def selftest():
    good = tempfile.mkdtemp(); shutil.rmtree(good)
    shutil.copytree(ROOT, good, symlinks=True, ignore=shutil.ignore_patterns(".git", "target", "node_modules", "evidence"))
    prog = open(os.path.join(good, H, "PROGRESS.md")).read()
    results = []

    def case(name, expect_ok, mutate, rule, committed_progress=prog):
        d = tempfile.mkdtemp(); shutil.rmtree(d); shutil.copytree(good, d, symlinks=True)
        mutate(d)
        got = dict((n, ok) for n, ok, _ in check(d, committed_progress))[rule]
        results.append((name, expect_ok, got))

    case("good: all rules pass", True, lambda d: None, "criteria_have_evidence")
    def passes_no_evidence(d):
        c = json.load(open(os.path.join(d, H, "criteria.json"))); c[0]["passes"] = True
        json.dump(c, open(os.path.join(d, H, "criteria.json"), "w"))
    case("bad: passes true with no evidence", False, passes_no_evidence, "criteria_have_evidence")
    def passes_with_evidence(d):
        passes_no_evidence(d)
        e = os.path.join(d, H, "evidence", "t"); os.makedirs(e)
        cid = json.load(open(os.path.join(d, H, "criteria.json")))[0]["id"]
        open(os.path.join(e, cid + ".txt"), "w").write(cid + "\nbash tests/ci.sh\nexit code 0\n")
    case("good: passes true with evidence", True, passes_with_evidence, "criteria_have_evidence")
    def evidence_exit1(d):
        passes_with_evidence(d)
        cid = json.load(open(os.path.join(d, H, "criteria.json")))[0]["id"]
        open(glob.glob(os.path.join(d, H, "evidence", "t", "*.txt"))[0], "w").write(cid + "\nexit code 1\n")
    case("bad: evidence shows exit code 1", False, evidence_exit1, "criteria_have_evidence")
    def empty_verify(d):
        c = json.load(open(os.path.join(d, H, "criteria.json"))); c[0]["verify"] = ""
        json.dump(c, open(os.path.join(d, H, "criteria.json"), "w"))
    case("bad: empty verify", False, empty_verify, "criteria_have_evidence")
    case("bad: gate with no enforcer", False,
         lambda d: open(os.path.join(d, H, "GATES.md"), "a").write("| A new rule nobody checks |  |\n"), "gates_name_enforcers")
    case("bad: a progress line removed", False,
         lambda d: open(os.path.join(d, H, "PROGRESS.md"), "w").write("\n".join(prog.splitlines()[:-1]) + "\n"), "progress_append_only")
    case("good: a progress line added", True,
         lambda d: open(os.path.join(d, H, "PROGRESS.md"), "a").write("| 2027-01-02 | builder | x | y | yes |\n"), "progress_append_only")
    case("bad: lock without a commit", False,
         lambda d: open(os.path.join(d, H, "harness.lock"), "w").write("repo: x\nref: y\nprofile: z\n"), "harness_lock")
    case("bad: init.sh not executable", False, lambda d: os.chmod(os.path.join(d, "init.sh"), 0o644), "init_executable")
    case("bad: checker role missing", False, lambda d: os.remove(os.path.join(d, ".kilo", "agent", "checker.md")), "agents_and_roles")
    def verify_not_allowed(d):
        c = json.load(open(os.path.join(d, H, "criteria.json"))); c[0]["verify"] = "bash tools/not-on-the-list.sh"
        json.dump(c, open(os.path.join(d, H, "criteria.json"), "w"))
    case("bad: a verify command the checker may not run", False, verify_not_allowed, "checker_can_run_verify")
    case("good: every verify command is allowed", True, lambda d: None, "checker_can_run_verify")
    case("bad: design without a Search first section", False,
         lambda d: open(os.path.join(d, H, "SYSTEM-DESIGN.md"), "w").write("# design\n"), "design_has_search_first")
    case("bad: a story with no EARS line", False,
         lambda d: open(os.path.join(d, H, "stories", "X-01-bad.md"), "w").write("# X-01\n| X-01-TC01 | t | p |\n"), "stories_have_ears_and_tcs")
    case("bad: boundary with no refuses", False,
         lambda d: open(os.path.join(d, "catalog-info.yaml"), "w").write("owns:\n  - x\n"), "boundary_declared")
    case("bad: a limit that is text", False,
         lambda d: open(os.path.join(d, H, "limits.json"), "w").write('{"steps": "many", "tool_calls": 60, "minutes": 60, "spend_inr": 0, "same_call_twice": 2}'), "limits_are_numbers")
    case("bad: a ledger row with no undo", False,
         lambda d: open(os.path.join(d, H, "ledger.jsonl"), "a").write('{"ts": "t", "action": "a", "target": "x"}\n'), "ledger_rows_have_undo")
    case("good: design rules pass", True, lambda d: None, "boundary_declared")
    for n, e, g in results:
        print("%s %s (expected %s)" % ("PASS" if e == g else "FAIL", n, "pass" if e else "fail"))
    return 0 if all(e == g for _, e, g in results) else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    res = check(ROOT)
    for n, ok, why in res:
        print("%s %s%s" % ("PASS" if ok else "FAIL", n, (" - " + why) if why else ""))
    st = selftest() if "--no-selftest" not in sys.argv else 0
    return 0 if all(ok for _, ok, _ in res) and st == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
