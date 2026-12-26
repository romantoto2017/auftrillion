import json,re,random,itertools,collections
import gen
from gen import *
from goles import temporada
from val import cl
import dts as DT
Y=[*range(2010,2017),2016.5,*range(2017,2027)]
# --- nombres visibles corregidos a mano ---
for r,n in {'Juan Manuel Olivera López':'Juan Manuel Olivera','Juan Cruz Mascia Payseé':'Juan Cruz Mascia','Juan Cruz De Los Santos Da Luz':'Juan Cruz de los Santos','Juan Cruz Guasone':'Juan Cruz Guasone','Maureen Franco Alonso':'Maureen Franco','Paul Matías Zunino Escudero':'Matías Zunino','Claudio Paul Spinelli':'Claudio Spinelli','Jean Paul Barrientos':'Jean Pierre Barrientos'}.items(): D[r]=n
R={'Osinachi Christian Ebere':'Christian Ebere','Néstor Fabián Canobbio':'Fabián Canobbio','Daniel Pedro Moura':'Bahia','Paulo Afonso':'Juninho','Deivis Faustino':'Deivis Barone','Jorge Gabriel Álvez':'Gabriel Álvez','Victorio Maximiliano Pereira':'Maximiliano Pereira','José Neris Figueredo':'José Neris','Jiménez Tejada':'Xisco Jiménez','Sergio Damián García':'Damián García','Leonardo Exequiel Sequeira':'Leonardo Sequeira','César Marcelo Meli':'Marcelo Meli','Andrés Federico Pereira':'Federico Pereira','Miguel Ángel Ramón Samudio':'Miguel Samudio','Leandro Miguel Fernández':'Leandro Fernández','Gastón Alberto Togni':'Gastón Togni','Cristian Leonel Jaime':'Cristian Jaime','Egidio Arévalo':'Egidio Arévalo Ríos','João Pedro dos Santos':'João Pedro','Bosco Silvio Frontán':'Bosco Frontán','Héctor Daniel Villalba':'Héctor Villalba','Mateo Baltasar Barcia':'Baltasar Barcia','Fabián Ariel Noguera':'Fabián Noguera','Daniel Nicolás González':'Nicolás González','Richard Martín González':'Martín González','Rodrigo Martín Mora':'Rodrigo Mora'}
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
MOM.update(clasico={'Christian Ebere':20,'Francisco Calvo':14,'Kevin Méndez':-9,'Gonzalo Castro':8,'Diego Polenta':6})
# Solo se piden jugadores de Nacional, Peñarol, la selección y dos campeones chicos: de los demás nadie se acuerda.
for (c,y),t in sorted(TW.items(),key=lambda k:(k[0][0],k[0][1])):
    if not(c in G and not(y==2011 and c=='Peñarol') or (c,y) in(('Danubio',2014),('Liverpool',2023))):continue
    ch=' (salió campeón)' if CAMPEON[y]==c else ''
    add(f'gol-{N(cn(c)).replace(" ","-")}-{idy(y)}','grande',f'Nombrá un jugador que haya hecho un gol para *{cn(c)}* en el *{ST(y)}*{ch}',dejug(t),ent=[c+'gol',c+str(y)])
GOL=[(y,c,o,root(n),m,k) for y,c,o,n,m,k in ev]
def cuenta(f): return collections.Counter(e[3] for e in GOL if f(e))
def partidos(f,k): # cuántas veces hizo k o más en un partido
    return collections.Counter(r for (r,_),n in collections.Counter((e[3],e[5]) for e in GOL if f(e)).items() if n>=k)
T=[(2010,2013,'2009-10 y 2012-13'),(2014,2016.5,'2013-14 y 2016'),(2017,2019,'2017 y 2019'),(2020,2022,'2020 y 2022'),(2023,2026,'2023 y 2026')]
SI=lambda c,a=0,b=9999:lambda e:e[1]==c and a<=e[0]<=b
for a,b,tx in T:
    for c in G:
        add(f'penal-{N(c)}-{int(a)}','jugada',f'Nombrá un jugador que haya metido un gol *de penal* para *{c}* en el Uruguayo *entre {tx}*',dejug(cuenta(lambda e:SI(c,a,b)(e) and e[4]=='pen')),ent=[c+'penal','penal'])
        add(f'doblete-{N(c)}-{int(a)}','jugada',f'Nombrá un jugador que haya metido *2 goles o más en un mismo partido* para *{c}* en el Uruguayo *entre {tx}*',dejug(partidos(SI(c,a,b),2)),ent=['doblete'])
    add(f'clasico-{int(a)}','clasico',f'Nombrá un jugador que haya hecho un gol en un *clásico* Nacional-Peñarol por el Uruguayo *entre {tx}*',dejug(cuenta(lambda e:a<=e[0]<=b and {e[1],e[2]}==set(G)),'clasico'),ent=['clasico'])
