# 00 UI Kit 피그마 변수 목록 (v0.1)

> 피그마 파일에 실제로 등록된 변수를 그대로 뽑은 목록이다. 직접 고치지 않는다. 피그마 변수를 바꾼 뒤 다시 뽑는다. 규칙은 `AGENTS.md`를 따른다.

## AI 작업 지침

- 변수를 고르거나 새로 만들기 전에 이 목록에서 같은 뜻의 변수가 이미 있는지 먼저 찾는다 (`05-ai-operation › Create` 2단계).
- 이 목록과 피그마 파일이 다르면 피그마 파일이 맞다. 다른 점을 사람에게 알린다.
- 화면·컴포넌트에는 semantic · theme · responsive만 연결한다. primitive는 값 확인용이다.
- 뽑은 날짜: 2026-12-05 (파운데이션·컴포넌트 1차 구축과 명암비 수정 반영 후) · 피그마 파일: https://www.figma.com/design/WzizonLf0iiRRbBYNOVk8n

## 요약

| 컬렉션 | 모드 | 변수 수 |
|---|---|---|
| primitive | value | 106 |
| semantic | value | 21 |
| theme | light · dark | 44 |
| responsive | pc · tablet · mobile · wide | 44 |
| 합계 | - | 215 |

텍스트 스타일 8개 · 효과 스타일 3개. Scope는 `02-variable-structure › Scope` 표와 모두 같다(문서에 없는 `grid/columns`만 GAP이 켜져 있음).

## primitive

실제 값 창고. Scope는 모두 꺼져 있고 설명 칸은 비워 둔다.

