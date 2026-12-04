import json,sys
d=json.load(open(sys.argv[1]))
m=d['meta']
L=[]
L.append(f"# {m['kit']} {m.get('title','')} ({m['version']})\n")
L.append(f"> 이 파일은 `{sys.argv[1]}`에서 자동으로 만든다. 직접 고치지 말고 그 파일을 고친 뒤 다시 만든다.\n")
L.append("## AI 작업 지침\n")
if m.get('title')=='Doc Guide':
    L.append("- 키트 문서(Token Docs 등)를 쓰거나 고칠 때는 이 문서의 규칙을 따른다.")
    L.append("- 상태가 **확정**인 규칙만 따른다. 확정이 아닌 것은 쓰기 전에 사람에게 확인한다.")
    L.append("- 순서를 정할 때 원칙이 서로 부딪히면 `doc-guide › Sort order`에서 번호가 앞선 원칙을 따른다.")
else:
    L.append("- 피그마 변수(토큰)를 만들거나, 이름을 짓거나, 화면에 연결할 때는 이 문서의 규칙을 따른다.")
    L.append("- 상태가 **확정**인 규칙만 그대로 따른다. **제안 · 미정 · 예정 · 쓰지 않음**은 `overview › Item status` 표의 'AI 행동' 칸을 따른다.")
    L.append("- **쓰지 않음** 단어는 이름에 쓰지 않고 '대신 쓰는 말'을 쓴다.")
    L.append("- 확정 규칙끼리 부딪히면 부딪히는 위치와 대안을 보여 주고 멈춘다 (사람에게 확인한다). `doc-guide.md › Sort order`는 문서 안의 순서를 정할 때만 쓴다.")
    L.append("- 다른 문서를 가리킬 때는 `문서 id › 섹션 이름`으로 쓴다 (예: `04-usage › Status`). 문서 id는 각 문서 제목 앞에 있다.")
    L.append("- 변수를 만들거나 연결하거나 고칠 때는 `05-ai-operation`의 순서를 따른다.")
    L.append(f"- 키트 문서(Token Docs 등)를 고칠 때는 `doc-guide.md`를 따른다.")
L.append(f"- 문서 상태: {m['state']} · 날짜: {m['date']} · 피그마 파일: https://www.figma.com/design/{m['figma']['fileKey']}\n")
def cell(v):
    if isinstance(v,dict):
        v=v.get('tag') or v.get('html') or ''
    return str(v).replace('|','\\|').replace('\n','<br>')
def table(cols,rows):
    out=['| '+' | '.join(c[0] for c in cols)+' |','|'+'---|'*len(cols)]
    for r in rows: out.append('| '+' | '.join(cell(x) for x in r)+' |')
    return '\n'.join(out)+'\n'
for doc in d['docs']:
    if doc.get('kind')=='cover': continue
    if doc['id']=='contents':
        L.append("## 목차\n")
        for e in doc['toc']: L.append(f"- `{e['page']}` **{e['title']}** — 역할: {e['role']} / 언제: {e['when']}")
        L.append(""); continue
    L.append(f"## {doc['id']} · {doc['title']}\n")
    if doc.get('description'): L.append(doc['description']+"\n")
    for s in doc['sections']:
        if s.get('title'): L.append(f"{'####' if s.get('sub') else '###'} {s['title']}\n")
        if s.get('note'): L.append(s['note']+"\n")
        if s.get('flow'): L.append(' → '.join(s['flow'])+"\n")
        if s.get('table'): L.append(table(s['table']['cols'],s['table']['rows']))
        if s.get('vocab'): L.append(table(doc['vocabCols'],s['vocab']))
open(sys.argv[2],'w').write('\n'.join(L))
