import argparse
import datetime
import glob
import json
import os
import re
import statistics

ITALIAN = set("il lo la gli le che non per è una un sono con del della dei delle questo questa come anche ma se più già perché quando dove cosa ho hai ha abbiamo fatto fare può puoi sul sulla nel nella al alla da di ci si mi ti ne".split())
ENGLISH = set("the and is to of that this it for with not are you be was have has on in what how can should does do will would from an".split())
SKILL_MARKER = "Write for a reader who skims"


def language(text):
    text = re.sub(r"\x60\x60\x60.*?\x60\x60\x60", " ", text, flags=re.S)
    text = re.sub(r"\x60[^\x60]*\x60", " ", text)
    text = re.sub(r"<pasted_content.*?</pasted_content>", " ", text, flags=re.S)
    words = re.findall(r"[a-zàèéìòù']+", text.lower())
    italian = sum(word in ITALIAN for word in words)
    english = sum(word in ENGLISH for word in words)
    if italian + english < 3:
        return "?"
    share = italian / (italian + english)
    return "it" if share > 0.65 else "en" if share < 0.35 else "mix"


def typed_user_text(entry):
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        text = content
    elif isinstance(content, list):
        if any(isinstance(block, dict) and block.get("type") == "tool_result" for block in content):
            return None
        text = "\n".join(block.get("text", "") for block in content if isinstance(block, dict) and block.get("type") == "text")
    else:
        return None
    is_generated = entry.get("isMeta") or entry.get("isCompactSummary") or text.startswith("<") or "automatic prompt from a plugin" in text[:300]
    return None if is_generated or not text.strip() else text


def session_turns(path):
    turns, current, skill_loaded = [], None, False
    with open(path, encoding="utf-8", errors="replace") as lines:
        for line in lines:
            skill_loaded = skill_loaded or SKILL_MARKER in line
            if '"type":"user"' not in line and '"type":"assistant"' not in line:
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if entry.get("isSidechain"):
                continue
            if entry.get("type") == "user":
                text = typed_user_text(entry)
                if text:
                    current = {"user": text, "texts": [], "skill_loaded": skill_loaded}
                    turns.append(current)
            elif current is not None:
                for block in (entry.get("message") or {}).get("content") or []:
                    if isinstance(block, dict) and block.get("type") == "text" and block.get("text", "").strip():
                        current["texts"].append(block["text"])
    return [turn for turn in turns if turn["texts"]]


def word_stats(counts):
    if not counts:
        return {"turns": 0}
    ordered = sorted(counts)
    return {"turns": len(ordered), "median": statistics.median(ordered), "p90": ordered[int(len(ordered) * 0.9)]}


def summarize(rows):
    italian = [row for row in rows if row["user_language"] == "it"]
    return {
        "final_reply_words": word_stats([row["final_words"] for row in rows]),
        "italian_messages": len(italian),
        "italian_messages_with_english_reply": sum(row["reply_language"] in ("en", "mix") for row in italian),
    }


def main():
    parser = argparse.ArgumentParser(description="Measure reply length and reply language in local Claude Code sessions.")
    parser.add_argument("--since", required=True, help="first modification date to include, as YYYY-MM-DD")
    parser.add_argument("--projects", default=os.path.expanduser("~/.claude/projects"))
    args = parser.parse_args()
    since = datetime.datetime.fromisoformat(args.since).timestamp()
    rows = []
    for path in glob.glob(os.path.join(args.projects, "*", "*.jsonl")):
        if os.path.getmtime(path) < since:
            continue
        session = os.path.basename(path)[:8]
        for turn in session_turns(path):
            final = turn["texts"][-1]
            rows.append({
                "session": session,
                "skill_loaded": turn["skill_loaded"],
                "user_language": language(turn["user"]),
                "reply_language": language(final),
                "final_words": len(final.split()),
            })
    drift = {}
    for row in rows:
        if row["user_language"] == "it" and row["reply_language"] in ("en", "mix"):
            drift[row["session"]] = drift.get(row["session"], 0) + 1
    print(json.dumps({
        "sessions": len({row["session"] for row in rows}),
        "all": summarize(rows),
        "skill_loaded": summarize([row for row in rows if row["skill_loaded"]]),
        "skill_not_loaded": summarize([row for row in rows if not row["skill_loaded"]]),
        "italian_to_english_by_session": drift,
    }, indent=2))


if __name__ == "__main__":
    main()
