import re,unicodedata,collections
from goles import temporada
from val import cl
def N(s): 
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9 ]','',s).strip()
def fon(s):
    s=N(s).replace('th','t').replace('ph','f').replace('y','i').replace('z','s').replace('v','b')
    s=re.sub(r'^chr','cr',s);s=re.sub(r'(.)\1',r'\1',s);return s.replace('h','')
G=set('''luis alberto jose maria juan carlos diego martin sebastian federico nicolas matias mathias gonzalo rodrigo santiago agustin facundo maximiliano mauricio marcelo cristian christian cristhian jonathan jonatan johnathan jorge pablo fernando gaston ignacio alvaro andres antonio alejandro alexander alfredo adrian anibal angel bruno brian bryan braian brahian camilo carlos cesar claudio damian daniel danilo dario david edgardo edison edinson eduardo emiliano enzo ernesto esteban fabian fabricio felipe franco francisco gabriel german gerardo guillermo gustavo guzman hector hernan hugo ivan jairo javier joaquin joel jonas julian julio kevin leandro leonardo lucas manuel marco marcos mario mauro michael miguel nahuel nahitan nelson octavio oscar paulo pedro ramiro raul ricardo richard robert roberto ruben santiago sergio thiago tomas valentin victor walter washington william yonatan alan alex allan axel ayrton carlos emanuel emmanuel ezequiel giorgian giovanni hernan ian jean pierre john jhon maicol maykel matheus mateo mathew ruben renzo rodolfo ronald sebastien stefano williams wilson yamandu yeferson damian danubio douglas deivid elias eric erick gervasio gianni hebert henry horacio ismael jaime jesus lautaro leonel lorenzo luciano luca marcel maureen misael nestor omar osvaldo patricio rafael ramon renato robinson romulo rolando ruben salvador saul silvio tabare tiago vicente wiston xavier yuri zacarias josue isaac emilio enrique delis denis dennis cristobal bautista benjamin blas bernardo benito augusto aldo abel aaron abdiel anderson anthony anthoni ary artur arturo baltasar cecilio dylan edgar edwin edward efrain elio erik ervin exequiel ezequias federico fidel flavio geronimo gilberto gino gregorio heber hernando hernan homero humberto italo jackson jacob jeronimo jhonatan jimmy joe joao joan johan jose josema kenneth lazaro leo lionel liber lincoln lisandro maikel marciano marcio mariano martiniano maxi max milton moises nahum neri neris nery norberto oliver orlando pascual percy peter ramses reinaldo renan rene rogelio romario roman ruben rudi samuel santino segundo simon stephan ulises uriel vladimir wellington wesley wilfredo yair yoel yony zair asael arnaldo ariel alcides alvaro alis borja celso ciro byron bryam ruben joaco jonny jhonny jonatas agusto alejo amilcar tobias'''.split())
PART={'de','da','do','dos','la','las','los','del','di','san','van','der','el','le','mac'}
def partir(n):
    n=re.sub(r"\s*'.*?'",'',n).strip();t=n.split()
    i=1
    while i<len(t)-1 and N(t[i]) in G: i+=1
    if i<len(t) and i==len(t): i=len(t)-1
    ap=[];cur=[]
    for x in t[i:]:
        cur.append(x)
        if N(x) not in PART: ap.append(' '.join(cur));cur=[]
    if cur: ap.append(' '.join(cur))
    return t[:i],ap
def cerca(a,b):
    a,b=fon(a),fon(b)
    if a==b or a.startswith(b) or b.startswith(a): return True
    if abs(len(a)-len(b))>1: return False
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]<=(2 if len(a)>7 else 1)
class Jug: pass
def construir():
    ev=[] # (y,club,rival,nombre,min,fase,idpartido)
    for y in [*range(2010,2017),2016.5,*range(2017,2027)]:
        for k,(f,h,v,a,b,x,w) in enumerate(temporada(y)):
            h,v=cl(h),cl(v)
            for c,o,s in((h,v,x),(v,h,w)):
                for n,m in s:
                    if m!='og': ev.append((y,c,o,re.sub(r'^gustín','Agustín',n.replace('  ',' ')),m,(y,k)))
    raw=collections.defaultdict(lambda:[0,set(),set()])
    for y,c,o,n,m,_ in ev: r=raw[n];r[0]+=1;r[1].add(c);r[2].add(y)
    info={n:partir(n) for n in raw}
    P={n:n for n in raw}
    def f(x):
        while P[x]!=x:x=P[x]
        return x
    by=collections.defaultdict(list)
    for n,(g,a) in info.items(): by[fon(a[0]) if a else fon(n)].append(n)
    amb=[]
    for ks,L in by.items():
        con=[n for n in L if len(info[n][1])>1]; sin=[n for n in L if len(info[n][1])<2]
        def comp(a,b): return {fon(x) for x in info[a][0]}&{fon(x) for x in info[b][0]}
        for i,a in enumerate(con):
            for b in con[i+1:]:
                if comp(a,b) and cerca(info[a][1][1],info[b][1][1]): P[f(a)]=f(b)
        for i,a in enumerate(sin):
            for b in sin[i+1:]:
                if comp(a,b): P[f(a)]=f(b)
        for a in sin:
            gr=collections.defaultdict(list)
            for b in con:
                if comp(a,b): gr[f(b)].append(b)
            if len(gr)==1:P[f(a)]=next(iter(gr))
            elif len(gr)>1:
                sc=sorted(((len(raw[a][1]&set().union(*[raw[b][1] for b in v]))*3-min(abs(p-q) for b in v for p in raw[b][2] for q in raw[a][2]),k) for k,v in gr.items()),reverse=True)
                P[f(a)]=sc[0][1];amb.append((a,[(k,s) for s,k in sc]))
    return ev,raw,info,f,amb
if __name__=='__main__':
    ev,raw,info,f,amb=construir();print(len(ev),len(raw),len({f(n) for n in raw}))
    print('AMB',amb)
    g=collections.defaultdict(list)
    for n in raw:g[f(n)].append(n)
    print([v for v in g.values() if len(v)>2][:60])
    print('raros',[n for n,(a,b) in info.items() if not b or len(b)>2][:80])
