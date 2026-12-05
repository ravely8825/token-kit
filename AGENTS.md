# 00 UI Kit Token Docs (v0.1)

> 이 파일은 `token-docs/docs.json`에서 자동으로 만든다. 직접 고치지 말고 그 파일을 고친 뒤 다시 만든다.

## AI 작업 지침

- 피그마 변수(토큰)를 만들거나, 이름을 짓거나, 화면에 연결할 때는 이 문서의 규칙을 따른다.
- 상태가 **확정**인 규칙만 그대로 따른다. **제안 · 미정 · 예정 · 쓰지 않음**은 `overview › Item status` 표의 'AI 행동' 칸을 따른다.
- **쓰지 않음** 단어는 이름에 쓰지 않고 '대신 쓰는 말'을 쓴다.
- 확정 규칙끼리 부딪히면 부딪히는 위치와 대안을 보여 주고 멈춘다 (사람에게 확인한다). `doc-guide.md › Sort order`는 문서 안의 순서를 정할 때만 쓴다.
- 다른 문서를 가리킬 때는 `문서 id › 섹션 이름`으로 쓴다 (예: `04-usage › Status`). 문서 id는 각 문서 제목 앞에 있다.
- 변수를 만들거나 연결하거나 고칠 때는 `05-ai-operation`의 순서를 따른다.
- 키트 문서(Token Docs 등)를 고칠 때는 `doc-guide.md`를 따른다.
- 문서 상태: 검토 · 날짜: 2026-12-05 · 피그마 파일: https://www.figma.com/design/WzizonLf0iiRRbBYNOVk8n

## 목차

- `overview` **Overview (개요)** — 역할: 문서가 왜 필요하고, 무엇이고, 어떻게 읽는지 정한다 / 언제: 가장 먼저
- `01-vocabulary` **01 Vocabulary (단어 사전)** — 역할: 이름에 쓰는 단어와 뜻을 모은다 / 언제: 이름을 지을 때, 모르는 단어가 나올 때
- `02-variable-structure` **02 Variable Structure (변수 구조)** — 역할: 변수를 어느 컬렉션·그룹에 두고, 어디에 연결할 수 있게 할지 정한다 / 언제: 새 변수를 어느 컬렉션에 만들지 정할 때
- `03-naming` **03 Naming (이름·설명 규칙)** — 역할: 변수와 스타일의 이름과 설명을 쓰는 법을 정한다 / 언제: 이름을 지을 때
- `04-usage` **04 Usage (쓰는 법)** — 역할: 화면 요소에 어떤 변수를 고를지 정한다 / 언제: 화면·컴포넌트에 변수를 연결할 때
- `05-ai-operation` **05 AI Operation (AI 작업 절차)** — 역할: AI가 변수를 만들고 연결하고 검증하는 순서를 정한다 / 언제: AI에게 변수 작업을 시킬 때
- `changelog` **Changelog (변경 기록)** — 역할: 확정된 규칙이 바뀐 기록을 남긴다 / 언제: 규칙이 바뀐 이유를 확인할 때

## overview · Overview (개요)

Token Docs가 왜 필요하고, 무엇이고, 무엇을 다루고, 어떻게 읽는지 정의한다.

### 01. Purpose (목적)

피그마 변수에는 이름과 값만 남고, 그렇게 정한 이유는 남지 않는다. 그래서 사람과 AI가 같은 기준으로 토큰을 만들고 고를 수 있도록 결정을 적어 둔다.

| 목적 | 내용 |
|---|---|
| 이유가 남는다 | 변수를 왜 그렇게 정했는지 기록해, 다음 결정이 어긋나지 않게 한다 |
| AI가 따른다 | AI가 같은 규칙으로 변수를 만들고 고르게 한다 |
| 키트와 함께 복제된다 | 키트를 다른 프로젝트로 복제할 때 규칙도 같이 옮겨 간다 |

### 02. Definition (정의)

| 항목 | 정의 |
|---|---|
| 이름 | Token Docs |
| 정의 | 00 UI Kit의 토큰 규칙서. 피그마 변수(토큰)를 다룰 때 내려야 하는 결정을 한곳에 적는다 |
| 독자 | • 사람 (디자이너, 개발자)<br>• AI |
| 목표 | 같은 질문에 누가 읽어도 같은 답이 나온다 |

### 03. Scope (다루는 범위)

넣는 기준: overview › Purpose의 목적에 해당하는가. 토큰을 만들고, 두고, 이름 짓고, 고를 때 필요한 결정만 넣는다.

| 구분 | 내용 | 대신 볼 곳 |
|---|---|---|
| 다루는 것 | • 쓰는 단어<br>• 두는 곳 (컬렉션·모드·그룹)<br>• 이름 짓는 법<br>• 화면에 고르는 기준<br>• AI 작업 순서와 검증 | Token Docs 01~05 |
| 다루지 않는 것 | 실제 값 (색 코드, px, 글자 크기) | Foundation 페이지 |
| 다루지 않는 것 | 부품 사용법 (부품 이름, 변형 속성) | Component 가이드 |
| 다루지 않는 것 | 피그마 파일의 현재 상태 | 피그마 변수 패널 |

### 04. How to read (읽는 법)

| 독자 | 읽는 법 |
|---|---|
| 사람 | 들어가기(Cover → Contents → Overview)로 문서를 알고, 단어 사전으로 이름에 쓰는 말을 익힌 뒤, 본론(구조 → 이름 규칙 → 쓰는 법)을 순서대로 읽는다. Changelog는 필요할 때 찾아본다 |
| AI | 'overview부터 순서대로 읽어'라고 지시한다. 확정 규칙끼리 부딪히면 부딪히는 위치와 대안을 보여 주고 멈춘다 (05-ai-operation › Exceptions) |

### 04-1. Doc label (문서 라벨)

문서 전체의 진행 상태. 문서 맨 윗줄 오른쪽에 버전·날짜와 함께 있고, 라벨마다 색이 다르다. 항목 상태와 단어가 겹치지 않게 따로 둔다.

| 라벨 | 모양 | 뜻 | 위치 · 언제 | 버전 | 상태 |
|---|---|---|---|---|---|
| 초안 (Draft) | 초안 | 작성 중. 내용이 바뀔 수 있음 | 문서 맨 윗줄 오른쪽 · 처음 만들 때부터 내용을 다 채울 때까지 | v0.x | 확정 |
| 검토 (Review) | 검토 | 내용을 다 채웠고 확인하는 중 | 문서 맨 윗줄 오른쪽 · 작성자(디자이너)가 검토할 때 | v0.x | 확정 |
| 배포 (Stable) | 배포 | 확정되어 써도 됨. 바꿀 때는 CHANGELOG에 기록 | 문서 맨 윗줄 오른쪽 · 키트 v1.0 이후 | v1.0~ | 확정 |
| 폐기 (Deprecated) | 폐기 | 더 이상 쓰지 않음. 새 문서로 대체됨 | 문서 맨 윗줄 오른쪽 · 문서를 대체할 때 | - | 확정 |

### 04-2. Item status (항목 상태)

표 안의 각 규칙·단어에 붙는 상태. 칸에 보이는 색 글자 그대로가 모양이다.

