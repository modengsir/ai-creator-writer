#!/usr/bin/env python3
"""Deterministic article & SVG OCR linter inspired by @poteto's Poteto Pyramid
(Encode Lessons in Structure: catch compliance, AI slop, formatting, and broken
image links in code instead of relying solely on prompt reminders).

Zero third-party Python dependencies.

Usage:
    python3 scripts/lint_article.py path/to/article.md
    python3 scripts/lint_article.py path/to/article_dir/ --platform x-ads
    python3 scripts/lint_article.py path/to/article.md --platform xhs
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

# --- Rule banks ---

X_ADS_INCOME_CLAIMS = [
    "赚钱很简单", "闭眼捡钱", "躺赚", "稳赚不赔", "稳赚钱", "月入过万",
    "三天月入", "有手就行捡钱", "保本", "暴富", "包赚", "科学保证100%必爆",
    "100%必爆", "百分百必爆",
]

X_ADS_SENSITIVE_TERMS = [
    "软色情", "擦边", "性感换装", "校园霸凌", "儿童成人化", "畸形恋爱",
    "血淋淋", "扇耳光", "赌博式", "彩票局", "白嫖", "破解版", "越狱教程",
    "5折代充", "五折代充", "绕过订阅", "无审查模型",
]

AD_LAW_EXTREME_TERMS = [
    "国家级", "全网第一", "全网最强", "史上最强", "绝对第一", "100%有效",
    "100%成功", "零风险", "包教会", "全网唯一",
]

CN_OFFPLATFORM_LEAK_TERMS = [
    "加V", "加v", "加微信", "微信号", "扫码进群", "私信发你", "后台私信",
    "wx:", "WeChat:", "二维码",
]

UNSLOP_AI_CLICHES = [
    "在当今", "综上所述", "总而言之", "不仅如此", "值得注意的是", "毋庸置疑",
    "从第一性原理来看", "本质上而言", "底层逻辑是", "范式转移", "降维打击",
    "赋能", "抓手", "生态位", "业内专家认为", "很多研究表明",
]

ABSTRACT_METAPHOR_NOUNS_EN = [
    "substrate", "paradigm", "north star", "ratchet", "scaffolding",
]


def strip_code_blocks(text: str) -> list[tuple[int, str]]:
    """Return (1-based line_no, line) excluding fenced code blocks."""
    out: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((idx, line))
    return out


def extract_svg_text(svg_path: pathlib.Path) -> str:
    raw = svg_path.read_text(encoding="utf-8", errors="ignore")
    chunks = re.findall(r"<text[^>]*>(.*?)</text>", raw, flags=re.S)
    clean = [re.sub(r"<[^>]+>", "", c).strip() for c in chunks]
    return " ".join(clean)


def lint_markdown(md_path: pathlib.Path, platform: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    raw = md_path.read_text(encoding="utf-8")
    lines = strip_code_blocks(raw)

    # 1. X Ads / Deceptive income claims (always error on x / x-ads / all)
    for lineno, line in lines:
        for term in X_ADS_INCOME_CLAIMS:
            if term in line:
                errors.append(f"[COMPLIANCE:收益承诺] L{lineno}: 命中禁用词「{term}」")

        for term in X_ADS_SENSITIVE_TERMS:
            if term in line:
                sev = errors if platform in ("x-ads", "all") else warnings
                sev.append(f"[COMPLIANCE:敏感/灰产词] L{lineno}: 命中高危词「{term}」")

        for term in AD_LAW_EXTREME_TERMS:
            if term in line:
                sev = errors if platform in ("wechat", "xhs", "all") else warnings
                sev.append(f"[COMPLIANCE:广告法极限词] L{lineno}: 命中极限词「{term}」")

        if platform in ("xhs", "all"):
            for term in CN_OFFPLATFORM_LEAK_TERMS:
                if term in line:
                    sev = errors if platform == "xhs" else warnings
                    sev.append(f"[PLATFORM:国内硬导流风险] L{lineno}: 小红书/抖音/视频号慎用「{term}」")

        # 2. Unslop AI clichés
        for term in UNSLOP_AI_CLICHES:
            if term in line:
                warnings.append(f"[UNSLOP:AI味/装腔词] L{lineno}: 建议删改「{term}」")

        low = line.lower()
        for word in ABSTRACT_METAPHOR_NOUNS_EN:
            if re.search(rf"\b{re.escape(word)}\b", low):
                warnings.append(f"[UNSLOP:抽象隐喻词] L{lineno}: 建议用具体词替换「{word}」")

        # 3. X Articles native Markdown table check
        if platform in ("x", "x-ads", "all") and re.match(r"^\s*\|?\s*:?-{3,}:?\s*\|", line):
            errors.append(f"[FORMAT:X长文禁原生表格] L{lineno}: 检测到 Markdown 表格分隔符，请改为列表或配图")

        # 4. Mobile wall-of-text check (single paragraph > 180 CJK chars)
        cjk_len = len(re.findall(r"[\u4e00-\u9fff]", line))
        if cjk_len > 180 and not line.lstrip().startswith(">"):
            warnings.append(f"[FORMAT:文字墙预警] L{lineno}: 单段长达 {cjk_len} 字，建议按 1–2 句拆行")

        # 5. Engagement bait check
        if re.search(r"(收藏|点赞|转发).{0,6}(破|满|达).{0,6}(解锁|发|送)", line):
            errors.append(f"[COMPLIANCE:诱导互动] L{lineno}: 检测到“收藏/转发解锁”诱导互动，易触发 X Ads 拒审")

    # 6. Global density checks (pstack unslop + narrative engineering)
    plain_body = "\n".join(l for _, l in lines)
    not_but_count = len(re.findall(r"不是[^，。\n]{1,20}[，,]而是", plain_body))
    if not_but_count >= 4:
        warnings.append(f"[UNSLOP:句式重复] 全文出现 {not_but_count} 次「不是…而是…」，建议保留 ≤2 处")

    em_dash_count = plain_body.count("——")
    if em_dash_count >= 12:
        warnings.append(f"[UNSLOP:破折号过密] 全文出现 {em_dash_count} 次「——」，建议改用逗号或句号")

    ranhou_count = len(re.findall(r"(?:^|[。！？\n])\s*然后", plain_body))
    if ranhou_count >= 4:
        warnings.append(f"[NARRATIVE:流水账预警] 出现 {ranhou_count} 次句首「然后」，建议改用「但是 / 所以」因果衔接")

    # 7. Broken local relative image check
    for lineno, line in lines:
        for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", line):
            img_ref = m.group(1).strip()
            if img_ref.startswith(("http://", "https://", "data:")):
                continue
            target = (md_path.parent / img_ref).resolve()
            if not target.exists():
                errors.append(f"[ASSET:本地图片断链] L{lineno}: 找不到图片「{img_ref}」")

    return errors, warnings


def lint_svg_ocr(svg_path: pathlib.Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    txt = extract_svg_text(svg_path)
    for term in X_ADS_INCOME_CLAIMS:
        if term in txt:
            errors.append(f"[SVG-OCR:收益承诺] {svg_path.name}: 图内命中禁用词「{term}」")
    for term in X_ADS_SENSITIVE_TERMS:
        if term in txt:
            errors.append(f"[SVG-OCR:敏感词] {svg_path.name}: 图内命中敏感词「{term}」")
    chars = len(re.findall(r"[\u4e00-\u9fff0-9A-Za-z]", txt))
    if chars > 90:
        warnings.append(f"[SVG-DENSITY] {svg_path.name}: 图内共 {chars} 字（建议 20–65 字，保持高留白）")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic compliance, unslop, format & image-link linter for ai-creator-writer."
    )
    parser.add_argument("target", help="Markdown file or article directory to lint")
    parser.add_argument(
        "--platform",
        choices=["x", "x-ads", "wechat", "xhs", "all"],
        default="x-ads",
        help="Target compliance profile (default: x-ads)",
    )
    args = parser.parse_args()

    src = pathlib.Path(args.target)
    if not src.exists():
        print(f"Error: path not found: {src}", file=sys.stderr)
        return 2

    md_files = [src] if src.is_file() else sorted(src.glob("*.md"))
    svg_files = sorted(src.rglob("*.svg")) if src.is_dir() else sorted(src.parent.rglob("*.svg"))

    if not md_files:
        print(f"No .md files found at {src}", file=sys.stderr)
        return 2

    total_errors = 0
    total_warnings = 0

    for md in md_files:
        errs, warns = lint_markdown(md, args.platform)
        total_errors += len(errs)
        total_warnings += len(warns)
        print(f"=== LINT {md.name} (profile={args.platform}) ===")
        for e in errs:
            print(f"  [ERROR] {e}")
        for w in warns:
            print(f"  [WARN]  {w}")
        if not errs and not warns:
            print("  [PASS]  零错误、零警告")

    for svg in svg_files:
        errs, warns = lint_svg_ocr(svg)
        total_errors += len(errs)
        total_warnings += len(warns)
        for e in errs:
            print(f"  [ERROR] {e}")
        for w in warns:
            print(f"  [WARN]  {w}")

    print(f"\nSummary: {total_errors} error(s), {total_warnings} warning(s).")
    return 1 if total_errors > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
