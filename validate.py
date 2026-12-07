import re,os,sys,glob
roots=['metaphysics','worldviews','perennial_philosophy','christian_mysticism','gnosticism','sant_mat','radhasoami','kabbalah','authors','buddhism','tibetan_buddhism','far_eastern_buddhism','steven_guth','anthroposophy','samkhya','advaita_vedanta','indian_philosophy','i_ching','chinese_philosophy','taoism','upanishads','chakras','islamic_esotericism','sufism','meher_baba','gurdjieff','modern_sufism','jainism','traditionalism','wilber','aurobindo','integral','unified_science','tamil_siddhas','process_philosophy','evolution','russian_cosmism','teilhard','transhumanism','posthumanism','singularity','nonduality','gurus','subtle_body','orectic','augoeides','gaia','gooch','theory_of_everything','theosophy','chakras']
allpages=set()
for d in os.listdir('.'):
    if os.path.isdir(d) and not d.startswith('.'):
        for f in glob.glob(d+'/*.md')+glob.glob(d+'/*/*.md')+glob.glob(d+'/*/*/*.md')+glob.glob(d+'/*/*/*/*.md'):
            n=os.path.basename(f)[:-3]; dd=os.path.dirname(f)
            allpages.add('/'+dd+'/' if n=='index' else '/'+dd+'/'+n+'.html')
            if n=='index': allpages.add('/'+dd+'/index.html')
problems=0
for d in roots:
    for f in sorted(glob.glob(d+'/*.md')+glob.glob(d+'/*/*.md')+glob.glob(d+'/*/*/*.md')+glob.glob(d+'/*/*/*/*.md')):
        s=open(f).read()
        lines=s.split('\n')
        if lines[0]!='---': print(f,'front matter not line 1');problems+=1
        m=re.search(r'^title: (.*)$',s,re.M)
        if m and ': ' in m.group(1): print(f,'title colon');problems+=1
        body=s.split('---',2)[2]
        uses=set(re.findall(r'\[\^([^\]]+)\](?!:)',body))
        defs=set(re.findall(r'^\[\^([^\]]+)\]:',body,re.M))
        for u in uses-defs: print(f,'undefined fn',u);problems+=1
        for u in defs-uses: print(f,'unused fn',u);problems+=1
        for l in [x.split('#')[0] for x in re.findall(r'\]\((/[^)\s]*)\)',body)]:
            if l.startswith('/assets') or os.path.exists('/home/claude'+l): continue
            if l not in allpages: print(f,'broken link',l);problems+=1
        for i,l in enumerate(lines):
            if l.startswith('*') and not l.startswith('**') and l.count('*')%2: print(f,i+1,'odd asterisks');problems+=1
print('problems',problems)