| 모양 | 뜻 | AI 행동 | 위치 |
|---|---|---|---|
| 확정 | 정해진 것. 바꿀 때는 CHANGELOG에 기록 | 그대로 적용한다 | • 01-vocabulary 표의 Status(상태) 칸<br>• 02-variable-structure 표의 Status(상태) 칸<br>• 03-naming 표의 Status(상태) 칸<br>• 05-ai-operation 표의 Status(상태) 칸 |
| 제안 | 바꾸자고 제안한 것. 확정 전에는 파일 이름을 바꾸지 않음 | 실행하지 않는다. 의견으로만 본다 | • 01-vocabulary 표의 Status(상태) 칸<br>• 02-variable-structure 표의 Status(상태) 칸<br>• 03-naming 표의 Status(상태) 칸<br>• 05-ai-operation 표의 Status(상태) 칸 |
| 미정 | 결정이 필요한 것 | 필요하면 사람에게 묻는다 | • 01-vocabulary 표의 Status(상태) 칸<br>• 02-variable-structure 표의 Status(상태) 칸<br>• 03-naming 표의 Status(상태) 칸<br>• 05-ai-operation 표의 Status(상태) 칸 |
| 예정 | 아직 없지만 컴포넌트를 만들면서 추가할 것 | 만들지 않는다 | • 01-vocabulary 표의 Status(상태) 칸<br>• 02-variable-structure 표의 Status(상태) 칸<br>• 03-naming 표의 Status(상태) 칸<br>• 05-ai-operation 표의 Status(상태) 칸 |
| 쓰지 않음 | 같은 뜻의 다른 단어가 있어 쓰지 않기로 한 말 (01-vocabulary › Not used) | 대신 쓰는 말을 쓴다 | • 01-vocabulary › Not used 표의 Status(상태) 칸 |

## 01-vocabulary · Vocabulary (단어 사전)

변수 이름에 쓰는 단어 목록. 디자인 영역별 10개 카테고리로 나눈다. 여기 없는 단어는 쓰기 전에 먼저 추가한다.

### 01. Structure (구조)

컬렉션·모드 이름. 변수 이름에는 안 들어가지만 모든 변수가 이 안에 있다. 자세한 설명은 02-variable-structure.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 컬렉션 | primitive | 기본 값 | - | 확정 |
| 컬렉션 | semantic | 바뀌지 않는 용도 값 (모드 없음) | - | 확정 |
| 컬렉션 | theme | 밝기·고대비에 따라 바뀌는 값 | - | 확정 |
| 컬렉션 | responsive | 화면 크기별 | - | 확정 |
| 모드 | value | 값 (모드가 하나인 primitive·semantic) | - | 확정 |
| 테마 모드 | light | 밝은 테마 | - | 확정 |
| 테마 모드 | dark | 어두운 테마 | - | 확정 |
| 테마 모드 | high-contrast | 고대비 | - | 예정 |
| 화면 모드 | pc | 데스크톱 1280 | - | 확정 |
| 화면 모드 | tablet | 태블릿 768 | - | 확정 |
| 화면 모드 | mobile | 모바일 360 | - | 확정 |
| 화면 모드 | wide | 큰 화면 1920 | - | 확정 |

### 02. Layout (레이아웃)

화면 틀과 공간에 관한 단어.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 화면 | breakpoint | 화면이 바뀌는 기준 너비 | • breakpoint/mobile | 확정 |
| 그리드 | grid | 화면을 칸으로 나누는 틀 (responsive). 칸 수 값은 columns | • grid/columns | 확정 |
| 그리드 | columns | 칸 수. primitive 값 묶음 이름도 columns (columns/12 → grid/columns) | • grid/columns<br>• columns/12 | 확정 |
| 그리드 | gutter | 칸과 칸 사이 | • grid/gutter | 확정 |
| 그리드 | margin | 바깥 여백 (화면 가장자리) | • grid/margin | 확정 |
| 그리드 | content-width | 내용 최대 너비 | • grid/content-width | 확정 |
| 간격 | spacing | 간격·여백 | • spacing/gap/s | 확정 |
| 간격 | page | 페이지 위아래 여백 | • spacing/page | 확정 |
| 간격 | section | 구역 사이 간격 | • spacing/section/m | 확정 |
| 간격 | gap | 요소와 요소 사이 간격 | • spacing/gap/m | 확정 |
| 간격 | padding | 안쪽 여백 | • spacing/padding/m | 확정 |
| 길이 | width | 가로 길이 값 (primitive 값 묶음). 화면 기준 너비와 내용 최대 너비 | • width/1280 | 확정 |
| 길이 | height | 세로 길이. primitive는 값(height/40), responsive는 단계(height/m). 버튼·입력창 높이. 태블릿·모바일에서 한 단계 커진다 | • height/40<br>• height/m | 확정 |

### 03. Color (색)

색에 관한 단어. 테두리 두께는 01-vocabulary › Style에 있다.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 분류 | color | 색 | • color/primary/50 | 확정 |
| 기본 색 | primary | 대표색 (브랜드 주 색) | • color/primary/50 | 확정 |
| 기본 색 | secondary | 보조색. 글자 중요도에는 쓰지 않는다(color/text/sub) | • color/secondary/50 | 확정 |
| 기본 색 | gray | 회색 | • color/gray/90 | 확정 |
| 기본 색 | danger | 위험·오류 (빨강 계열) | • color/danger/50 | 확정 |
| 기본 색 | warning | 주의 (노랑 계열) | • color/warning/50 | 확정 |
| 기본 색 | success | 성공·완료 (초록 계열) | • color/success/50 | 확정 |
| 기본 색 | info | 안내 (파랑 계열). information의 줄임말, 허용 | • color/info/50 | 확정 |
| 대상 | bg | 배경 (background의 줄임말, 허용) | • color/bg/base/default | 확정 |
| 대상 | text | 글자 색. 글자 모양(크기·굵기)은 typo | • color/text/default | 확정 |
| 대상 | border | 테두리 색. 두께는 border-width | • color/border/default | 확정 |
| 대상 | surface | 바탕 위에 올라온 면 (카드·모달) | • color/surface/default | 예정 |
| 대상 | icon | 아이콘 색. 지금은 검정 하나(color/icon/default) | • color/icon/default | 확정 |
| 역할 | base | 기본 바탕 (흰색 계열) | • color/bg/base/default | 확정 |
| 역할 | brand | 브랜드 대표 (primary를 가리킴) | • color/bg/brand/default | 확정 |
| 역할 | brand-subtle | 옅은 브랜드 색 | • color/bg/brand-subtle/default | 확정 |
| 역할 | neutral | 중립 회색 | • color/bg/neutral/default | 확정 |
| 역할 | status | 결과 알림 (danger·warning·success·info를 묶는 이름) | • color/text/status/danger/default | 확정 |
| 역할 | inverse | 반대 색 (밝은 화면 위 어두운 면) | • color/bg/inverse/default | 확정 |
| 역할 | on-brand | 브랜드 배경 위에 올리는 글자·아이콘 | • color/text/on-brand/default | 확정 |
| 역할 | sub | 글자 중요도 2순위: 보조 설명 | • color/text/sub/default | 확정 |
| 역할 | muted | 글자 중요도 3순위: 힌트, 날짜 | • color/text/muted/default | 확정 |