| 이름 | 타입 | 값 |
|---|---|---|
| `width/360` | FLOAT | 360 |
| `width/768` | FLOAT | 768 |
| `width/1280` | FLOAT | 1280 |
| `width/1440` | FLOAT | 1440 |
| `width/1920` | FLOAT | 1920 |
| `columns/4` | FLOAT | 4 |
| `columns/8` | FLOAT | 8 |
| `columns/12` | FLOAT | 12 |
| `spacing/4` | FLOAT | 4 |
| `spacing/8` | FLOAT | 8 |
| `spacing/12` | FLOAT | 12 |
| `spacing/16` | FLOAT | 16 |
| `spacing/20` | FLOAT | 20 |
| `spacing/24` | FLOAT | 24 |
| `spacing/32` | FLOAT | 32 |
| `spacing/40` | FLOAT | 40 |
| `spacing/48` | FLOAT | 48 |
| `spacing/64` | FLOAT | 64 |
| `spacing/80` | FLOAT | 80 |
| `color/primary/5` | COLOR | #ecf2fe |
| `color/primary/10` | COLOR | #d8e5fd |
| `color/primary/20` | COLOR | #b1cefb |
| `color/primary/30` | COLOR | #86aff9 |
| `color/primary/40` | COLOR | #4c87f6 |
| `color/primary/50` | COLOR | #256ef4 |
| `color/primary/60` | COLOR | #0b50d0 |
| `color/primary/70` | COLOR | #083891 |
| `color/primary/80` | COLOR | #052561 |
| `color/primary/90` | COLOR | #03163a |
| `color/secondary/5` | COLOR | #eef2f7 |
| `color/secondary/10` | COLOR | #d6e0eb |
| `color/secondary/20` | COLOR | #bacbde |
| `color/secondary/30` | COLOR | #90b0d5 |
| `color/secondary/40` | COLOR | #6b96c7 |
| `color/secondary/50` | COLOR | #346fb2 |
| `color/secondary/60` | COLOR | #1c589c |
| `color/secondary/70` | COLOR | #063a74 |
| `color/secondary/80` | COLOR | #052b57 |
| `color/secondary/90` | COLOR | #031f3f |
| `color/gray/0` | COLOR | #ffffff |
| `color/gray/5` | COLOR | #f4f5f6 |
| `color/gray/10` | COLOR | #e6e8ea |
| `color/gray/20` | COLOR | #cdd1d5 |
| `color/gray/30` | COLOR | #b1b8be |
| `color/gray/40` | COLOR | #8a949e |
| `color/gray/50` | COLOR | #6d7882 |
| `color/gray/60` | COLOR | #58616a |
| `color/gray/70` | COLOR | #464c53 |
| `color/gray/80` | COLOR | #33363d |
| `color/gray/90` | COLOR | #1e2124 |
| `color/gray/95` | COLOR | #131416 |
| `color/gray/100` | COLOR | #000000 |
| `color/danger/5` | COLOR | #fdefec |
| `color/danger/10` | COLOR | #fcdfd9 |
| `color/danger/50` | COLOR | #de3412 |
| `color/danger/60` | COLOR | #bd2c0f |
| `color/warning/5` | COLOR | #fff3db |
| `color/warning/10` | COLOR | #ffe0a3 |
| `color/warning/30` | COLOR | #ffb114 |
| `color/warning/50` | COLOR | #9e6a00 |
| `color/success/5` | COLOR | #eaf6ec |
| `color/success/10` | COLOR | #d8eedd |
| `color/success/50` | COLOR | #228738 |
| `color/success/60` | COLOR | #267337 |
| `color/info/5` | COLOR | #e7f4fe |
| `color/info/10` | COLOR | #d3ebfd |
| `color/info/50` | COLOR | #0b78cb |
| `color/info/60` | COLOR | #096ab3 |
| `typo/family/pretendard` | STRING | Pretendard |
| `typo/size/12` | FLOAT | 12 |
| `typo/size/14` | FLOAT | 14 |
| `typo/size/16` | FLOAT | 16 |
| `typo/size/18` | FLOAT | 18 |
| `typo/size/20` | FLOAT | 20 |
| `typo/size/24` | FLOAT | 24 |
| `typo/size/28` | FLOAT | 28 |
| `typo/size/32` | FLOAT | 32 |
| `typo/weight/400` | FLOAT | 400 |
| `typo/weight/500` | FLOAT | 500 |
| `typo/weight/600` | FLOAT | 600 |
| `typo/weight/700` | FLOAT | 700 |
| `typo/line-height/20` | FLOAT | 20 |
| `typo/line-height/24` | FLOAT | 24 |
| `typo/line-height/28` | FLOAT | 28 |
| `typo/line-height/36` | FLOAT | 36 |
| `typo/line-height/40` | FLOAT | 40 |
| `typo/line-height/44` | FLOAT | 44 |
| `typo/letter-spacing/0` | FLOAT | 0 |
| `typo/letter-spacing/-0_25` | FLOAT | -0.25 |
| `typo/letter-spacing/-0_5` | FLOAT | -0.5 |
| `typo/letter-spacing/-0_75` | FLOAT | -0.75 |
| `typo/letter-spacing/-1` | FLOAT | -1 |
| `typo/letter-spacing/-2` | FLOAT | -2 |
| `radius/0` | FLOAT | 0 |
| `radius/4` | FLOAT | 4 |
| `radius/8` | FLOAT | 8 |
| `radius/12` | FLOAT | 12 |
| `radius/full` | FLOAT | 9999 |
| `border-width/1` | FLOAT | 1 |
| `border-width/2` | FLOAT | 2 |
| `border-width/3` | FLOAT | 3 |
| `height/32` | FLOAT | 32 |
| `height/40` | FLOAT | 40 |
| `height/48` | FLOAT | 48 |
| `height/56` | FLOAT | 56 |
| `color/warning/60` | COLOR | #8a5c00 |

## semantic

모드가 없어 바뀌지 않는 용도 값.