for a,b,tx in((2010,2016.5,'2009-10 y 2016'),(2017,2026,'2017 y 2026')):
    add(f'hat-trick-{a}','jugada',f'Nombrá un jugador que haya hecho un *hat-trick* para *Nacional o Peñarol* en el Uruguayo *entre {tx}*',dejug(partidos(lambda e:e[1] in G and a<=e[0]<=b,3)),ent=['hat'])
for c in G:
    o=G[c==G[0]]
    for a,b,tx in((2010,2018,'2009-10 y 2018'),(2017,2026,'2017 y 2026')):
        add(f'clasico-{N(c)}-{a}','clasico',f'Nombrá un jugador que le haya hecho un gol a *{o}* jugando para *{c}* en un *clásico* por el Uruguayo *entre {tx}*',dejug(cuenta(lambda e:SI(c,a,b)(e) and e[2]==o),'clasico'),ent=['clasico'])
    for r in('Defensor Sporting','Danubio','Liverpool','Wanderers','River Plate','Cerro','Fénix','Racing','Boston River','Cerro Largo','Torque','Plaza','Progreso'):
        for a,b,tx in((2010,2016.5,'2009-10 y 2016'),(2017,2021,'2017 y 2021'),(2022,2026,'2022 y 2026')):
            t=cuenta(lambda e:SI(c,a,b)(e) and e[2]==r)
            if len(t)>=11:add(f'a-{N(cn(r))}-{N(c)}-{a}'.replace(' ','-'),'rival',f'Nombrá un jugador que le haya hecho un gol a *{cn(r)}* jugando para *{c}*, por el Uruguayo *entre {tx}*',dejug(t),ent=['a'+r,c+'riv'])
    for a,b,tx,k in((2010,2015,'2009-10 y 2014-15',7),(2015,2019,'2014-15 y 2019',7),(2020,2026,'2020 y 2026',7)):
        add(f'{k}-goles-{N(c)}-{a}','grande',f'Nombrá un jugador que haya hecho *{k} goles o más* para *{c}* sumando los Uruguayos *entre {tx}*',dejug({r:n/3 for r,n in cuenta(SI(c,a,b)).items() if n>=k}),ent=[c+'gol'])
    te=collections.defaultdict(set)
    for e in GOL:
        if e[1]==c:te[e[3]].add(e[0])
    add(f'3-temporadas-{N(c)}','grande',f'Nombrá un jugador que haya hecho goles para *{c}* en *3 temporadas distintas o más* del Uruguayo entre 2009-10 y 2026',dejug({r:len(v)/2 for r,v in te.items() if len(v)>=3}),ent=[c+'gol'])
    for y,z in zip(Y,Y[1:]):
        t={r:len([1 for e in GOL if e[3]==r and e[1]==c and e[0] in(y,z)])/2 for r,v in te.items() if {y,z}<=v}
        if len(t)>=7 and not(c=='Peñarol' and 2011 in(y,z)):add(f'seguidas-{N(c)}-{idy(y)}','grande',f'Nombrá un jugador que haya hecho goles para *{c}* tanto en el *{ST(y)}* como en el *{ST(z)}*',dejug(t),ent=[c+'gol',c+str(y),c+str(z)])
    te={r:sum(CAMPEON[y]==c for y in v) for r,v in te.items()}
    add(f'bicampeon-{N(c)}','grande',f'Nombrá un jugador que haya hecho goles para *{c}* en *2 o más temporadas en las que salió campeón uruguayo*, entre 2009-10 y 2026',dejug({r:n for r,n in te.items() if n>=2}),ent=[c+'gol'])