### 04. Typography (글자)

글자 모양에 관한 단어. 글자 색은 01-vocabulary › Color에 있다.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 분류 | typo | 글자 모양: 글꼴·크기·굵기·줄 높이·자간. 글자 색은 color/text | • typo/size/16 | 확정 |
| 속성 | family | 글꼴 | • typo/family/sans | 확정 |
| 글꼴 종류 | sans | 기본 글꼴(고딕 계열). 글꼴 이름이 아니라 종류로 부른다 | • typo/family/sans | 확정 |
| 속성 | size | 글자 크기 | • typo/body-m/size | 확정 |
| 속성 | weight | 굵기 | • typo/body-m/weight | 확정 |
| 속성 | line-height | 줄 높이 | • typo/body-m/line-height | 확정 |
| 속성 | letter-spacing | 자간 (글자 사이 간격) | • typo/body-m/letter-spacing | 확정 |
| 스타일 | display | 아주 큰 제목 (배너·히어로) | • typo/display-l/size | 예정 |
| 스타일 | heading | 제목 (heading-1~3) | • typo/heading-1/size | 확정 |
| 스타일 | title | 카드·모달 제목 | • typo/title/size | 확정 |
| 스타일 | body | 본문 (body-l · body-m · body-s) | • typo/body-m/size | 확정 |
| 스타일 | label | 버튼·입력창의 이름표 | • typo/label-m/size | 예정 |
| 스타일 | caption | 보조 정보 (날짜·출처) | • typo/caption/size | 확정 |

### 05. Style (스타일)

모양에 관한 단어.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 모서리 | radius | 모서리 둥글기 | • radius/m | 확정 |
| 테두리 | border | 테두리. 색은 color/border/…, 두께는 border-width/… | • color/border/default<br>• border-width/default | 확정 |
| 두께 | border-width | 테두리 두께 | • border-width/default | 확정 |
| 효과 | shadow | 그림자. 지금은 효과 스타일(shadow/s·m·l, 검정)만 있고 변수는 예정 | • shadow/m | 확정 |
| 효과 | opacity | 투명도 | • opacity/50 | 예정 |
| 쌓임 | z-index | 겹치는 순서 (위에 올라오는 순서) | • z-index/modal | 예정 |

### 06. Scale (단계)

여러 카테고리에서 공통으로 쓰는 크기·진하기 단계.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 크기 | 2xs | 가장 작게. 지금 쓰는 변수 없음(간격 2는 8·4배수 규칙으로 지움) | - | 예정 |
| 크기 | xs | 아주 작게 | • spacing/gap/xs | 확정 |
| 크기 | s | 작게 | • spacing/gap/s<br>• radius/s | 확정 |
| 크기 | m | 보통 | • spacing/gap/m<br>• radius/m | 확정 |
| 크기 | l | 크게 | • spacing/gap/l<br>• radius/l | 확정 |
| 크기 | xl | 아주 크게 | • spacing/gap/xl | 확정 |
| 크기 | 2xl | 가장 크게 | - | 예정 |
| 크기 | full | 끝까지 (원·알약 모양) | • radius/full | 확정 |
| 진하기 | subtle | 약하게 | • color/border/subtle/default | 확정 |
| 진하기 | default | 기본 강도. 이름에는 쓰지 않고 생략한다 | • color/border/default | 확정 |
| 진하기 | strong | 강하게 | • color/border/strong/default | 확정 |

### 07. State (상태)

상황에 따라 바뀌는 모습. 조작 상태는 이름 맨 끝에 붙는다.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 조작 | default | 기본. 따로 지정하지 않았을 때. 상태가 하나뿐이어도 붙인다 | • color/border/default | 확정 |
| 조작 | hover | 마우스를 올림 (PC 전용) | • color/bg/brand/hover | 확정 |
| 조작 | pressed | 누르고 있는 순간 | • color/bg/brand/pressed | 확정 |
| 조작 | focus | 키보드로 선택되어 입력을 기다림 | • color/border/focus | 확정 |
| 조작 | disabled | 사용 불가 (흐리게) | • color/bg/base/disabled | 확정 |
| 조작 | read-only | 값은 또렷하게 보이지만 수정 불가 | • color/bg/base/read-only | 확정 |
| 조작 | selected | 선택됨 · 켜짐 · 현재 위치 (탭·체크박스·토글 포함) | • color/bg/base/selected | 확정 |
| 조작 | visited | 방문한 링크 | • color/text/link/visited | 예정 |
| 겹친 상태 | selected-disabled | 선택됐는데 변경 불가 (흐리게). 예: 필수 약관 체크 | • color/bg/brand/selected-disabled | 예정 |
| 겹친 상태 | selected-read-only | 선택된 상태를 또렷하게 보여 주기만 함. 예: 조회 화면 | • color/bg/brand/selected-read-only | 예정 |
| 진행 | pending | 요청 후 결과 대기 중 | - | 예정 |
| 진행 | loading | 불러오는 중 (스피너·스켈레톤) | - | 예정 |
| 진행 | empty | 내용 없음 (빈 화면 안내) | - | 예정 |

### 08. Component (컴포넌트)

UI 부품 이름. 모두 예정이다. 변수 이름에는 공통 역할을 쓰고(03-naming › Rules), 부품 이름은 컴포넌트 전용 토큰이 꼭 필요할 때만 쓴다. 묶음은 화면을 그리는 순서(큰 틀 → 작은 부품), 묶음 안은 사용 빈도 순서.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| Layout | header | 화면 맨 위 영역 | - | 예정 |
| Layout | footer | 화면 맨 아래 영역 | - | 예정 |
| Navigation | tab | 같은 화면 안 내용 전환 | - | 예정 |
| Navigation | breadcrumb | 현재 위치 경로 | - | 예정 |
| Navigation | pagination | 페이지 번호 이동 | - | 예정 |
| Navigation | menu | 항목 목록 메뉴 | - | 예정 |
| Navigation | side-nav | 옆쪽 탐색 메뉴 | - | 예정 |
| Navigation | step | 단계 표시 | - | 예정 |
| Data Display | list | 목록 | - | 예정 |
| Data Display | card | 정보 묶음 카드 | - | 예정 |
| Data Display | table | 표 | - | 예정 |
| Data Display | accordion | 접고 펴는 영역 | - | 예정 |
| Input | input | 한 줄 입력창 | - | 예정 |
| Input | select | 목록에서 고르기 | - | 예정 |
| Input | checkbox | 여러 개 선택 | - | 예정 |
| Input | radio | 하나만 선택 | - | 예정 |
| Input | toggle | 켜기·끄기 | - | 예정 |
| Input | textarea | 여러 줄 입력창 | - | 예정 |
| Input | search | 검색 입력 | - | 예정 |
| Input | date-picker | 날짜 선택 | - | 예정 |
| Action | button | 실행 버튼 | - | 예정 |
| Action | link | 다른 곳으로 이동하는 글자 | - | 예정 |
| Feedback | modal | 화면 위에 뜨는 창 | - | 예정 |
| Feedback | toast | 잠깐 떴다 사라지는 알림 | - | 예정 |
| Feedback | alert | 화면 안 알림 상자 | - | 예정 |
| Feedback | tooltip | 마우스를 올리면 뜨는 설명 | - | 예정 |
| Basic | divider | 구분선 | - | 예정 |
| Basic | badge | 숫자·상태 표시 점·라벨 | - | 예정 |
| Basic | tag | 분류 라벨 | - | 예정 |
| Basic | progress | 진행률 막대 | - | 예정 |
| Basic | spinner | 돌아가는 로딩 표시 | - | 예정 |

