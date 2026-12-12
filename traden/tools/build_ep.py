#!/usr/bin/env python3
"""Build an episode markdown file from traden/src/epNN.txt.

Usage: python3 traden/tools/build_ep.py traden/src/ep02.txt [more files...]

Source format (blocks start with '#NAME'):
  #META      key: value lines (part, num, title, sub, cast, situation, goal, phon, culture)
  #TURNS     '## section title' lines and 'SPEAKER|Norwegian|Korean' lines (exactly 130 turns)
  #WORDS     'norwegian|korean|key'  (key = substring of a Norwegian turn, used to cite the turn)
  #GRAMMAR   free markdown; '{T:substring}' is replaced by the turn number
  #EXPR      'norwegian|korean|use|key'
  #PRACTICE  free markdown ({T:...} allowed)
  #NEXT      one line
"""
import re, sys, os

TURNS_REQUIRED = 130


def parse(path):
    blocks, cur = {}, None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        m = re.match(r"^#([A-Z]+)\s*$", line)
        if m:
            cur = m.group(1)
            blocks[cur] = []
            continue
        if cur is not None:
            blocks[cur].append(line)
    return blocks


def build(path):
    b = parse(path)
    meta = {}
    for l in b["META"]:
        if ":" in l:
            k, v = l.split(":", 1)
            meta[k.strip()] = v.strip()
    turns, sections = [], []
    for l in b["TURNS"]:
        if not l.strip():
            continue
        if l.startswith("## "):
            sections.append((len(turns) + 1, l[3:].strip()))
            continue
        parts = l.split("|")
        if len(parts) != 3:
            raise SystemExit(f"{path}: bad turn line: {l}")
        turns.append(tuple(p.strip() for p in parts))
    if len(turns) != TURNS_REQUIRED:
        raise SystemExit(f"{path}: {len(turns)} turns (need {TURNS_REQUIRED})")

    def find(sub):
        for i, (_, no, _) in enumerate(turns, 1):
            if sub in no:
                return i
        raise SystemExit(f"{path}: key not found in turns: {sub!r}")

    def sub_t(text):
        return re.sub(r"\{T:([^}]+)\}", lambda m: str(find(m.group(1))), text)

    out = []
    out.append(f"# {meta['part']} {meta['num']}화 · {meta['title']}\n")
    out.append(f"- **분량**: 130턴 · **표기**: 노르웨이어 문장 아래 한국어 번역 · **분석**: 화 끝에 주요 단어 / 문법 / 꼭 내 것으로 만들 표현")
    out.append(f"- **등장인물**: {meta['cast']}")
    out.append(f"- **상황**: {meta['situation']}\n")
    out.append("## 이번 화 목표\n")
    out.append(f"**핵심 문법**: {meta['goal']}")
    out.append(f"**발음·억양 포인트**: {meta['phon']}")
    out.append(f"**문화 한마디**: {sub_t(meta['culture'])}\n")
    out.append("---\n")
    bounds = [s[0] for s in sections] + [len(turns) + 1]
    for idx, (pos, title) in enumerate(sections):
        out.append(f"\n## {title} ({pos}–{bounds[idx + 1] - 1})\n")
        for i in range(pos, bounds[idx + 1]):
            sp, no, ko = turns[i - 1]
            out.append(f"{i}. **{sp}**: {no}  \n   {ko}")
    # words
    words = [l for l in b.get("WORDS", []) if l.strip()]
    out.append(f"\n---\n\n## 분석 ① 주요 단어 ({len(words)}개)\n")
    out.append("| 노르웨이어 | 한국어 | 이 화의 문장 (턴) |\n|---|---|---|")
    for l in words:
        no, ko, key = [p.strip() for p in l.split("|")]
        n = find(key)
        out.append(f"| **{no}** | {ko} | `{turns[n - 1][1]}` ({n}) |")
    # grammar
    out.append("\n## 분석 ② 문법\n")
    out.append(sub_t("\n".join(b["GRAMMAR"]).strip()))
    # expressions
    ex = [l for l in b.get("EXPR", []) if l.strip()]
    out.append(f"\n## 분석 ③ 꼭 내 것으로 만들어야 하는 표현 ({len(ex)}개)\n")
    out.append("| # | 표현 | 한국어 | 쓰임 (턴) |\n|---|---|---|---|")
    for i, l in enumerate(ex, 1):
        no, ko, use, key = [p.strip() for p in l.split("|")]
        out.append(f"| {i} | **{no}** | {ko} | {use} ({find(key)}) |")
    if "PRACTICE" in b:
        out.append("\n" + sub_t("\n".join(b["PRACTICE"]).strip()))
    out.append(f"\n---\n\n**다음 화 예고**: {' '.join(b['NEXT']).strip()}\n")
    return meta, "\n".join(out)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        meta, md = build(p)
        part = int(re.search(r"\d+", meta["part"]).group())
        num = int(meta["num"])
        dest_dir = os.path.join(os.path.dirname(os.path.dirname(p)), f"del{part}")
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, f"ep{(part-1)*15+num:03d}.md")
        open(dest, "w", encoding="utf-8").write(md)
        print("wrote", dest)