| 이름 | 타입 | Scope | 가리키는 변수 | 설명 |
|---|---|---|---|---|
| `breakpoint/mobile` | FLOAT | 모두 끔 | `width/360` | 모바일 화면의 기준 너비. 화면 프레임 너비를 정할 때 참고하며, 요소에 직접 연결하지 않는다 |
| `breakpoint/tablet` | FLOAT | 모두 끔 | `width/768` | 태블릿 화면의 기준 너비. 화면 프레임 너비를 정할 때 참고하며, 요소에 직접 연결하지 않는다 |
| `breakpoint/pc` | FLOAT | 모두 끔 | `width/1280` | PC 화면의 기준 너비. 화면 프레임 너비를 정할 때 참고하며, 요소에 직접 연결하지 않는다 |
| `breakpoint/wide` | FLOAT | 모두 끔 | `width/1920` | 큰 화면의 기준 너비. 화면 프레임 너비를 정할 때 참고하며, 요소에 직접 연결하지 않는다 |
| `spacing/gap/xs` | FLOAT | `GAP` | `spacing/4` | 아주 가까운 요소 사이 간격. 라벨과 입력창, 제목과 부제 사이 |
| `spacing/gap/s` | FLOAT | `GAP` | `spacing/8` | 가까운 요소 사이 간격. 버튼 안 아이콘과 글자 사이 |
| `spacing/gap/m` | FLOAT | `GAP` | `spacing/12` | 보통 요소 사이 간격. 목록 항목, 나란한 버튼 사이 |
| `spacing/gap/l` | FLOAT | `GAP` | `spacing/16` | 먼 요소 사이 간격. 카드 안 묶음과 묶음 사이 |
| `spacing/gap/xl` | FLOAT | `GAP` | `spacing/24` | 가장 먼 요소 사이 간격. 카드와 카드, 폼 묶음 사이. 구역 사이는 spacing/section |
| `spacing/padding/xs` | FLOAT | `GAP` | `spacing/8` | 가장 좁은 안쪽 여백. 태그·배지 안 |
| `spacing/padding/s` | FLOAT | `GAP` | `spacing/12` | 좁은 안쪽 여백. 작은 버튼·작은 입력창 안 |
| `spacing/padding/m` | FLOAT | `GAP` | `spacing/16` | 기본 안쪽 여백. 버튼·입력창 안 |
| `spacing/padding/l` | FLOAT | `GAP` | `spacing/20` | 넓은 안쪽 여백. 카드·모달 안 |
| `spacing/padding/xl` | FLOAT | `GAP` | `spacing/24` | 가장 넓은 안쪽 여백. 큰 카드·패널 안 |
| `radius/s` | FLOAT | `CORNER_RADIUS` | `radius/4` | 작은 둥글기. 태그·체크박스 |
| `radius/m` | FLOAT | `CORNER_RADIUS` | `radius/8` | 기본 둥글기. 버튼·입력창 |
| `radius/l` | FLOAT | `CORNER_RADIUS` | `radius/12` | 큰 둥글기. 카드·모달 |
| `radius/full` | FLOAT | `CORNER_RADIUS` | `radius/full` | 끝까지 둥글게. 원형 아이콘 버튼·알약 모양 배지 |
| `border-width/default` | FLOAT | `STROKE_FLOAT` | `border-width/1` | 기본 테두리 두께. 입력창·카드 테두리 |
| `border-width/strong` | FLOAT | `STROKE_FLOAT` | `border-width/2` | 강조 테두리 두께. 선택 표시, 입력 오류 테두리 |
| `border-width/focus` | FLOAT | `STROKE_FLOAT` | `border-width/3` | 포커스 링 두께. color/border/focus와 함께 쓴다 |

## theme

테마(밝기)에 따라 바뀌는 색. 모드: light (기본) · dark.

