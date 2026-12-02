import csv,subprocess,io,difflib,re,sys
old=list(csv.DictReader(io.StringIO(subprocess.check_output(['git','show','main:checklist.csv'],text=True))))
new=list(csv.DictReader(open('checklist.csv')))
M={0:[20],1:[21,9,4],2:[3],3:[93],4:[10],5:[12],6:[13],7:[15],8:[23],9:[87],10:[19,81],11:[82],12:[83],13:[84],14:[85],15:[86],
16:[0],17:[1],18:[2],19:[76],20:[77],21:[97],22:[98],23:[99],24:[78,43],25:[79],26:[80],27:[67],28:[72],29:[68],30:[69],31:[70],32:[71],
33:[74],34:[75],35:[73],36:[60],37:[61],38:[34],39:[22,33],40:[],41:[100],42:[38],43:[39],44:[40],45:[],46:[37],47:[24,30],48:[25,31],
49:[26,32],50:[27],51:[11],52:[28],53:[42],54:[8],55:[29],56:[5],57:[36],58:[47],59:[41],60:[44],61:[45],62:[46],63:[48],64:[49],
65:[50,55,53],66:[52],67:[54],68:[56],69:[94],70:[89],71:[90,91,35,16],72:[92],73:[88],74:[95],75:[7],76:[96],77:[6],78:[62],79:[63],
80:[14],81:[57],82:[58],83:[59],84:[64],85:[65],86:[17],87:[18],88:[66]}
used={o for v in M.values() for o in v}
dropped=[i for i in range(len(old)) if i not in used]
cols=[c for c in new[0] if c not in('item','itemDefinition')]
def wd(a,b):
    a,b=a.split(),b.split(); out=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b).get_opcodes():
        if op=='equal': out+=a[i1:i2]
        else:
            if i2>i1: out.append('~~'+' '.join(a[i1:i2])+'~~')
            if j2>j1: out.append('**'+' '.join(b[j1:j2])+'**')
    return ' '.join(out)
cl=lambda s:(s or '').strip().replace('\n',' ').replace('|','\\|')
L=['# checklist.csv: main vs checklist/eval-version','',
 f'main: {len(old)} rows → branch: {len(new)} rows. Rows paired by meaning (all item names changed). Definitions: ~~removed~~ **added**.','',
 '## Summary','','| # | Old item(s) (main) | New item (branch) |','|---|---|---|']
for n,r in enumerate(new):
    L.append(f"| {n+1} | {'; '.join(cl(old[o]['item']) or f'(blank row {o+2})' for o in M[n]) or '**NEW**'} | {cl(r['item'])} |")
L+=['','## Old rows dropped (no counterpart on branch)','']
for o in dropped: L.append(f"- **{cl(old[o]['item'])}** ({cl(old[o]['subCategory'])}): {cl(old[o]['itemDefinition'])}")
L+=['','## Details','']
for n,r in enumerate(new):
    L.append(f"### {n+1}. {cl(r['item'])}")
    if not M[n]:
        L+=['*New item, no counterpart on main.*','',f"> {cl(r['itemDefinition'])}",'']; continue
    for k,o in enumerate(M[n]):
        R=old[o]; tag='' if len(M[n])==1 else (' (primary)' if k==0 else ' (merged in)')
        L.append(f"**Old: {cl(R['item']) or '(blank item)'}**{tag}  (main line {o+2})")
        L.append('');L.append('> '+(wd(cl(R['itemDefinition']),cl(r['itemDefinition'])) if k==0 else f"OLD: {cl(R['itemDefinition'])}"));L.append('')
        if k==0:
            ch=[(c,cl(R.get(c)),cl(r.get(c))) for c in cols if cl(R.get(c))!=cl(r.get(c))]
            if ch:
                L+=['| column | main | branch |','|---|---|---|']+[f"| {c} | {a} | {b} |" for c,a,b in ch]+['']
open(sys.argv[1],'w').write('\n'.join(L))
# side-by-side CSV
with open(sys.argv[2],'w',newline='') as f:
    w=csv.writer(f); w.writerow(['newRow','oldRows','oldItem','newItem','oldDefinition','newDefinition','otherColumnsChanged'])
    for n,r in enumerate(new):
        R=old[M[n][0]] if M[n] else {}
        w.writerow([n+2,';'.join(str(o+2) for o in M[n]),' || '.join(old[o]['item'] for o in M[n]),r['item'],
          '\n---\n'.join(old[o]['itemDefinition'] for o in M[n]),r['itemDefinition'],
          ', '.join(c for c in cols if R and cl(R.get(c))!=cl(r.get(c)))])
    for o in dropped: w.writerow(['',o+2,old[o]['item'],'(dropped)',old[o]['itemDefinition'],'',''])
print('dropped:',[old[o]['item'] for o in dropped])
