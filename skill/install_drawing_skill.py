"""Copy drawing_skill.md and check_svg.py to where Codex and Hermes look for skills.

The drawing rules live in one file, drawing_skill.md, next to this script. Codex and Hermes each
need their own copy with their own header, and the checking script the rules tell them to run.
Run this again whenever drawing_skill.md or check_svg.py changes, so the copies never drift apart:

    python install_drawing_skill.py

A tool that is not installed on this computer is skipped. Start a new Codex or Hermes session
afterwards; a session that is already open keeps the rules it loaded when it started.
"""
import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("drawing_skill.md")
CHECKER = SOURCE.with_name("check_svg.py")
SKILL_NAME = "sun-drawing"

# Codex reads only `name` and `description` here. The description decides when the skill is picked,
# so it says what to draw, which words trigger it, and what belongs to the explain-page skill instead.
# It ends with how to read the file: on Windows Codex reads it with PowerShell's Get-Content, which
# turns the Chinese into nonsense unless UTF-8 is asked for, and Codex sees the description first.
# Sun also keeps a skill called `drawing` in Codex: an older copy of these rules plus his own
# flow-chart layouts and examples. The description says which of the two to use for what.
CODEX_HEADER = """\
---
name: sun-drawing
description: 用手寫 SVG 畫 Sun 喜歡的淺色插圖，包含 repo 首圖（banner）、README 與 wiki 的流程圖和說明圖、回答時附的單張圖。使用者說要畫首圖、補首圖、畫插圖、做 README 的圖、換圖、換風格，或點名「薄荷珊瑚」「暖色紙感」「北歐雪地」時使用。只負責單張 SVG 圖和它的風格；整頁 HTML 說明頁仍交給 explain-page。首圖和單張插圖的規則以這個技能為準（比 drawing 技能新）；要用系統位置圖、左右比較圖、深色技術流程這幾種流程圖版型時，改用 drawing 技能。讀這個技能檔一定要指定 UTF-8，例如 PowerShell 用 Get-Content -Raw -Encoding UTF8，否則中文規則會變成亂碼。
---
"""

# What Codex shows in its list of skills.
CODEX_LIST_ENTRY = """\
interface:
  display_name: "Sun Drawing"
  short_description: "照 Sun 喜歡的風格，手寫 SVG 首圖與 README 說明圖"
  default_prompt: "用 $sun-drawing 替這個專案畫一張首圖。"
"""

# Hermes shows at most 60 characters of the description in its list of skills.
HERMES_HEADER = """\
---
name: sun-drawing
description: 要畫首圖、README 說明圖或換插圖風格時，照 Sun 喜歡的樣子手寫 SVG。
version: 1.0.0
author: Sun
platforms: [windows, macos, linux]
metadata:
  hermes:
    tags: [svg, illustration, banner, readme, diagram]
---
"""

# The first line is plain English on purpose: it stays readable when the Chinese has been read wrongly.
# The last line gives the checking script's full path, so a tool can run it without looking for it.
COPY_NOTE = (
    "> ENCODING: this file is UTF-8 Chinese. If the text below looks garbled, read the file again as UTF-8 "
    "(PowerShell: `Get-Content -Raw -Encoding UTF8`) before you do anything else.\n>\n"
    "> 這份是複本。正本是 `%(source)s`。要改規則請改正本，再執行它旁邊的 `install_drawing_skill.py`。\n>\n"
    "> 檢查程式在這裡，每一張圖寫完都要跑（第 8 節第 6 步）：`python \"%(checker)s\" <圖檔>`\n\n")

# Only in the Codex copy. Codex runs commands in a sandbox where Edge cannot start. Told only to
# "try once", it still spent three to five minutes on other flags, other browsers and other converters
# (measured twice on 2026-12-03), so this says plainly that none of it works there.
CODEX_CANNOT_LOOK = (
    "> **在 Codex 裡，跳過第 8 節第 7 步（轉成 PNG 來看）。** Codex 的沙盒擋住 Edge，這已經實測過兩次："
    "換參數、換瀏覽器、找別的轉檔工具、自己寫程式轉，都不會成功，只會多花五分鐘。"
    "寫完 SVG 之後只做一件事：跑上面那支檢查程式，改到最後一行是 `PASS`。不要再自己一行一行對座標。"
    "然後直接交付，並說明「沒有實際看過圖」。\n\n")


def body_of(document):
    """The document without the header between its first two --- lines."""
    if not document.startswith("---\n"):
        return document
    header_end = document.index("\n---\n", 4) + len("\n---\n")
    return document[header_end:].lstrip("\n")


def codex_skills_folder():
    return Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills"


def hermes_skills_folder():
    if os.environ.get("HERMES_HOME"):
        return Path(os.environ["HERMES_HOME"]) / "skills"
    if os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "hermes" / "skills"
    return Path.home() / ".hermes" / "skills"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write(text)


def install(tool, skills_folder, skill_folder, files):
    """Write the files of one copy. Returns False when the tool is not on this computer."""
    if not skills_folder.is_dir():
        print("%s: skipped, there is no %s" % (tool, skills_folder))
        return False
    for name, text in files.items():
        write(skill_folder / name, text)
    print("%s: %s" % (tool, skill_folder))
    return True


def main():
    for needed in (SOURCE, CHECKER):
        if not needed.is_file():
            print("Cannot find %s" % needed)
            return 1
    body = body_of(SOURCE.read_text(encoding="utf-8"))
    checker = CHECKER.read_text(encoding="utf-8")

    def files_for(skill_folder, header, only_this_tool=""):
        note = COPY_NOTE % {"source": SOURCE, "checker": skill_folder / "scripts" / "check_svg.py"}
        return {"SKILL.md": header + "\n" + note + only_this_tool + body, "scripts/check_svg.py": checker}

    codex = codex_skills_folder() / SKILL_NAME
    hermes = hermes_skills_folder() / "creative" / SKILL_NAME
    installed = [
        install("Codex", codex_skills_folder(), codex,
                dict(files_for(codex, CODEX_HEADER, CODEX_CANNOT_LOOK), **{"agents/openai.yaml": CODEX_LIST_ENTRY})),
        install("Hermes", hermes_skills_folder(), hermes, files_for(hermes, HERMES_HEADER)),
    ]
    if not any(installed):
        print("Nothing was installed.")
        return 1
    print("Done. Start a new session in each tool so it loads the new rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