### 09. Motion (모션)

움직임. 디자인이 끝난 뒤 입히므로 맨 뒤에 둔다.

| 묶음 | 단어 | 뜻 | 예시 | 상태 |
|---|---|---|---|---|
| 분류 | motion | 움직임 값 묶음 (시간 · 속도 곡선) | • motion/duration/m | 예정 |
| 시간 | duration | 움직이는 시간 | • motion/duration/m | 예정 |
| 속도 곡선 | easing | 빨라지고 느려지는 방식 | • motion/easing/default | 예정 |

### 10. Not used (쓰지 않는 말)

같은 뜻의 단어가 이미 있어서 쓰지 않는다. 묶음 칸 = 대신 쓰는 말이 있는 카테고리.

| 묶음 | 단어 | 대신 쓰는 말 | 뜻 | 상태 |
|---|---|---|---|---|
| Structure | mode (컬렉션 이름) | • theme | 피그마 기능 이름과 겹침 | 쓰지 않음 |
| Structure | desktop | • pc | 큰 화면 | 쓰지 않음 |
| Layout | grid (primitive 칸 수) | • columns | primitive의 칸 수 값 (분류 grid와 겹침) | 쓰지 않음 |
| Layout | size (요소 크기 분류) | • height<br>• width | 요소 크기 (글자 속성 size와 겹침) | 쓰지 않음 |
| Color | background | • bg | 배경 | 쓰지 않음 |
| Color | error | • danger | 오류 | 쓰지 않음 |
| Color | information | • info | 안내 | 쓰지 않음 |
| Color | • secondary (글자 중요도)<br>• tertiary | • sub<br>• muted | 글자 중요도 (보조색 secondary와 겹침) | 쓰지 않음 |
| Typography | • font<br>• typography (분류 이름) | • typo (font-size 같은 속성 이름은 별개) | 글자 분류 | 쓰지 않음 |
| Typography | base (글꼴) | • sans | 기본 글꼴 (색 역할 base와 겹침) | 쓰지 않음 |
| State | active | • pressed (누르는 순간)<br>• selected (선택됨·켜짐) | CSS에서는 '눌림', 디자인에서는 '활성'으로 뜻이 두 개 | 쓰지 않음 |
| State | • checked<br>• on | • selected | 선택됨·켜짐 | 쓰지 않음 |
| State | • enabled<br>• inactive | • default | 평소 모습 | 쓰지 않음 |
| State | disabled-strong | • disabled | 상태와 강도가 섞임 | 쓰지 않음 |
| Scale | • small<br>• medium<br>• large | • s<br>• m<br>• l | 크기 단계 | 쓰지 않음 |

## 02-variable-structure · Variable Structure (변수 구조)

피그마에 변수를 등록하는 큰 틀. 변수를 어느 컬렉션(서랍)에 넣고, 어떤 모드로 값을 바꾸는지 정한다. 바뀌는 이유가 같은 값끼리 한 컬렉션에 둔다(KRDS 방식).

### 01. Flow (연결 흐름)

값은 한 방향으로만 흐른다. 컴포넌트·화면은 primitive를 직접 쓰지 않는다.

primitive (실제 값) → semantic · theme · responsive (용도 이름) → component · 화면

### 02. Collections (컬렉션)

컬렉션 = 변수를 담는 큰 서랍. 이름 예시는 03-naming › Formula에 있다.

| 이름 | 뜻 |
|---|---|
| primitive | 실제 값(색 코드·숫자) 창고. Scope를 모두 꺼서 선택 목록에서 숨긴다. |
| semantic | 모드가 없어 바뀌지 않는 용도 값. primitive를 가리킨다(alias, 에일리어스). theme · responsive도 용도 이름이지만, 값이 테마·화면 크기에 따라 바뀐다는 점이 다르다. |
| theme | 테마(밝기·고대비)에 따라 바뀌는 값. 주로 색과 그림자(예정). |
| responsive | 화면 크기에 따라 바뀌는 값. 그리드, 글자(typo 전부), 구역 간격, 요소 높이(height). |

### 03. Modes (모드)

모드 = 같은 변수 이름에 상황별로 다른 값을 넣는 칸. 모드를 지정하지 않으면 각 컬렉션의 첫 번째 모드(기본 모드)를 쓴다. responsive 모드의 1280·768·360·1920은 화면을 그리는 기준 너비이고, 화면이 바뀌는 구간(breakpoint 범위)은 아니다. 구간은 미정이다.

| 컬렉션 | 모드 | 뜻 | 적용 방법 |
|---|---|---|---|
| primitive | • value | • 값이 하나뿐. 모드 전환 없음 | - |
| semantic | • value | • 값이 하나뿐. 모드 전환 없음 | - |
| theme | • light (기본)<br>• dark<br>• high-contrast (예정) | • 밝은 테마<br>• 어두운 테마<br>• 고대비 (저시력 사용자용) | 프레임 선택 → 오른쪽 패널에서 theme 모드 지정 |
| responsive | • pc (기본)<br>• tablet<br>• mobile<br>• wide | • 1280 기준 화면<br>• 768 기준 화면<br>• 360 기준 화면<br>• 1920 기준 화면 | 화면 프레임마다 지정 (예: 모바일 화면 = mobile) |

### 04. Groups (그룹)

컬렉션 안에서 변수 이름의 첫 단어가 1단계 그룹, 둘째 단어가 2단계 그룹(폴더)이 된다. 2단계 칸이 비어 있으면 그룹 바로 아래에 변수가 있다. 컬렉션은 02와 같은 순서, 그룹은 01-vocabulary 카테고리 순서(Layout → Color → Typography → Style), 예정 그룹도 흐름 자리에 두고 (예정)으로 표시한다.

