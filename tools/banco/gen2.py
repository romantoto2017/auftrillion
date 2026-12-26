import json,re,random,itertools,collections
import gen
from gen import *
from goles import temporada
from val import cl
import dts as DT
Y=[*range(2010,2017),2016.5,*range(2017,2027)]
# --- nombres visibles corregidos a mano ---
for r,n in {'Juan Manuel Olivera López':'Juan Manuel Olivera','Juan Cruz Mascia Payseé':'Juan Cruz Mascia','Juan Cruz De Los Santos Da Luz':'Juan Cruz de los Santos','Juan Cruz Guasone':'Juan Cruz Guasone','Maureen Franco Alonso':'Maureen Franco','Paul Matías Zunino Escudero':'Matías Zunino','Claudio Paul Spinelli':'Claudio Spinelli','Jean Paul Barrientos':'Jean Pierre Barrientos'}.items(): D[r]=n
R={'Osinachi Christian Ebere':'Christian Ebere','Néstor Fabián Canobbio':'Fabián Canobbio','Daniel Pedro Moura':'Bahia','Paulo Afonso':'Juninho','Deivis Faustino':'Deivis Barone','Jorge Gabriel Álvez':'Gabriel Álvez','Victorio Maximiliano Pereira':'Maximiliano Pereira','José Neris Figueredo':'José Neris'}
for r in D:
    D[r]=R.get(D[r],D[r]).replace(' De los ',' de los ').replace(' De Los ',' de los ').replace(' De La ',' de la ').replace(' De ',' de ')
C={'El Tanque':'El Tanque Sisley','Torque':'Montevideo City Torque','Maldonado':'Deportivo Maldonado','Plaza':'Plaza Colonia'}
cn=lambda c:C.get(c,c)
camp={2010:'2009-10',2011:'2010-11',2012:'2011-12',2013:'2012-13',2014:'2013-14',2015:'2014-15',2016:'2015-16',2016.5:'Especial 2016'}
yy=lambda y:camp.get(y,str(y))
idy=lambda y:'2016e' if y==2016.5 else str(y)
ST=lambda y:f'Uruguayo {yy(y)}'
Q=gen.Q=[]
def add(id,tipo,q,r,nota='',ent=()):
    if len(r)<7:return print('corta',id,len(r))
    Q.append(dict(id=id,tipo=tipo,q=q,r=r,nota=nota,ent=set(ent)))
CAMPEON={2010:'Peñarol',2011:'Nacional',2012:'Nacional',2013:'Peñarol',2014:'Danubio',2015:'Nacional',2016:'Peñarol',2016.5:'Nacional',2017:'Peñarol',2018:'Peñarol',2019:'Nacional',2020:'Nacional',2021:'Peñarol',2022:'Nacional',2023:'Liverpool',2024:'Peñarol',2025:'Nacional',2026:'Peñarol'}
G=('Nacional','Peñarol')
# 1. goles por club y temporada
for (c,y),t in sorted(TW.items(),key=lambda k:(k[0][0],k[0][1])):
    if y==2011 and c in('Peñarol','Miramar Misiones'):continue
    grande=c in G
    if not grande and (y<2016 and c not in('Danubio','Defensor Sporting','Wanderers','Liverpool','River Plate','Cerro','Fénix','Racing')):continue
    if len(t)<(9 if grande else 12 if c in('Danubio','Defensor Sporting','Wanderers','Liverpool','River Plate','Cerro','Fénix','Racing','Cerro Largo','Boston River') else 14):continue
    ch=' (salió campeón)' if CAMPEON[y]==c else ''
    add(f'gol-{N(cn(c)).replace(" ","-")}-{idy(y)}','grande' if grande else 'chico',f'Nombrá un jugador que haya hecho un gol para *{cn(c)}* en el *{ST(y)}*{ch}',dejug(t),ent=[c])