| 이름 | Scope | light | dark | 설명 |
|---|---|---|---|---|
| `color/bg/base/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/0` | `color/gray/95` | 페이지·카드의 기본 바탕. 옅게 구분할 때는 color/bg/base/subtle/default |
| `color/bg/base/subtle/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/5` | `color/gray/90` | 기본 바탕과 살짝 구분되는 바탕. 표 머리 행, 구역 구분. 선택 표시에는 color/bg/base/selected |
| `color/bg/base/hover` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/5` | `color/gray/90` | 기본 바탕 요소에 마우스를 올렸을 때. 목록 행·메뉴 항목 (PC 전용) |
| `color/bg/base/pressed` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/10` | `color/gray/80` | 기본 바탕 요소를 누르는 동안. 목록 행·메뉴 항목 |
| `color/bg/base/disabled` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/10` | `color/gray/80` | 쓸 수 없는 요소의 바탕(흐리게). 값은 보이고 수정만 막을 때는 쓰지 않는다 |
| `color/bg/base/selected` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/5` | `color/primary/90` | 선택된 항목의 바탕. 목록 행·메뉴·탭. 주요 행동의 바탕은 color/bg/brand/default |
| `color/bg/brand/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/50` | `color/primary/50` | 가장 중요한 행동 하나의 바탕(주요 버튼). 덜 중요하면 color/bg/neutral/default |
| `color/bg/brand/hover` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/60` | `color/primary/60` | 주요 버튼에 마우스를 올렸을 때의 바탕 (PC 전용) |
| `color/bg/brand/pressed` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/70` | `color/primary/70` | 주요 버튼을 누르는 동안의 바탕 |
| `color/bg/brand-subtle/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/5` | `color/primary/90` | 옅은 브랜드 바탕. 선택된 항목 강조, 태그·배지 바탕. 주요 버튼에는 color/bg/brand/default |
| `color/bg/brand-subtle/hover` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/10` | `color/primary/80` | 옅은 브랜드 바탕 요소에 마우스를 올렸을 때 (PC 전용) |
| `color/bg/brand-subtle/pressed` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/primary/20` | `color/primary/70` | 옅은 브랜드 바탕 요소를 누르는 동안 |
| `color/bg/neutral/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/30` | `color/gray/70` | 덜 중요한 요소의 바탕. 보조 버튼, 기본 배지. 가장 중요한 행동에는 color/bg/brand/default |
| `color/bg/neutral/hover` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/40` | `color/gray/60` | 보조 버튼에 마우스를 올렸을 때의 바탕 (PC 전용) |
| `color/bg/neutral/pressed` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/50` | `color/gray/50` | 보조 버튼을 누르는 동안의 바탕 |
| `color/bg/status/danger/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/danger/5` | `color/gray/90` | 오류·위험 알림 상자의 옅은 바탕. 글자는 color/text/status/danger/default. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/bg/status/warning/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/warning/5` | `color/gray/90` | 주의 알림 상자의 옅은 바탕. 글자는 color/text/status/warning/default. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/bg/status/success/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/success/5` | `color/gray/90` | 성공·완료 알림 상자의 옅은 바탕. 글자는 color/text/status/success/default. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/bg/status/info/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/info/5` | `color/gray/90` | 안내 알림 상자의 옅은 바탕. 글자는 color/text/status/info/default. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/bg/inverse/default` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/90` | `color/gray/0` | 밝은 화면 위 어두운 면. 툴팁·토스트. 위에 올리는 글자는 color/text/inverse/default |
| `color/text/default` | `TEXT_FILL` | `color/gray/90` | `color/gray/5` | 제목·본문의 기본 글자. 보조 설명은 color/text/sub/default |
| `color/text/sub/default` | `TEXT_FILL` | `color/gray/60` | `color/gray/30` | 중요도 2순위 글자. 보조 설명. 힌트·날짜는 color/text/muted/default |
| `color/text/muted/default` | `TEXT_FILL` | `color/gray/50` | `color/gray/40` | 중요도 3순위 글자. 힌트·날짜·입력 안내 문구. 쓸 수 없는 요소의 글자는 color/text/disabled |
| `color/text/disabled` | `TEXT_FILL` | `color/gray/40` | `color/gray/60` | 쓸 수 없는 요소의 글자(흐리게). 명암비 기준 예외. 값은 보이고 수정만 막을 때는 쓰지 않는다 |
| `color/text/brand/default` | `TEXT_FILL` | `color/primary/50` | `color/primary/30` | 브랜드 색 글자. 링크·강조 문구. 브랜드 바탕 위 글자는 color/text/on-brand/default |
| `color/text/brand/strong/default` | `TEXT_FILL` | `color/primary/60` | `color/primary/20` | 더 진한 브랜드 글자. 브랜드 글자보다 더 강조해야 할 때 |
| `color/text/on-brand/default` | `TEXT_FILL` | `color/gray/0` | `color/gray/0` | 브랜드 바탕(color/bg/brand/*) 위의 글자·아이콘. 주요 버튼 글자 |
| `color/text/inverse/default` | `TEXT_FILL` | `color/gray/0` | `color/gray/90` | 어두운 면(color/bg/inverse/default) 위의 글자. 툴팁·토스트 글자 |
| `color/text/status/danger/default` | `TEXT_FILL` | `color/danger/60` | `color/danger/10` | 오류 메시지·위험 문구의 글자. 입력창 오류 메시지에 쓴다. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/text/status/warning/default` | `TEXT_FILL` | `color/warning/60` | `color/warning/30` | 주의 문구의 글자. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/text/status/success/default` | `TEXT_FILL` | `color/success/60` | `color/success/10` | 성공·완료 문구의 글자. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/text/status/info/default` | `TEXT_FILL` | `color/info/60` | `color/info/10` | 안내 문구의 글자. 색만으로 뜻을 전하지 않고 아이콘·글자를 함께 쓴다 |
| `color/border/default` | `STROKE_COLOR` | `color/gray/30` | `color/gray/70` | 기본 테두리. 입력창 테두리. 옅게 구분할 때는 color/border/subtle/default |
| `color/border/subtle/default` | `STROKE_COLOR` | `color/gray/10` | `color/gray/80` | 옅은 테두리. 카드 테두리, 표의 줄 구분. 입력창에는 color/border/default |
| `color/border/strong/default` | `STROKE_COLOR` | `color/gray/80` | `color/gray/30` | 진한 테두리. 강조 테두리, 선택 표시 |
| `color/border/disabled` | `STROKE_COLOR` | `color/gray/20` | `color/gray/80` | 쓸 수 없는 요소의 테두리(흐리게) |
| `color/border/brand/default` | `STROKE_COLOR` | `color/primary/50` | `color/primary/40` | 브랜드 색 테두리. 선택된 항목 테두리. 키보드 포커스에는 color/border/focus |
| `color/border/focus` | `STROKE_COLOR` | `color/primary/30` | `color/primary/30` | 키보드 포커스 링. border-width/focus와 함께 쓴다. 선택 표시에는 color/border/brand/default |
| `color/border/status/danger/default` | `STROKE_COLOR` | `color/danger/50` | `color/danger/50` | 입력 오류 상태의 테두리. 입력창 오류처럼 강조할 때는 border-width/strong과 함께 쓴다 |
| `color/border/status/warning/default` | `STROKE_COLOR` | `color/warning/50` | `color/warning/50` | 주의 상태의 테두리. 알림 상자 테두리 |
| `color/border/status/success/default` | `STROKE_COLOR` | `color/success/50` | `color/success/50` | 성공 상태의 테두리. 알림 상자 테두리 |
| `color/border/status/info/default` | `STROKE_COLOR` | `color/info/50` | `color/info/50` | 안내 상태의 테두리. 알림 상자 테두리 |
| `color/icon/default` | `SHAPE_FILL`<br>`STROKE_COLOR` | `color/gray/100` | `color/gray/0` | 아이콘 기본 색(검정). 브랜드 바탕 위 아이콘은 color/text/on-brand/default |
| `color/bg/base/read-only` | `FRAME_FILL`<br>`SHAPE_FILL` | `color/gray/5` | `color/gray/90` | 값은 또렷하게 보이고 수정만 막는 입력창의 바탕. 쓸 수 없는 요소는 color/bg/base/disabled |

