# token-kit

뚜루 Token Kit(00 UI Kit)의 토큰 규칙서(Token Docs)를 보관하는 저장소입니다.
사람과 AI가 같은 규칙으로 피그마 변수(토큰)를 만들고, 이름 짓고, 화면에 연결하도록 합니다.

## 파일

| 파일 | 내용 | 누가 보나 |
|---|---|---|
| `AGENTS.md` | 변수(토큰) 규칙. `token-docs/docs.json`에서 자동으로 만든다 | AI |
| `figma-variables.md` | 피그마 파일에 실제로 등록된 변수 목록(이름·값·Scope·설명). 피그마에서 뽑아 만든다 | AI · 사람 |
| `doc-guide.md` | 키트 문서를 쓰고 고치는 규칙. `doc-guide/docs.json`에서 자동으로 만든다 | AI |
| `token-docs/` | Token Docs 원본(`docs.json`)과 화면(`index.html`) | 사람 · AI |
| `doc-guide/` | Doc Guide 원본(`docs.json`)과 화면(`index.html`) | 사람 · AI |
| `tools/build-agents.py` | `AGENTS.md`, `doc-guide.md`를 다시 만드는 도구 | Claude |

## 고치는 순서

1. Claude에게 "token-kit 저장소의 token-docs(또는 doc-guide) 업데이트하자"라고 말한다.
2. Claude가 아티팩트(Token Docs 또는 Doc Guide)에 띄우고, 함께 보며 고친다.
3. 확정되면 Claude가 `AGENTS.md` · `doc-guide.md`를 다시 만들고, 승인 후 저장소에 저장한다.

## 다른 AI에게 시킬 때

"작업 전에 token-kit 저장소의 AGENTS.md(규칙)와 figma-variables.md(실제 변수 목록)를 읽고, 그 규칙대로 작업해"라고 지시한다.

## 관련 링크

- 피그마: 00 UI Kit v0.1 https://www.figma.com/design/WzizonLf0iiRRbBYNOVk8n
- 아티팩트: Token Docs https://claude.ai/artifact/BL36JJZumdtovKWcAiET83
- 아티팩트: Doc Guide https://claude.ai/artifact/7fgKJyn5F5FTcnKYgWUdoa
