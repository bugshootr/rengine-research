"""Conversatia din jurnalul sesiunii in Markdown: mesajele, raspunsurile si o linie pe actiune.
Fara rezultatele uneltelor si fara rationamentul intern; adresele de e-mail se scot."""
import datetime as dt
import json
import re

SRC = r"C:\Users\DailyUser\.claude\projects\C--Users-DailyUser-Documents-Codex\ad442d07-0e67-464e-8e61-8e76cb67986d.jsonl"
OUT = r"C:\Users\DailyUser\Documents\Codex\conversation-2026-12-12.md"
EMAIL = re.compile(r"[\w.+-]+@(?!example\.|anthropic\.)[\w-]+(\.[\w-]+)+")
KEEP_MAIL = ("contact@marginalia-search.com",)
SKIP = ("<system-reminder", "<task-notification", "<local-command", "<command-name", "<side-sessions-event",
        "<ci-monitor-event", "This session is being continued", "Caveat:")


def clean(t):
    t = re.sub(r"<system-reminder>.*?</system-reminder>", "", t, flags=re.S)
    t = re.sub(r"</?pasted_content[^>]*>", "", t)
    return EMAIL.sub(lambda m: m.group(0) if m.group(0) in KEEP_MAIL else "[email removed]", t).strip()


def tool_line(b):
    name, inp = b.get("name", "?"), b.get("input") or {}
    if name.endswith("update_plan"):
        return None
    what = inp.get("description") or inp.get("query") or inp.get("file_path") or inp.get("url") or ""
    return f"- `{name}` {clean(str(what))[:140]}".rstrip()


def when(ts):
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone() if ts else None


items, seen, asked = [], set(), {}
for line in open(SRC, encoding="utf-8"):
    d = json.loads(line)
    if d.get("isSidechain") or d.get("isMeta") or d.get("isCompactSummary") or d.get("uuid") in seen:
        continue
    seen.add(d.get("uuid"))
    att, ts = d.get("attachment") or {}, d.get("timestamp")
    c = (d.get("message") or {}).get("content")
    texts = []
    if d.get("type") == "attachment" and att.get("type") == "queued_command" and att.get("humanTurn"):
        p = att.get("prompt")
        texts = [("user", p if isinstance(p, str) else
                  "\n".join(x.get("text", "") for x in p if isinstance(x, dict)))]
    elif d.get("type") == "user":
        blocks = [{"type": "text", "text": c}] if isinstance(c, str) else c or []
        if d.get("toolUseResult") is None and not any(b.get("type") == "tool_result" for b in blocks):
            texts = [("user", b["text"]) for b in blocks if b.get("type") == "text"]
    elif d.get("type") == "assistant":
        for b in c or []:
            if b.get("type") == "text":
                texts.append(("assistant", b["text"]))
            elif b.get("type") == "tool_use" and (l := tool_line(b)):
                texts.append(("tool", l))
    for role, t in texts:
        if role == "user":
            if t.lstrip().startswith(SKIP):
                continue
            t = clean(t)
            now = when(ts).timestamp()
            if not t or now - asked.get(t[:200], -1e9) < 900:      # acelasi mesaj inregistrat de doua ori
                continue
            asked[t[:200]] = now
        elif role == "assistant":
            t = clean(t)
        if t:
            items.append((ts, role, t))

out = ["# Conversation: research engine (rengine v2)", "",
       f"Exported {dt.datetime.now():%Y-%m-%d %H:%M} from the session log. Every message from the user and "
       "every reply, plus a one-line list of the actions taken. Tool output and internal reasoning are left "
       "out; email addresses are removed.", ""]
day = prev = None
for ts, role, t in items:
    w = when(ts)
    if w and w.date() != day:
        day, prev = w.date(), None
        out += [f"## {day:%d %B %Y}", ""]
    stamp = f"{w:%H:%M}" if w else ""
    if role == "user":
        out += [f"### You · {stamp}", "", t, ""]
    elif role == "assistant":
        if prev in (None, "user"):
            out += [f"### Claude · {stamp}", ""]
        out += [t, ""]
    else:
        if prev == "tool":
            out.pop()
        out += [t, ""]
    prev = role
open(OUT, "w", encoding="utf-8").write("\n".join(out))
print({r: sum(x[1] == r for x in items) for r in ("user", "assistant", "tool")})