| 컬렉션 | 1단계 그룹 | 2단계 그룹 | 변수 예 |
|---|---|---|---|
| primitive | width |  | • 360<br>• 768<br>• 1280<br>• 1440<br>• 1920 |
| primitive | columns |  | • 4<br>• 8<br>• 12 |
| primitive | height |  | • 32<br>• 40<br>• 48<br>• 56 |
| primitive | spacing |  | • 4<br>• 8<br>• 12 … 80 |
| primitive | color | • primary<br>• secondary<br>• gray<br>• danger<br>• warning<br>• success<br>• info | • 0 … 100 (단계) |
| primitive | typo | • family<br>• size<br>• weight<br>• line-height<br>• letter-spacing | • pretendard<br>• 16<br>• 700 |
| primitive | radius |  | • 0<br>• 4<br>• 8<br>• 12<br>• full |
| primitive | border-width |  | • 1<br>• 2<br>• 3 |
| primitive | shadow (예정) |  | • 1<br>• 2<br>• 3 |
| primitive | opacity (예정) |  | • 40<br>• 60 |
| primitive | motion (예정) | • duration<br>• easing | • 150<br>• 300<br>• ease-out |
| semantic | breakpoint |  | • mobile<br>• tablet<br>• pc<br>• wide |
| semantic | spacing | • gap<br>• padding | • 2xs … xl |
| semantic | radius |  | • s<br>• m<br>• l<br>• full |
| semantic | border-width |  | • default<br>• strong<br>• focus |
| semantic | z-index (예정) |  | • dropdown<br>• modal<br>• toast |
| semantic | motion (예정) | • duration<br>• easing | • fast<br>• m<br>• slow<br>• default |
| theme | color | • bg<br>• surface (예정)<br>• text<br>• icon<br>• border | • color/bg/brand/hover<br>• color/text/default<br>• color/border/focus |
| theme | shadow (예정) |  | • s<br>• m<br>• l |
| responsive | grid |  | • columns<br>• gutter<br>• margin<br>• content-width |
| responsive | spacing |  | • page |
| responsive | spacing | • section | • s<br>• m<br>• l |
| responsive | height |  | • s<br>• m<br>• l |
| responsive | typo | • family<br>• display (예정)<br>• heading-1<br>• heading-2<br>• heading-3<br>• title<br>• body-l<br>• body-m<br>• body-s<br>• label (예정)<br>• caption | • size<br>• weight<br>• line-height<br>• letter-spacing |

### 05. Scope (연결 범위)

그룹마다 연결할 수 있는 칸(Scope)만 켠다. 맞는 칸에만 켜야 선택 목록에 필요한 변수만 보인다.

| 컬렉션 | 그룹 | 켜는 칸 | 상태 |
|---|---|---|---|
| primitive | 전부 | 모두 끔 (선택 목록에서 숨김) | 확정 |
| semantic | breakpoint | 모두 끔 (값을 가리키는 용도) | 확정 |
| semantic | spacing | • GAP (간격 · 여백) | 확정 |
| semantic | radius | • CORNER_RADIUS (모서리) | 확정 |
| semantic | border-width | • STROKE_FLOAT (선 두께) | 확정 |
| theme | color/bg | • FRAME_FILL (프레임 채우기)<br>• SHAPE_FILL (도형 채우기) | 확정 |
| theme | color/text | • TEXT_FILL (글자 채우기) | 확정 |
| theme | color/border | • STROKE_COLOR (선 색) | 확정 |
| theme | color/icon | • SHAPE_FILL (도형 채우기)<br>• STROKE_COLOR (선 색) | 확정 |
| responsive | grid | • GAP (gutter · margin)<br>• WIDTH_HEIGHT (content-width) | 확정 |
| responsive | spacing | • GAP (간격 · 여백) | 확정 |
| responsive | height | • WIDTH_HEIGHT (너비 · 높이) | 확정 |
| responsive | typo | • family → FONT_FAMILY<br>• size → FONT_SIZE<br>• weight → FONT_WEIGHT<br>• line-height → LINE_HEIGHT<br>• letter-spacing → LETTER_SPACING | 확정 |

### 06. Variable types (변수 타입)

변수를 만들 때 값의 종류에 맞는 타입을 고른다. 변수 하나에는 타입 하나만 쓰고, 에일리어스로 가리키는 변수와 타입이 같아야 한다.

| 값 종류 | 피그마 타입 | 쓰는 그룹 | 상태 |
|---|---|---|---|
| 색 | COLOR | • color | 확정 |
| 숫자 | FLOAT | • width<br>• columns<br>• spacing<br>• radius<br>• border-width<br>• typo의 size<br>• typo의 weight<br>• typo의 line-height<br>• typo의 letter-spacing | 확정 |
| 글자 | STRING | • typo의 family | 확정 |
| 참·거짓 | BOOLEAN | - (지금은 쓸 곳 없음) | 제안 |

### 07. Rules (규칙)

| 번호 | 규칙 | 상태 |
|---|---|---|
| 1 | 실제 값은 primitive에만 둔다. semantic · theme · responsive는 모두 primitive를 가리킨다. | 확정 |
| 2 | 컴포넌트·화면에는 semantic · theme · responsive만 연결한다. primitive는 Scope를 모두 꺼서 숨긴다. | 확정 |
| 3 | 새 변수는 '값이 바뀐다면 무엇 때문에 바뀌나'로 컬렉션을 고른다. 안 바뀜 = semantic, 테마 = theme, 화면 크기 = responsive. 지금 모든 모드의 값이 같아도 괜찮다. 두 가지 이유로 바뀌는 값은 이유별로 변수를 나눈다(예: 색은 theme, 크기는 responsive). 나눌 수 없으면 만들기 전에 사람에게 확인한다. | 확정 |
| 4 | 글자(typo)는 family를 포함해 모든 글자 스타일과 속성(size · weight · line-height · letter-spacing)을 responsive에 모은다. 글자 스타일 하나를 한 컬렉션에서 고르게 하려는 것이다. | 확정 |
| 5 | primitive에는 모드를 붙이지 않는다. 여러 브랜드를 한 파일에서 운영할 때만 예외. | 확정 |
| 6 | 변수를 다른 컬렉션으로 옮기는 메뉴가 없다. 옮길 때는 새로 만들고 다시 연결한다. | 확정 |
| 7 | 테마 컬렉션 이름은 theme. KRDS의 mode는 피그마 기능 이름(모드)과 겹쳐 쓰지 않는다. | 확정 |
| 8 | 고대비(high-contrast) 테두리 두께는 v0.1에서 semantic(border-width)에 둔다. 고대비 모드를 도입할 때 theme으로 옮긴다 (KRDS 방식) | 확정 |
| 9 | 그림자(shadow)는 다크 모드에서 값이 달라지므로 theme에 둔다 (예정) | 확정 |
| 10 | 크기·간격·높이·둥글기·줄 높이 값은 8의 배수로 정하고, 안 되면 4의 배수로 정한다. 글자 크기와 테두리 두께는 예외. 화면 크기가 달라도 리듬이 맞게 하려는 것이다 | 확정 |
| 11 | 버튼·입력창 높이(height)는 responsive에 둔다. 손가락으로 누르기 쉽게 태블릿·모바일에서 한 단계 커진다 | 확정 |

## 03-naming · Naming (이름·설명 규칙)

변수·스타일의 이름과 설명 칸, 코드 이름을 짓는 규칙. 01-vocabulary의 단어를 정해진 순서로 / 로 이어 붙이고, 앞에서 뒤로 갈수록 범위가 좁아진다.

### 01. Formula (이름 공식)

/ 로 자리를 나눈다. 컬렉션별로 묶고(primitive → semantic → theme → responsive), 컬렉션 안에서는 01-vocabulary 카테고리 순서(Layout → Color → Typography → Style)로 적는다. '(없어도 됨)'은 필요할 때만 붙이는 자리. 역할을 비워도 되는 이유: 기본 글자·테두리(color/text/default)처럼 대상만으로 뜻이 충분할 때 역할을 붙이면 뜻은 같고 이름만 길어지기 때문이다. bg는 바탕의 종류(base · brand · inverse …)가 여럿이라 항상 역할을 쓰고, 기본 바탕은 base로 쓴다. text · border는 특정 역할이 없을 때 역할을 비운다.