# 2. toda la liga, por temporada
rivales={}
for y in Y:
    for c in G:
        if len(AG[c,y])>=10: add(f'le-hizo-a-{N(c)}-{idy(y)}','liga',f'Nombrá un jugador que le haya hecho un gol a *{c}* en el *{ST(y)}*',dejug(AG[c,y],3),ent=[c+'c'])
    v=YR[y];k=max((k for k in range(5,12) if sum(x>=k for x in v.values())>=16),default=5)
    add(f'goleadores-{idy(y)}','liga',f'Nombrá un jugador que haya hecho *{k} goles o más* en el *{ST(y)}*',dejug({r:n for r,n in v.items() if n>=k}),ent=['gol'+str(y)])
    h=collections.Counter()
    for yy_,c,o,n,m,kk in ev:
        if yy_==y:h[root(n),kk]+=1
    d=collections.Counter()
    for (r,_),n in h.items():
        if n>=2:d[r]+=1
    if len(d)>=12: add(f'doblete-{idy(y)}','liga',f'Nombrá un jugador que haya metido *2 goles o más en un mismo partido* del *{ST(y)}*',dejug(d,3),ent=['gol'+str(y)])
# hat-tricks y penales por tramo
def tramo(a,b): return [y for y in Y if a<=y<=b]
T=[(2010,2013,'2009-10 y 2012-13'),(2014,2016.5,'2013-14 y 2016'),(2017,2019,'2017 y 2019'),(2020,2022,'2020 y 2022'),(2023,2026,'2023 y 2026')]
for a,b,tx in T:
    h=collections.Counter((root(n),k) for y,c,o,n,m,k in ev if a<=y<=b);d=collections.Counter(r for (r,_),n in h.items() if n>=3)
    add(f'hat-trick-{int(a)}','carrera',f'Nombrá un jugador que haya hecho un *hat-trick* en el Uruguayo *entre {tx}*',dejug(d,3),ent=['hat'])
    for c in G:
        d=collections.Counter(root(n) for y,c_,o,n,m,k in ev if a<=y<=b and c_==c and m=='pen')
        if len(d)>=9: add(f'penal-{N(c)}-{int(a)}','carrera',f'Nombrá un jugador que haya metido un gol *de penal* para *{c}* en el Uruguayo *entre {tx}*',dejug(d,3),ent=[c])
    d=collections.Counter(root(n) for y,c_,o,n,m,k in ev if a<=y<=b and {c_,o}==set(G))
    add(f'clasico-{int(a)}','carrera',f'Nombrá un jugador que haya hecho un gol en un *clásico* Nacional-Peñarol por el Uruguayo *entre {tx}*',dejug(d,3),ent=['clasico'])
    d={}
    for r in {root(e[3]) for e in ev if a<=e[0]<=b}:
        n=len({(e[1]) for e in ev if a<=e[0]<=b and root(e[3])==r}) if False else 0
# 3. carrera completa 2009-10 / 2026
clubes=collections.defaultdict(collections.Counter);tot=collections.Counter();temp=collections.defaultdict(set)
for y,c,o,n,m,k in ev:
    r=root(n);clubes[c][r]+=1;tot[r]+=1;temp[c,r].add(y)
D0='desde la temporada 2009-10'
for c,t in clubes.items():
    if len({y for (cc,y) in TW if cc==c})<6:continue
    k=max((k for k in range(3,40) if sum(x>=k for x in t.values())>=16),default=0)
    if k: add(f'historico-{N(cn(c)).replace(" ","-")}','carrera',f'Nombrá un jugador con *{k} goles o más* para *{cn(c)}* en el Uruguayo {D0}',dejug({r:n for r,n in t.items() if n>=k},1),ent=[c])
for c in G+('Danubio','Defensor Sporting','Wanderers','Liverpool','River Plate','Cerro','Racing','Fénix','Boston River','Cerro Largo'):
    for k in(5,4,3):
        s={r:clubes[c][r] for r in clubes[c] if len(temp[c,r])>=k}
        if len(s)>=12:break
    add(f'temporadas-{N(c).replace(" ","-")}','carrera',f'Nombrá un jugador que haya hecho goles para *{c}* en *{k} temporadas distintas o más* del Uruguayo {D0}',dejug(s,1),ent=[c])