## responsive

화면 크기에 따라 바뀌는 값. 모드: pc (기본) · tablet · mobile · wide.

| 이름 | 타입 | Scope | pc | tablet | mobile | wide | 설명 |
|---|---|---|---|---|---|---|---|
| `grid/columns` | FLOAT | `GAP` | `columns/12` | `columns/8` | `columns/4` | `columns/12` | 그리드 칸 수. 화면이 작아질수록 칸 수가 줄어든다 (pc·wide → tablet → mobile) |
| `grid/gutter` | FLOAT | `GAP` | `spacing/24` | `spacing/16` | `spacing/16` | `spacing/24` | 칸과 칸 사이 간격. 화면이 작아질수록 좁아진다 |
| `grid/margin` | FLOAT | `GAP` | `spacing/40` | `spacing/24` | `spacing/16` | `spacing/40` | 화면 가장자리 바깥 여백. 화면이 작아질수록 좁아진다 |
| `grid/content-width` | FLOAT | `WIDTH_HEIGHT` | `width/1280` | `width/768` | `width/360` | `width/1440` | 내용 최대 너비. 화면 모드마다 그 화면의 기준 너비를 따르고, wide에서는 내용이 가운데에 모인다 |
| `spacing/page` | FLOAT | `GAP` | `spacing/80` | `spacing/64` | `spacing/40` | `spacing/80` | 페이지 위아래 여백. 화면이 작아질수록 좁아진다 |
| `spacing/section/s` | FLOAT | `GAP` | `spacing/32` | `spacing/24` | `spacing/20` | `spacing/32` | 좁은 구역 사이 간격. 화면이 작아질수록 좁아진다 |
| `spacing/section/m` | FLOAT | `GAP` | `spacing/40` | `spacing/32` | `spacing/24` | `spacing/40` | 기본 구역 사이 간격. 화면이 작아질수록 좁아진다 |
| `spacing/section/l` | FLOAT | `GAP` | `spacing/64` | `spacing/48` | `spacing/32` | `spacing/64` | 넓은 구역 사이 간격. 화면이 작아질수록 좁아진다 |
| `typo/family/sans` | STRING | `FONT_FAMILY` | `typo/family/pretendard` | `typo/family/pretendard` | `typo/family/pretendard` | `typo/family/pretendard` | 기본 글꼴(고딕 계열). 화면 크기에 따라 바뀌지 않는다 |
| `typo/heading-1/size` | FLOAT | `FONT_SIZE` | `typo/size/32` | `typo/size/28` | `typo/size/24` | `typo/size/32` | 페이지 제목(가장 큰 제목)의 글자 크기. 태블릿·모바일로 갈수록 한 단계씩 작아진다 |
| `typo/heading-1/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/44` | `typo/line-height/40` | `typo/line-height/36` | `typo/line-height/44` | 페이지 제목(가장 큰 제목)의 줄 높이. 글자 크기에 맞춰 작아진다 |
| `typo/heading-1/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/700` | `typo/weight/700` | `typo/weight/700` | `typo/weight/700` | 페이지 제목(가장 큰 제목)의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/heading-1/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/-0_75` | `typo/letter-spacing/-0_75` | `typo/letter-spacing/-0_75` | `typo/letter-spacing/-0_75` | 페이지 제목(가장 큰 제목)의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/heading-2/size` | FLOAT | `FONT_SIZE` | `typo/size/28` | `typo/size/24` | `typo/size/20` | `typo/size/28` | 구역 제목의 글자 크기. 태블릿·모바일로 갈수록 한 단계씩 작아진다 |
| `typo/heading-2/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/40` | `typo/line-height/36` | `typo/line-height/28` | `typo/line-height/40` | 구역 제목의 줄 높이. 글자 크기에 맞춰 작아진다 |
| `typo/heading-2/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/700` | `typo/weight/700` | `typo/weight/700` | `typo/weight/700` | 구역 제목의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/heading-2/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/-0_5` | `typo/letter-spacing/-0_5` | `typo/letter-spacing/-0_5` | `typo/letter-spacing/-0_5` | 구역 제목의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/heading-3/size` | FLOAT | `FONT_SIZE` | `typo/size/24` | `typo/size/20` | `typo/size/18` | `typo/size/24` | 소제목의 글자 크기. 태블릿·모바일로 갈수록 한 단계씩 작아진다 |
| `typo/heading-3/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/36` | `typo/line-height/28` | `typo/line-height/28` | `typo/line-height/36` | 소제목의 줄 높이. 글자 크기에 맞춰 작아진다 |
| `typo/heading-3/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/700` | `typo/weight/700` | `typo/weight/700` | `typo/weight/700` | 소제목의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/heading-3/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/-0_5` | `typo/letter-spacing/-0_5` | `typo/letter-spacing/-0_5` | `typo/letter-spacing/-0_5` | 소제목의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/title/size` | FLOAT | `FONT_SIZE` | `typo/size/20` | `typo/size/20` | `typo/size/20` | `typo/size/20` | 카드·모달 제목의 글자 크기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/title/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/600` | `typo/weight/600` | `typo/weight/600` | `typo/weight/600` | 카드·모달 제목의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/title/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/28` | `typo/line-height/28` | `typo/line-height/28` | `typo/line-height/28` | 카드·모달 제목의 줄 높이. 화면 크기에 따라 바뀌지 않는다 |
| `typo/title/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/-0_25` | `typo/letter-spacing/-0_25` | `typo/letter-spacing/-0_25` | `typo/letter-spacing/-0_25` | 카드·모달 제목의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-l/size` | FLOAT | `FONT_SIZE` | `typo/size/18` | `typo/size/18` | `typo/size/18` | `typo/size/18` | 큰 본문의 글자 크기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-l/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | 큰 본문의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-l/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/28` | `typo/line-height/28` | `typo/line-height/28` | `typo/line-height/28` | 큰 본문의 줄 높이. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-l/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | 큰 본문의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-m/size` | FLOAT | `FONT_SIZE` | `typo/size/16` | `typo/size/16` | `typo/size/16` | `typo/size/16` | 기본 본문의 글자 크기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-m/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | 기본 본문의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-m/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/24` | `typo/line-height/24` | `typo/line-height/24` | `typo/line-height/24` | 기본 본문의 줄 높이. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-m/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | 기본 본문의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-s/size` | FLOAT | `FONT_SIZE` | `typo/size/14` | `typo/size/14` | `typo/size/14` | `typo/size/14` | 작은 본문의 글자 크기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-s/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | 작은 본문의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-s/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/24` | `typo/line-height/24` | `typo/line-height/24` | `typo/line-height/24` | 작은 본문의 줄 높이. 화면 크기에 따라 바뀌지 않는다 |
| `typo/body-s/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | 작은 본문의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `typo/caption/size` | FLOAT | `FONT_SIZE` | `typo/size/12` | `typo/size/12` | `typo/size/12` | `typo/size/12` | 보조 정보(날짜·출처)의 글자 크기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/caption/weight` | FLOAT | `FONT_WEIGHT` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | `typo/weight/400` | 보조 정보(날짜·출처)의 굵기. 화면 크기에 따라 바뀌지 않는다 |
| `typo/caption/line-height` | FLOAT | `LINE_HEIGHT` | `typo/line-height/20` | `typo/line-height/20` | `typo/line-height/20` | `typo/line-height/20` | 보조 정보(날짜·출처)의 줄 높이. 화면 크기에 따라 바뀌지 않는다 |
| `typo/caption/letter-spacing` | FLOAT | `LETTER_SPACING` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | `typo/letter-spacing/0` | 보조 정보(날짜·출처)의 자간. 화면 크기에 따라 바뀌지 않는다 |
| `height/s` | FLOAT | `WIDTH_HEIGHT` | `height/32` | `height/40` | `height/40` | `height/32` | 작은 높이. 작은 버튼·태그·작은 입력창. 손가락으로 누르기 쉽게 태블릿·모바일에서 한 단계 커진다 |
| `height/m` | FLOAT | `WIDTH_HEIGHT` | `height/40` | `height/48` | `height/48` | `height/40` | 기본 높이. 버튼·입력창·셀렉트. 손가락으로 누르기 쉽게 태블릿·모바일에서 한 단계 커진다 |
| `height/l` | FLOAT | `WIDTH_HEIGHT` | `height/48` | `height/56` | `height/56` | `height/48` | 큰 높이. 강조 버튼·큰 입력창. 손가락으로 누르기 쉽게 태블릿·모바일에서 한 단계 커진다 |

