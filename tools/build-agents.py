import json,sys
d=json.load(open(sys.argv[1]))
m=d['meta']
L=[]
L.append(f"# {m['kit']} 토큰 규칙 (Token Docs {m['version']})\n")
L.append("> 이 파일은 `docs.json`에서 자동으로 만든다. 직접 고치지 말고 `docs.json`을 고친 뒤 다시 만든다.\n")
L.append("## AI 작업 지침\n")
L.append("- 피그마 변수(토큰)를 만들거나, 이름을 짓거나, 화면에 연결할 때는 이 문서의 규칙을 따른다.")
L.append("- 상태가 **확정**인 규칙만 따른다. **제안 · 미정 · 예정**은 아직 정해지지 않은 것이므로, 쓰기 전에 사람에게 확인한다.")
L.append("- **쓰지 않음** 단어는 이름에 쓰지 않고 '대신 쓰는 말'을 쓴다.")
L.append("- 규칙이 서로 부딪히면 `05 Doc Guide › Sort order`를 따른다.")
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
        for e in doc['toc']: L.append(f"- **{e['title']}** — 역할: {e['role']} / 언제: {e['when']}")
        L.append(""); continue
    L.append(f"## {doc['title']}\n")
    if doc.get('description'): L.append(doc['description']+"\n")
    for s in doc['sections']:
        if s.get('title'): L.append(f"{'####' if s.get('sub') else '###'} {s['title']}\n")
        if s.get('note'): L.append(s['note']+"\n")
        if s.get('flow'): L.append(' → '.join(s['flow'])+"\n")
        if s.get('table'): L.append(table(s['table']['cols'],s['table']['rows']))
        if s.get('vocab'): L.append(table(doc['vocabCols'],s['vocab']))
open(sys.argv[2],'w').write('\n'.join(L))
