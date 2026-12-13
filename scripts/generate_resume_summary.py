#!/usr/bin/env python3
"""Generate Markdown and plain text career summaries from the HTML documents."""
import html
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def clean(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def fields(document: str, pattern: str) -> list[str]:
    return [clean(fragment) for fragment in re.findall(pattern, document, re.S)]


def required(document: str, pattern: str) -> str:
    values = fields(document, pattern)
    if len(values) != 1:
        raise ValueError(f"Expected one match for {pattern}, found {len(values)}")
    return values[0]


def section(document: str, heading: str) -> str:
    match = re.search(rf"<h2>{re.escape(heading)}</h2>(.*?)</section>", document, re.S)
    if not match:
        raise ValueError(f"Missing section: {heading}")
    return match[1]


def bullets(lines: list[str]) -> str:
    return "\n".join(f"- {line}" for line in lines)


def save(name: str, blocks: list[str]) -> None:
    markdown = "\n\n".join(blocks) + "\n"
    plain = re.sub(r"^#{1,6} ", "", markdown, flags=re.M)
    for extension, content in (("md", markdown), ("txt", plain)):
        (ROOT / f"{name}.{extension}").write_text(content, encoding="utf-8")


def main() -> None:
    resume = (ROOT / "index.html").read_text(encoding="utf-8")
    career = (ROOT / "career.html").read_text(encoding="utf-8")
    intro = [
        required(resume, r'<p class="position">(.*?)</p>'),
        required(resume, r'<p class="contact">서울 \| (경력 [^|]+) \|'),
    ]
    overview = fields(section(career, "경력 개요"), r"<p>(.*?)</p>")
    skills = bullets(fields(section(career, "기술 스택"), r"<li>(.*?)</li>"))
    short = ["# 리멤버 입력용 경력 요약", "## 프로필", *intro, *overview, "## 주요 기술", skills, "## 회사별 경력"]

    for article in re.findall(r'<article class="job">(.*?)</article>', section(resume, "경력 사항"), re.S):
        company = required(article, r"<h3>(.*?)</h3>")
        period = required(article, r"<span>(.*?)</span>")
        role = required(article, r'<p class="job-role">(.*?)</p>')
        short += [f"### {company} ({period})", role, bullets(fields(article, r"<li>(.*?)</li>"))]

    # Keep the detailed version available for career fields with more room.
    projects = []
    for article in re.findall(r'<article class="detail-block">(.*?)</article>', section(career, "프로젝트 상세"), re.S):
        title = required(article, r"<h3>(.*?)</h3>")
        company_period = required(article, r"<p><strong>회사/기간</strong>:\s*(.*?)</p>")
        outcome = required(article, r'<p class="role-meta">(.*?)</p>')
        projects += [f"### {title}", f"{company_period}\n{outcome}", bullets(fields(article, r"<li>(.*?)</li>"))]
    if not projects:
        raise ValueError("No career projects found")
    save("resume-summary", short + ["## 프로젝트 상세", *projects])
    save("career-summary", ["# 경력기술서 요약", *intro, "## 경력 개요", *overview, "## 프로젝트 상세", *projects, "## 기술 스택", skills])


if __name__ == "__main__":
    main()