clubes=collections.defaultdict(collections.Counter);tot=collections.Counter();per=collections.defaultdict(list)
for y,c,o,r,m,k in GOL: clubes[c][r]+=1;tot[r]+=1;per[r].append(y)
D0='entre 2009-10 y 2026'
add('dos-nacional-penarol','clasico',f'Nombrá un jugador que haya hecho goles para *Nacional* y también para *Peñarol* en el Uruguayo, {D0}',dejug({r:1 for r in clubes['Nacional'] if r in clubes['Peñarol']}),ent=['pasos'])
for b in('Defensor Sporting','Danubio','Liverpool','Wanderers','River Plate','Boston River','Fénix','Cerro'):
    L={r:1 for r in clubes[b] if r in clubes['Nacional'] or r in clubes['Peñarol']}
    add(f'dos-grandes-{N(cn(b))}'.replace(' ','-'),'rival',f'Nombrá un jugador que haya hecho goles para *{cn(b)}* y también para *Nacional o Peñarol* en el Uruguayo, {D0}',dejug(L),ent=['pasos','a'+b])
# 4. listas de nombres sueltos. f = lista ordenada de más a menos recordado
def lista(id,tipo,q,f,nota='',ent=()): # f: "Nombre=alias|alias, ..."
    L=[x.strip() for x in re.split(r'[,\n]',f) if x.strip()]
    add(id,tipo,q,niveles([(x.split('=')[0],x.split('=')[1].split('|') if '=' in x else [],len(L)-i) for i,x in enumerate(L)]),nota,ent)
exec(open('sel2.py').read())
exec(open('listas.py').read())
exec(open('mas.py').read())

def calendario(seed):
    rnd=random.Random(seed);P=collections.defaultdict(list)
    for q in Q:P[q['tipo']].append(q)
    for v in P.values():rnd.shuffle(v)
    dias=[];n=len(Q)//7
    for d in range(n):
        hoy=[];ent=set();hoyn=collections.Counter();prev={e for x in dias[-1:] for q in x for e in q['ent']}
        for k in range(7):
            # el tipo que va más atrasado respecto de lo que le queda por repartir, sin repetir club ni pasar de 3 del mismo
            ops=[]
            for t,v in P.items():
                if not v or hoyn[t]>=(1 if t in('dt','clasico','historia','nombre','tres','otra') else 3 if t in('grande','seleccion') else 2):continue
                c=next((q for q in v if not q['ent']&ent and (not q['ent']&prev or t in('dt','seleccion'))),None) or next((q for q in v if not q['ent']&ent),None)
                if c:ops.append((len(v)/(n-d)-hoyn[t]+rnd.random()*.2,t,c))
            if not ops:break
            _,t,c=max(ops,key=lambda o:o[0]);P[t].remove(c);hoy.append(c);hoyn[t]+=1;ent|=c['ent']
        if len(hoy)<7:break
        orden={'crack':0,'junto':.8,'nombre':1.2,'cruce':1.2,'tres':.5,'otra':1,'grande':0,'seleccion':0,'clasico':.5,'jugada':1,'clubes':1,'rival':1.2,'historia':1.5,'dt':2}
        hoy.sort(key=lambda q:orden[q['tipo']]+rnd.random()*1.5);dias.append(hoy)
    return dias
if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]!='export':
        for q in Q:
            if q['tipo']==sys.argv[1]:print('\n##',q['id'],len(q['r']),q['q'],'\n',' ; '.join(f"{a[0]}{a[1]}" for a in q['r']))
    # Lo que ya está publicado no se toca: las consignas nuevas se agregan en días enteros al final.
    BANCO='../../data/preguntas.js';viejo=[l.rstrip(',\n') for l in open(BANCO) if l.startswith('{')]
    usadas={json.loads(l)['id'] for l in viejo}
    assert len({q['id'] for q in Q})==len(Q),[k for k,n in collections.Counter(q['id'] for q in Q).items() if n>1]
    Q[:]=[q for q in Q if q['id'] not in usadas]
    print(len(Q),'nuevas',collections.Counter(q['tipo'] for q in Q))
    dias=max((calendario(s) for s in range(60)),key=len);print(len(dias),'días nuevos')
    for d in dias[:4]:print([q['id'] for q in d])
    if sys.argv[1:]==['export']:
        out=[{k:v for k,v in q.items() if k!='ent' and v} for d in dias for q in d]
        for q in out:
            t=[a[1] for a in q['r']];assert t.count(4)==1 and set(t)=={0,1,2,3,4},q['id'];assert len({N(a[0]) for a in q['r']})==len(t),q['id']
        J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
        open(BANCO,'w').write('// Generado por tools/banco. Cada 7 preguntas es un día; [nombre, nivel 0-4, alias]. Para sumar, agregar al final.\nexport const PREGUNTAS = [\n'+',\n'.join(viejo+[J(q) for q in out])+'\n];\n')