| 컬렉션 | 그룹 | 공식 | 예시 |
|---|---|---|---|
| primitive | width | width / 값 | • width/1280 |
| primitive | columns | columns / 값 | • columns/12 |
| primitive | height | height / 값 | • height/40 |
| primitive | spacing | spacing / 값 | • spacing/16 |
| primitive | color | color / 기본 색 / 단계(0~100) | • color/primary/50 |
| primitive | typo | typo / 속성 / 값 | • typo/size/16 |
| primitive | radius | radius / 값 | • radius/8 |
| primitive | border-width | border-width / 값 | • border-width/1 |
| semantic | breakpoint | breakpoint / 화면 모드 | • breakpoint/mobile |
| semantic | spacing | spacing / 종류 / 단계 | • spacing/gap/s |
| semantic | radius | radius / 단계 | • radius/m |
| semantic | border-width | border-width / 강도 또는 상태 | • border-width/focus |
| theme | color | color / 대상 / 역할(없어도 됨) / 강도(없어도 됨) / 상태. 역할이 status이면 status 다음에 결과 종류(danger · warning · success · info)를 붙인다 | • color/bg/brand/hover<br>• color/text/status/danger/default |
| responsive | grid | grid / 속성 | • grid/gutter |
| responsive | spacing | spacing / 종류 / 단계(없어도 됨) | • spacing/page<br>• spacing/section/m |
| responsive | height | height / 단계 | • height/m |
| responsive | typo | typo / family / 글꼴 종류 | • typo/family/sans |
| responsive | typo | typo / 글자 스타일 / 속성 | • typo/body-m/size<br>• typo/heading-1/size |

### 02. Rules (규칙)

| 번호 | 규칙 | 예시 | 상태 |
|---|---|---|---|
| 1 | 전부 소문자. 단어는 - 로 연결. 소수점은 _ (피그마 변수 이름에 . 불가) | • brand-subtle<br>• letter-spacing/-0_5 | 확정 |
| 2 | 묶음(그룹) 이름에 괄호·한글 금지. 한글 메모는 컬렉션 이름에만 | • spacing/gap/s (O)<br>• spacing(간격)/s (X) | 확정 |
| 3 | 01-vocabulary에 있는 단어만 쓴다. 새 단어는 사전에 먼저 추가 (숫자·글꼴 이름 같은 값은 예외). 한 단어는 한 가지 뜻으로만 쓴다 | - | 확정 |
| 4 | 줄임말은 사전에 등록된 것만: typo · bg · info · 크기 단계(2xs~2xl) | • typo/size/16<br>• color/bg/base/default | 확정 |
| 5 | 색 용도 이름(theme) 앞에 color/ 를 붙인다 | • color/text/default | 확정 |
| 6 | primitive 색은 기본 색(primary · secondary · gray · danger · warning · success · info)으로 묶고 단계는 0~100, 50 기준, 10 간격(KRDS). 숫자가 클수록 진하다(0이 가장 밝다). 옅은 끝 5와 짙은 끝 95는 예외로 허용한다(옅은 배경처럼 10보다 옅은 색이 필요할 때) | • color/primary/50 | 확정 |
| 7 | primitive 숫자는 이름 = 실제 값 (KRDS의 순번 number/8=16 방식은 쓰지 않음) | • spacing/16 = 16 | 확정 |
| 8 | semantic 이름은 값이 아니라 역할로 짓는다 | • color/bg/brand/default (O)<br>• color/bg/blue/default (X) | 확정 |
| 9 | 크기 단계는 2xs·xs·s·m·l·xl·2xl로 통일한다 (radius도 s·m·l). 2xl은 예정 | • radius/s<br>• radius/m | 확정 |
| 10 | 상태는 이름 맨 끝. 상태가 하나뿐이어도 default를 붙여, 마지막 자리는 항상 상태 단어로 둔다. theme 색 이름에서는 기본 강도(default)를 쓰지 않는다(생략). semantic border-width는 13번을 따른다. 상태 단어는 7개(default · hover · pressed · focus · disabled · read-only · selected)와 링크 전용 visited(예정). 마지막 자리를 늘 상태로 읽게 하고, 나중에 hover 같은 상태를 더해도 기존 이름이 바뀌지 않게 하려는 것이다 | • color/bg/brand/default<br>• color/text/on-brand/default<br>• color/border/subtle/default | 확정 |
| 11 | 상태가 겹치면 {선택 상태}-{잠금 상태}, selected를 앞에. 필요한 조합만 만든다 | • selected-disabled<br>• selected-read-only | 확정 |
| 12 | 오류·위험은 danger 하나로 쓴다 (KRDS) | • color/text/status/danger/default | 확정 |
| 13 | semantic border-width는 강도(default · strong) 또는 상태(focus) 단어를 쓴다 | • border-width/strong<br>• border-width/focus | 확정 |
| 14 | semantic 이름은 공통 역할로 짓는다. 부품 이름(button 등)은 넣지 않는다. 컴포넌트 전용 토큰은 공통 역할 변수를 바꾸면 다른 부품까지 함께 바뀌어 안 되는 경우에만, 사람에게 확인한 뒤 추가한다 | • color/bg/brand/default (O)<br>• color/button-bg/default (X) | 확정 |
| 15 | '무엇과 무엇 사이' 간격 이름(KRDS gap-layout, h1-h2)은 v0.1에서 도입하지 않는다. 필요하면 나중에 추가한다 | • spacing/between/h1-h2 | 확정 |
| 16 | 글자 중요도는 sub(2순위) · muted(3순위)로 쓴다. secondary는 보조색(primitive)에만 쓴다. 같은 단어를 두 뜻으로 쓰면 AI가 보조색과 글자 중요도를 섞어 쓰기 때문이다 | • color/text/sub/default<br>• color/text/muted/default | 확정 |
| 17 | disabled-strong은 쓰지 않고 disabled 하나로 쓴다. 상태와 강도를 한 단어에 섞지 않는다 | • color/bg/base/disabled | 확정 |
| 18 | 글꼴은 typo/family/sans로 쓴다. base는 색 역할에만 쓴다 | • typo/family/sans | 확정 |
| 19 | 글자 스타일 이름은 스타일 단어 뒤에 단계를 붙인다. heading은 제목 순서 번호(1~3), body · label · display는 크기 단계(s · m · l), title · caption은 단계 없이 쓴다. heading의 번호는 크기가 아니라 제목 순서라서 9번의 예외다 | • typo/heading-1<br>• typo/body-m<br>• typo/caption | 확정 |

### 03. Style names (스타일 이름)

스타일 이름은 연결한 변수 그룹과 같게 짓는다. 스타일 안의 값은 변수에 연결한다.

| 스타일 | 공식 | 예시 | 상태 |
|---|---|---|---|
| 텍스트 스타일 | typo / 글자 스타일 | • typo/body-m<br>• typo/heading-1 | 확정 |
| 효과 스타일 | shadow / 단계 | • shadow/m | 확정 |

### 04. Description (설명 칸)

설명 칸은 AI가 변수를 고를 때 가장 먼저 읽는 곳이다. 무엇에 쓰는지와 언제 쓰는지를 한두 문장으로 쓴다.