pares=sorted(((len(set(clubes[a])&set(clubes[b])),a,b) for a,b in itertools.combinations(sorted(clubes,key=lambda c:(c not in G,c)),2)),reverse=True)
for n,a,b in pares:
    if n>=(9 if a in G else 11): add(f'dos-{N(cn(a))}-{N(cn(b))}'.replace(' ','-'),'carrera',f'Nombrá un jugador que haya hecho goles para *{cn(a)}* y también para *{cn(b)}* en el Uruguayo {D0}',dejug({r:clubes[a][r]+clubes[b][r] for r in clubes[a] if r in clubes[b]},1),ent=[a,b])
for k in(40,30): 
    add(f'mas-de-{k}','carrera',f'Nombrá un jugador con *{k} goles o más* en el Uruguayo {D0}',dejug({r:n for r,n in tot.items() if n>=k},1),ent=['tot'])
cc=collections.Counter(r for c in clubes for r in clubes[c])
add('cinco-clubes','carrera',f'Nombrá un jugador que haya hecho goles para *5 clubes distintos o más* en el Uruguayo {D0}',dejug({r:tot[r] for r,n in cc.items() if n>=5},1),ent=['tot'])
# 4. listas de nombres sueltos. f = lista ordenada de más a menos recordado
def lista(id,tipo,q,f,nota='',ent=()): # f: "Nombre=alias|alias, ..."
    L=[x.strip() for x in re.split(r'[,\n]',f) if x.strip()]
    add(id,tipo,q,niveles([(x.split('=')[0],x.split('=')[1].split('|') if '=' in x else [],len(L)-i) for i,x in enumerate(L)]),nota,ent)
exec(open('sel2.py').read())
exec(open('listas.py').read())

def calendario(seed):
    rnd=random.Random(seed);P=collections.defaultdict(list)
    for q in Q:P[q['tipo']].append(q)
    for v in P.values():rnd.shuffle(v)
    dias=[];n=len(Q)//7
    for d in range(n):
        hoy=[];ent=set();cuenta=collections.Counter();prev={e for x in dias[-1:] for q in x for e in q['ent']}
        for k in range(7):
            # el tipo que va más atrasado respecto de lo que le queda por repartir, sin repetir club ni pasar de 3 del mismo
            ops=[]
            for t,v in P.items():
                if not v or cuenta[t]>=(2 if t in('chico','clubes') else 1 if t=='dt' else 3):continue
                c=next((q for q in v if not q['ent']&ent and (not q['ent']&prev or t in('dt','seleccion'))),None) or next((q for q in v if not q['ent']&ent),None)
                if c:ops.append((len(v)/(n-d)-cuenta[t]+rnd.random()*.2,t,c))
            if not ops:break
            _,t,c=max(ops,key=lambda o:o[0]);P[t].remove(c);hoy.append(c);cuenta[t]+=1;ent|=c['ent']
        if len(hoy)<7:break
        orden={'grande':0,'seleccion':0,'liga':1,'clubes':1,'carrera':1,'dt':2,'chico':2}
        hoy.sort(key=lambda q:orden[q['tipo']]+rnd.random()*1.5);dias.append(hoy)
    return dias
if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]!='export':
        for q in Q:
            if q['tipo']==sys.argv[1]:print('\n##',q['id'],len(q['r']),q['q'],'\n',' ; '.join(f"{a[0]}{a[1]}" for a in q['r']))
    print(len(Q),collections.Counter(q['tipo'] for q in Q))
    dias=max((calendario(s) for s in range(12)),key=len);print(len(dias),'días')
    for d in dias[:4]:print([q['id'] for q in d])
    if sys.argv[1:]==['export']:
        out=[{k:v for k,v in q.items() if k!='ent' and v} for d in dias for q in d]
        assert len({q['id'] for q in out})==len(out)
        for q in out:
            t=[a[1] for a in q['r']];assert t.count(4)==1 and set(t)=={0,1,2,3,4},q['id'];assert len({N(a[0]) for a in q['r']})==len(t),q['id']
        J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
        open('../../data/preguntas.js','w').write('// Generado por tools/banco. Cada 7 preguntas es un día; [nombre, nivel 0-4, alias]. Para sumar, agregar al final.\nexport const PREGUNTAS = [\n'+',\n'.join(J(q) for q in out)+'\n];\n')
