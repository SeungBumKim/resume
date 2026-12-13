# 김승범 이력서 / 경력기술서

Senior Embedded Audio / DSP SDK Integration Engineer 포지션 중심으로 정리한 이력서와 경력기술서입니다.

- Resume: https://seungbumkim.github.io/resume/
- Career Document: https://seungbumkim.github.io/resume/career.html

## 파일 구조
- `index.html`: 제출용 이력서
- `career.html`: 상세 경력기술서
- `resume-summary.md`, `resume-summary.txt`: 리멤버 입력용 경력 요약
- `career-summary.md`, `career-summary.txt`: 프로젝트별 경력기술서 요약
- `self-introduction.md`: 자기소개 요약
- `styles.css`: 공통 스타일(화면/인쇄)
- `aosp-framework-resume.html`: AOSP Framework·임베디드 플랫폼 공고 지원용 이력서
- `aosp-framework-fit.md`: 공고 요건별 적합도와 제출 전 확인 사항

## 사용 방법
- 웹 확인: `open index.html`, `open career.html`
- PDF 저장: 각 페이지 우측 상단의 `PDF 저장 / 인쇄` 버튼을 누르고 출력 대상을 PDF로 선택 (`Cmd+P`도 가능)
- 경력 요약 갱신: HTML을 수정한 후 `python3 scripts/generate_resume_summary.py`를 실행하면 Markdown과 TXT 요약본이 함께 갱신됩니다.