| 컬렉션 | 쓰는 법 | 예시 | 상태 |
|---|---|---|---|
| primitive | 비워 둔다 (화면에 직접 쓰지 않음) | - | 확정 |
| semantic | 용도 + 언제 쓰나 | • spacing/gap/s: 가까운 요소 사이 간격. 버튼 안 아이콘과 글자 사이 | 확정 |
| theme | 용도 + 언제 쓰나 + 헷갈리면 대신 쓸 변수 | • color/bg/brand/default: 가장 중요한 행동 하나의 바탕. 덜 중요하면 color/bg/neutral/default | 확정 |
| responsive | 용도 + 화면 크기에 따라 무엇이 바뀌나 | • typo/heading-1/size: 페이지 제목 크기. 태블릿·모바일로 갈수록 한 단계씩 작아진다 | 확정 |

### 05. Code syntax (코드 이름)

피그마 변수의 Code syntax 칸에 적는다. 개발자에게 넘기기 전에 함께 정한다.

| 플랫폼 | 규칙 | 예시 | 상태 |
|---|---|---|---|
| Web (CSS) | 변수 이름의 / 를 - 로 바꾸고 앞에 -- 를 붙인다 | • color/bg/brand/default → var(--color-bg-brand-default) | 제안 |

## 04-usage · Usage (쓰는 법)

화면 요소마다 어떤 변수를 연결할지 고르는 기준. 단어의 뜻은 01-vocabulary에, 실제 값은 Foundation 페이지에 있다.

### 01. How to choose (고르는 순서)

먼저 값 종류(간격 · 색 · 글자 · 둥글기)를 정하고, 그 안의 기준을 따른다. 이 문서는 언제 무엇을 고르는지만 다룬다.

### 02. Spacing (간격)

예정. gap·padding·section·page를 언제 쓰는지 정리한다.

### 03. Color (색)

색은 이 순서로 고른다.

대상 (bg · text · border) → 역할 (base · brand …) → 강도 (subtle · strong) → 상태 (hover · pressed …)

### 03-1. Target (대상)

같은 회색이라도 배경·글자·테두리를 나눠야 명암비와 다크 모드를 따로 맞출 수 있다. 연결 칸은 02-variable-structure › Scope.

| 단어 | 언제 |
|---|---|
| bg | 면을 채울 때: 페이지·카드·버튼·입력창 바탕 |
| text | 글자 색: 제목·본문·라벨·버튼 글자 |
| border | 테두리 선 색: 입력창·카드 테두리, 포커스 링. 굵기는 border-width |

### 03-2. Role (역할)

단어마다 쓰인 이름 예시는 01-vocabulary에 있다.

| 단어 | 언제 |
|---|---|
| base | 기본 바탕: 페이지·카드 바탕, 일반 입력창, 목록 행 |
| brand | 가장 중요한 행동 하나(주요 버튼, 링크). 한 화면에 남발하지 않는다 |
| brand-subtle | 보조 강조: 선택된 항목 배경, 태그·배지 바탕 |
| neutral | 덜 중요한 요소: 보조 버튼, 기본 배지 |
| status | 결과 알림 (04-usage › Status). 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| inverse | 밝은 화면 위 어두운 면: 툴팁, 토스트, 어두운 배너 |
| on-brand | brand 배경 위의 글자·아이콘 (주요 버튼 글자) |
| • sub<br>• muted | 글자 중요도 2·3순위: 보조 설명, 힌트, 날짜 |

### 03-3. Intensity (강도)

기본 강도는 이름에 쓰지 않는다(생략). 필요할 때만 subtle·strong. 단어마다 쓰인 이름 예시는 01-vocabulary에 있다.

| 단어 | 언제 |
|---|---|
| subtle | 겨우 구분될 정도: 배경 구분, 옅은 테두리, 표의 줄 구분 |
| default | 대부분의 경우. 이름에는 쓰지 않고 강도 자리를 비운다 |
| strong | 눈에 띄어야 할 때: 강조 테두리, 선택 표시 |

### 03-4. State (상태)

상태는 세 종류다: 조작 상태(이름 맨 끝), 결과·알림 상태(역할 status 아래), 진행 상태(색 변수 없음).

#### Interaction (조작 상태)

사용자가 건드려서 바뀌는 모습. 이름 맨 끝에 붙인다. 단어마다 쓰인 이름 예시는 01-vocabulary에 있다.

| 단어 | 언제 |
|---|---|
| default | 모든 요소의 기본값 |
| hover | PC 전용. 모바일(터치)에는 없음 |
| pressed | 버튼·카드처럼 누를 수 있는 것. 누르는 동안만 보임 |
| focus | 접근성 필수. 포커스 링(color/border/focus + border-width/focus) |
| disabled | 흐리게 보이고 클릭·포커스 안 됨. 명암비 기준 예외 |
| read-only | 값은 또렷하게 보이고 선택·복사·포커스는 됨. 수정만 안 됨 (가입한 아이디, 자동 입력 주소) |
| selected | 탭, 메뉴, 목록 행, 체크박스, 라디오, 토글 |

#### Combined state (겹친 상태)

disabled = 지금 쓸 수 없음(흐림) / read-only = 값은 유효하지만 바꿀 수 없음(또렷함).

| 경우 | 상태 | 모습 | 동작 |
|---|---|---|---|
| 아예 쓸 수 없음 | disabled | 흐리게 | 클릭·포커스 안 됨 |
| 쓰여는 있지만 수정 불가 | read-only | 또렷하게. 배경만 살짝 다르게 | 선택·복사·포커스 됨. 수정 안 됨 |
| 선택됐는데 변경 불가 (필수 약관 체크) | selected-disabled | 선택 표시 유지, 흐리게 | 바꿀 수 없음 |
| 선택된 결과를 보여 주기만 함 (조회 화면) | selected-read-only | 선택 표시를 또렷하게 유지 | 바꿀 수 없음 |

#### Status (결과 · 알림 상태)

시스템이 결과를 알려 주는 색. 역할 status 아래에 쓴다. 입력창 오류도 여기에 해당. 단어마다 쓰인 이름 예시는 01-vocabulary에 있다.

| 단어 | 언제 |
|---|---|
| danger | 입력 오류, 실패, 삭제처럼 되돌릴 수 없는 행동 |
| warning | 확인이 필요한 상황, 곧 문제가 될 수 있는 상태 |
| success | 저장·제출 완료, 정상 처리 |
| info | 중립적인 알림, 도움말 |

#### Process (진행 상태)

예정. 전용 색을 만들지 않고 neutral·info 색과 컴포넌트(스피너·스켈레톤·빈 화면)로 표현한다. 단어마다 쓰인 이름 예시는 01-vocabulary에 있다.

| 단어 | 언제 |
|---|---|
| pending | 요청은 보냈고 결과를 기다리는 동안 |
| loading | 데이터를 가져오는 동안. 스피너·스켈레톤 |
| empty | 목록·검색 결과가 비었을 때 빈 화면 안내 |

### 04. Typography (글자)

예정. 글자 스타일(heading·title·body·caption)을 언제 쓰는지 정리한다.

