import re,os,sys
root=sys.argv[1] if len(sys.argv)>1 else '.'; os.chdir(root)
pages=set(); files=set(); md=[]
for dp,dn,fn in os.walk('.'):
    dn[:]=[d for d in dn if not d.startswith(('.','_'))]
    for f in fn:
        rel=os.path.relpath(os.path.join(dp,f),'.').replace(os.sep,'/')
        if '/' not in rel and re.match(r'^(TODO_|PLACEMENT|HANDOVER|README)',f): continue
        files.add('/'+rel)
        if f.endswith('.md'):
            md.append(rel); d,n=os.path.split(rel)
            if n=='index.md': pages.add('/'+d+'/' if d else '/'); pages.add('/'+(d+'/' if d else '')+'index.html')
            else: pages.add('/'+(d+'/' if d else '')+n[:-3]+'.html')
problems=0; seen=set()
for f in sorted(md):
    s=open(f,encoding='utf-8').read(); lines=s.split('\n')
    if lines[0]!='---': continue  # no front matter: GitHub Pages renders it anyway
    m=re.search(r'^title: (.*)$',s,re.M)
    if m and ': ' in m.group(1) and not m.group(1).startswith('"'): print(f,'title colon');problems+=1
    body=s.split('---',2)[2]
    uses=set(re.findall(r'\[\^([^\]]+)\](?!:)',body)); defs=set(re.findall(r'^\[\^([^\]]+)\]:',body,re.M))
    for u in uses-defs: print(f,'undefined fn',u);problems+=1
    for u in defs-uses: print(f,'unused fn',u);problems+=1
    for l in re.findall(r'(?:\]\(|href="|src=")(/[^)"\s]*)',body):
        l=l.split('#')[0].split('?')[0]
        if l.startswith('/assets') or l in pages or l in files or l=='/' or l=='': continue
        print(f,'broken link',l);problems+=1
    for rf in re.findall(r'^  - (/\S+)$',s.split('---')[1],re.M) if 'redirect_from' in s.split('---')[1] else []:
        if rf in pages: print(f,'redirect shadows real page',rf);problems+=1
        if rf in seen: print(f,'duplicate redirect',rf);problems+=1
        seen.add(rf)
print('problems',problems)
