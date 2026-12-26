import re,sys
def sec(f,h):
    t=open('w/'+f+'.txt').read();m=re.search(r'\n(=+) *'+re.escape(h)+r'[^\n]*\n',t)
    n=len(m[1]);r=re.search(r'\n={2,%d}[^=]'%n,t[m.end():]);return t[m.end():m.end()+(r.start() if r else 99999)]
def cl(s):
    s=re.sub(r'<ref.*?(/>|</ref>)|<!--.*?-->|\[\[Archivo:[^\]]*\]\]|\{\{(?:[Bb]andera2?|flagicon)[^}]*\}\}|(?:style|align|bgcolor|width|rowspan|colspan|class)="?[^"|\n]*"? ?\|?','',s,flags=re.S)
    s=re.sub(r'\{\{AUF\|([^}|]*)[^}]*\}\}',r'\1',s);s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s);s=s.replace("'''",'').replace("''",'')
    return re.sub(r'\n\|-[^\n]*','\n',s)
if __name__=='__main__':
    for a in sys.argv[1:]:
        f,h,n=a.split('#');print('######',a);print(re.sub(r'\s*\n+\s*\|?\s*',' ¦ ',cl(sec(f,h)))[:int(n)])