### 05. Radius (둥글기)

예정. s·m·l·full을 어떤 부품에 쓰는지 정리한다.

### 06. Examples (함께 쓰는 예)

| 경우 | 변수 조합 |
|---|---|
| 주요 버튼 | • color/bg/brand/default (hover · pressed)<br>• color/text/on-brand/default<br>• radius/m<br>• spacing/padding/m |
| 비활성 버튼 | • color/bg/base/disabled<br>• color/text/disabled |
| 입력창 포커스 | • color/border/focus<br>• border-width/focus |
| 입력창 읽기 전용 | • color/bg/base/read-only<br>• color/text/default (흐리게 하지 않음) |
| 입력창 오류 | • color/border/status/danger/default<br>• border-width/strong<br>• 아래 메시지 color/text/status/danger/default |
| 카드 | • color/bg/base/default<br>• color/border/subtle/default<br>• radius/l<br>• spacing/padding/l |

## 05-ai-operation · AI Operation (AI 작업 절차)

AI가 변수를 만들고, 화면에 연결하고, 고치고, 검증하는 순서. 새 규칙을 정하지 않고, 앞 문서의 확정 규칙을 실행 순서로 정리한다.

### 01. Create (만들기)

| 단계 | 할 일 | 상태 |
|---|---|---|
| 1 | 요청에서 목적, 쓰일 화면 요소, 값이 바뀌는 이유를 찾는다 | 확정 |
| 2 | 같은 뜻의 변수가 이미 있는지 이름과 설명 칸으로 찾는다. 있으면 새로 만들지 않는다 | 확정 |
| 3 | 필요한 단어와 규칙이 모두 확정인지 확인한다 | 확정 |
| 4 | 컬렉션을 고른다 (02-variable-structure › Rules). 이유가 둘 이상이면 멈추고 묻는다 | 확정 |
| 5 | 타입을 고른다 (02-variable-structure › Variable types) | 확정 |
| 6 | 이름 공식과 사전 단어로 이름을 짓고, 같은 이름이 없는지 확인한다 | 확정 |
| 7 | 가리킬 primitive가 있는지, 타입이 같은지 확인한다 | 확정 |
| 8 | Scope와 설명 칸을 정한다 (02-variable-structure › Scope, 03-naming › Description) | 확정 |
| 9 | 만들 내용을 요약해 보여 주고, 승인받은 뒤 만든다 | 확정 |
| 10 | 05-ai-operation › Validation으로 검증한다 | 확정 |

### 02. Connect (연결하기)

| 단계 | 할 일 | 상태 |
|---|---|---|
| 1 | 연결할 속성(채우기, 글자 색, 간격 등)을 확인한다 | 확정 |
| 2 | primitive가 아닌 semantic · theme · responsive에서 후보를 찾는다 | 확정 |
| 3 | 설명 칸과 04-usage의 기준이 화면 상황에 맞는지 확인한다 | 확정 |
| 4 | 속성과 Scope가 맞는지, 프레임의 theme · responsive 모드가 맞는지 확인한다 | 확정 |
| 5 | 바꿀 연결을 보여 주고, 승인받은 뒤 연결한다 | 확정 |

### 03. Update (고치기·지우기)

| 번호 | 규칙 | 상태 |
|---|---|---|
| 1 | 고치기 전에 그 변수를 쓰는 레이어 · 컴포넌트 · 변수를 확인한다 | 확정 |
| 2 | 고치거나 지우기 전에 바꿀 내용과 영향받는 곳을 보여 주고, 승인받은 뒤 진행한다 | 확정 |
| 3 | 이름을 바꿀 때는 새 이름과 다시 연결할 계획을 먼저 보여 준다 | 확정 |
| 4 | 컬렉션을 옮길 때는 새로 만들고 다시 연결한다 (02-variable-structure › Rules 6) | 확정 |
| 5 | 쓰는 곳이 남아 있거나 확인할 수 없으면 지우지 않고 묻는다 | 확정 |

### 04. Exceptions (예외 처리)

아래 경우에는 스스로 만들지 않고 멈춘다.

| 경우 | AI 행동 | 상태 |
|---|---|---|
| 사전에 없는 단어가 필요함 | 단어 추가를 제안하고 승인을 기다린다 | 확정 |
| 확정 규칙끼리 부딪힘 | 부딪히는 위치와 대안을 보여 주고 멈춘다 | 확정 |
| 제안 · 미정 · 예정 규칙이 필요함 | 상태를 알리고 결정을 요청한다 | 확정 |
| 컬렉션을 하나로 정할 수 없음 | 바뀌는 이유를 설명하고 묻는다 | 확정 |
| 같은 뜻의 변수가 여럿 있음 | 후보와 쓰는 곳을 보여 주고 고르게 한다 | 확정 |
| 가리킬 변수가 없거나 타입이 다름 | 만들기 · 연결을 멈춘다. 가리킬 primitive가 없으면 값을 지어내지 않고, 필요한 primitive 이름과 값을 제안해 확인받는다 | 확정 |

### 05. Validation (검증 목록)

만들기 · 고치기 · 연결이 끝나면 확인한다. 결과는 통과 · 실패 · 확인 필요로 보고하고, 실패나 확인 필요가 남으면 완료로 쓰지 않는다.

| 묶음 | 확인할 것 | 상태 |
|---|---|---|
| 이름 | • 모든 단어가 사전에 있는가<br>• 이름 공식의 순서와 맞는가<br>• 소문자 · - · _ 표기가 맞는가<br>• 같은 이름이나 같은 뜻의 변수가 없는가 | 확정 |
| 구조 | • 컬렉션을 고른 이유가 값이 바뀌는 이유와 맞는가<br>• 타입이 값의 종류와 맞는가<br>• Scope가 표와 같은가<br>• primitive를 화면에 직접 연결하지 않았는가 | 확정 |
| 값 | • 가리키는 변수가 있고 타입이 같은가<br>• 모든 모드에 값이 있는가 | 확정 |
| 쓰임 | • 설명 칸과 화면 쓰임이 맞는가<br>• 색만으로 상태를 전하지 않는가 | 확정 |
| 보고 | • 만들기 · 고치기 · 지우기 전에 승인받았는가<br>• 미정 · 예정을 확정처럼 쓰지 않았는가 | 확정 |

## changelog · Changelog (변경 기록)

확정된 규칙이 바뀔 때 버전, 날짜, 바뀐 것, 이유를 적는다.

### 01. History (기록)

| 버전 | 날짜 | 바뀐 것 | 이유 |
|---|---|---|---|
| v0.1 | 2026-12-03 | 처음 작성 | - |
| v0.1 | 2026-12-05 | • 8·4배수 규칙 추가(02 Rules 10). 간격 2와 spacing/gap/2xs 삭제, 줄 높이를 4의 배수로 바꿈<br>• height를 responsive로 확정(02 Rules 11)<br>• icon(color/icon/default)·read-only·효과 스타일 shadow 확정<br>• 명암비 4.5:1 미달 색 수정: 라이트 상태 글자 4종을 60 단계로, 다크 주요 버튼 바탕을 primary 50으로. warning/60 새로 추가 | 파운데이션·컴포넌트 1차 구축, 명암비 검토(GPT) |
