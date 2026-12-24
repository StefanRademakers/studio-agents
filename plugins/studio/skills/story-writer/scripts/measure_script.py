#!/usr/bin/env python3
"""Measure a screenplay in Fountain the way the writer lenses were measured.

Usage:  python measure_script.py script.fountain [--json] [--by-character]

Reads Fountain as Scriptnux exports it (query "export"). Prints scene, dialogue and action measures
that can be set beside the `Measured parameters` block of a lens in references/writer_styles/.
Page counts come from Scriptnux ("script", "scenes"); this script counts words, which also works
without Scriptnux. Standard library only.
"""
import json
import re
import statistics
import sys

HEADING = re.compile(r"^(INT\.|EXT\.|EST\.|INT\./EXT\.|INT/EXT|I/E)[ .]", re.I)
CUE = re.compile(r"^@?[A-Z0-9ÀÂÄÉÈÊËÏÎÔÖÛÜÇŚŁŻŹĆŃÓĘĄ' .\-]+(\s*\([^)]*\))*\s*\^?$")
TRANSITION = re.compile(r"^(FADE IN:|FADE OUT\.?|CUT TO:|.* TO:)$")
WORD = re.compile(r"[\w'’-]+", re.U)


def words(text):
    return len(WORD.findall(text))


def blocks_of(text):
    text = re.sub(r"\[\[.*?\]\]", "", text, flags=re.S)  # notes
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)  # boneyard
    raw = [b.strip("\n") for b in re.split(r"\n\s*\n", text.replace("\r\n", "\n"))]
    return [b for b in raw if b.strip()]


def parse(text):
    scenes, current = [], None
    blocks = blocks_of(text)
    if blocks and re.match(r"^[A-Za-z ]+:", blocks[0]) and "Title" in blocks[0]:
        blocks = blocks[1:]  # title page
    for block in blocks:
        lines = [l.rstrip() for l in block.split("\n")]
        first = lines[0].strip()
        if TRANSITION.match(first) and len(lines) == 1:
            continue
        if current is None and not (HEADING.match(first) or first.startswith(".")):
            current = {"heading": "(before the first heading)", "items": []}  # narration over black
            scenes.append(current)
        if HEADING.match(first) or (first.startswith(".") and not first.startswith("..")):
            current = {"heading": first.lstrip("."), "items": []}
            scenes.append(current)
            continue
        if first.startswith(("=", "#", ">", "~")) or first == "===":
            continue
        if len(lines) > 1 and CUE.match(first) and not first.endswith(":") and first.upper() == first:
            name = re.sub(r"\s*\(.*?\)", "", first.lstrip("@")).rstrip(" ^").strip()
            speech, parens = [], 0
            for l in lines[1:]:
                s = l.strip()
                if s.startswith("(") and s.endswith(")"):
                    parens += 1
                else:
                    speech.append(s)
            current["items"].append({"kind": "dialogue", "who": name, "text": " ".join(speech), "parens": parens})
        else:
            current["items"].append({"kind": "action", "text": " ".join(l.strip() for l in lines)})
    return scenes


def share(part, whole):
    return round(part / whole, 3) if whole else 0.0


def measure(scenes):
    dlg = [i for s in scenes for i in s["items"] if i["kind"] == "dialogue"]
    act = [i for s in scenes for i in s["items"] if i["kind"] == "action"]
    dw = [words(i["text"]) for i in dlg]
    aw = [words(i["text"]) for i in act]
    dialogue_words, action_words = sum(dw), sum(aw)
    scene_words = [sum(words(i["text"]) for i in s["items"]) for s in scenes]
    dash = sum(i["text"].count("--") + i["text"].count("—") for i in dlg)
    ell = sum(i["text"].count("...") + i["text"].count("…") for i in dlg)
    colon = sum(1 for i in act if re.match(r"^[^.!?]{1,60}:\s", i["text"]))
    opens_on_dialogue = sum(1 for s in scenes if s["items"] and s["items"][0]["kind"] == "dialogue")
    return {
        "scenes": len(scenes),
        "scene_words": {"mean": round(statistics.mean(scene_words), 1) if scene_words else 0,
                        "median": statistics.median(scene_words) if scene_words else 0,
                        "longest": max(scene_words) if scene_words else 0},
        "dialogue_share_of_words": share(dialogue_words, dialogue_words + action_words),
        "dialogue_blocks": len(dw),
        "words_per_block": {"mean": round(statistics.mean(dw), 1) if dw else 0,
                            "median": statistics.median(dw) if dw else 0},
        "blocks_under_6_words": share(sum(1 for w in dw if w < 6), len(dw)),
        "speeches_over_50_words": sum(1 for w in dw if w > 50),
        "speeches_over_60_words": sum(1 for w in dw if w > 60),
        "longest_speech_words": max(dw) if dw else 0,
        "speaking_parts": len({i["who"] for i in dlg}),
        "words_per_action_paragraph": {"mean": round(statistics.mean(aw), 1) if aw else 0,
                                       "median": statistics.median(aw) if aw else 0},
        "action_paragraphs_6_words_or_less": share(sum(1 for w in aw if w <= 6), len(aw)),
        "action_colon_leadins": share(colon, len(aw)),
        "parentheticals": sum(i["parens"] for i in dlg),
        "double_dash_per_100_blocks": round(100 * dash / len(dw), 1) if dw else 0,
        "ellipsis_per_1000_dialogue_words": round(1000 * ell / dialogue_words, 1) if dialogue_words else 0,
        "scenes_open_on_dialogue": share(opens_on_dialogue, len(scenes)),
    }


def by_character(scenes):
    out = {}
    for n, s in enumerate(scenes):
        for i in s["items"]:
            if i["kind"] != "dialogue":
                continue
            c = out.setdefault(i["who"], {"blocks": 0, "words": 0, "scenes": set(), "longest": 0})
            w = words(i["text"])
            c["blocks"] += 1
            c["words"] += w
            c["longest"] = max(c["longest"], w)
            c["scenes"].add(n)
    return {k: {"blocks": v["blocks"], "words": v["words"], "words_per_block": round(v["words"] / v["blocks"], 1),
                "longest": v["longest"], "scenes": len(v["scenes"])}
            for k, v in sorted(out.items(), key=lambda kv: -kv[1]["words"])}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8", errors="replace") as f:
        scenes = parse(f.read())
    result = measure(scenes)
    if "--by-character" in argv:
        result["by_character"] = by_character(scenes)
    if "--json" in argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for k, v in result.items():
            print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