## 텍스트 스타일

글꼴 · 크기 · 굵기 · 줄 높이 · 자간이 모두 responsive 변수에 연결되어 있다.

| 이름 | 굵기 | 연결된 변수 |
|---|---|---|
| `typo/heading-1` | Bold | `typo/family/sans`<br>`typo/heading-1/size`<br>`typo/heading-1/weight`<br>`typo/heading-1/line-height`<br>`typo/heading-1/letter-spacing` |
| `typo/heading-2` | Bold | `typo/family/sans`<br>`typo/heading-2/size`<br>`typo/heading-2/weight`<br>`typo/heading-2/line-height`<br>`typo/heading-2/letter-spacing` |
| `typo/heading-3` | Bold | `typo/family/sans`<br>`typo/heading-3/size`<br>`typo/heading-3/weight`<br>`typo/heading-3/line-height`<br>`typo/heading-3/letter-spacing` |
| `typo/title` | SemiBold | `typo/family/sans`<br>`typo/title/size`<br>`typo/title/weight`<br>`typo/title/line-height`<br>`typo/title/letter-spacing` |
| `typo/body-l` | Regular | `typo/family/sans`<br>`typo/body-l/size`<br>`typo/body-l/weight`<br>`typo/body-l/line-height`<br>`typo/body-l/letter-spacing` |
| `typo/body-m` | Regular | `typo/family/sans`<br>`typo/body-m/size`<br>`typo/body-m/weight`<br>`typo/body-m/line-height`<br>`typo/body-m/letter-spacing` |
| `typo/body-s` | Regular | `typo/family/sans`<br>`typo/body-s/size`<br>`typo/body-s/weight`<br>`typo/body-s/line-height`<br>`typo/body-s/letter-spacing` |
| `typo/caption` | Regular | `typo/family/sans`<br>`typo/caption/size`<br>`typo/caption/weight`<br>`typo/caption/line-height`<br>`typo/caption/letter-spacing` |

## 효과 스타일

그림자. 지금은 검정 그림자이고 변수에는 연결되어 있지 않다(shadow 변수는 예정).

| 이름 | 아래로 | 흐림 | 진하기 | 설명 |
|---|---|---|---|---|
| `shadow/s` | 4 | 8 | 8% | 살짝 떠 있는 면. 카드 hover·드롭다운 |
| `shadow/m` | 8 | 16 | 12% | 떠 있는 면. 메뉴·툴팁·토스트 |
| `shadow/l` | 16 | 32 | 16% | 가장 위에 뜬 면. 모달 |
