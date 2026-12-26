import json,random,re,collections
from nombres import *
ev,raw,info,f,amb=construir()
UNIR='''Luciano Cardinale|Luciano Cardinali;Mauro Geovguezian|Mauro Gueovgezian;Mauro Gueovgezian|Mauro Guevgeozian;José María Franco|José Mª Franco;Marcos Maximiliano Cantera Mora|Maximiliano Cantero;Luis Gorocito Resende|Luis Gorosito;Pablo Caballero Sebastiani|Pablo Sebastiani Caballero;Adolfo Justino Lima Camejo|Adolfo Lima;Gastón Otrera|Gastón Otreras;Lucas Cavallieri|Lucas Cavallini;Marcos Lyford|Marcos Lyford-Pyke;Ignacio María González Gatti|Ignacio Mª González Gatti;Thiago Borba Silva|Thiago Borbas Silva;Maximiliano Silveira Cabo|Maximiliano Silvera Cabo;Luciano Boggi Albín|Luciano Boggio Albín;Paulo Afonso da Rocha Júnior 'Juninho'|Paulo Alfonso Da Rocha Júnior "Juninho";Facundo Pírez González|Facundo Píriz González;Marcos Maximiliano Cantera Mora|Marcos Maximiliano Mora Cantera;Matías Fonsec|Matías Fonseca;Leonardo Coelho Henriques|Leonardo Henriques Coelho;Franco López Taborda|Franco Taborda López;Haibrany Ruiz Díaz Minervino|Haibrany Ruiz-Díaz Minervino;Washington Eduardo Darias Lafuente|Washington Eduardo Lafuente Darias;Sebastián Fernández Miglierina|Sebastián Fernández Presa;Gerardo Agustín Rodríguez Rosano|Germán Agustín Rodríguez Serrano;Abel Hernández Platero|Abel Hernández Plátano;Juan Ignacio Ramírez Polero|Juan Ignacio Ramírez Saravia;Maicol Cabrera Gaitán|Máicol Cabrera Galain'''
U={}
def root(x):
    x=f(x)
    while x in U:x=U[x]
    return x
for p in UNIR.split(';'):
    a,b=map(root,p.split('|'))
    if a!=b:U[a]=b
miem=collections.defaultdict(list)
for n in raw:miem[root(n)].append(n)
# nombre que se muestra: el más usual en la prensa cuando lo conozco; si no, el más corto de la fuente
SOBRE={'Leonardo Henriques':'Léo Coelho','Paul Brian Rodríguez':'Brian Rodríguez','Luis Alberto Suárez':'Luis Suárez','Washington Sebastián Abreu':'Sebastián Abreu','Marcelo Danubio Zalayeta':'Marcelo Zalayeta','Raúl Octavio Rivero':'Octavio Rivero','Douglas Matías Arezo':'Matías Arezo','Miguel David Terans':'David Terans','Gonzalo Ruben Bergessio':'Gonzalo Bergessio','Juan Ignacio Ramírez':'Juan Ignacio Ramírez','Carlos Ayrton Cougo':'Ayrton Cougo','Alan Kevin Méndez':'Kevin Méndez','Washington Eduardo Darias':'Eduardo Darias','Marcos Maximiliano Cantera':'Maximiliano Cantera',"Ariel Agustín Sant'Anna":"Agustín Sant'Anna",'Andrés Nicolás D\'Alessandro':"Andrés D'Alessandro",'Paulo Afonso da Rocha':'Juninho','Ignacio María González':'Nacho González','Christian Damián Barrios':'Christian Barrios'}
ALIAS={'Luis Suárez':['Lucho','Lucho Suárez','Luisito'],'Sebastián Abreu':['Loco Abreu','El Loco'],'Cristian Rodríguez':['Cebolla','Cebolla Rodríguez'],'Antonio Pacheco':['Tony Pacheco'],'Álvaro Recoba':['Chino Recoba','Chino'],'Marcelo Zalayeta':['Panterón'],'Maximiliano Rodríguez':['Maxi Rodríguez'],'Maximiliano Gómez':['Maxi Gómez'],'Diego Forlán':['Cachavacha'],'Sebastián Fernández':['Papelito Fernández','Papelito'],'Gonzalo Castro':['Chory Castro','Chory'],'Leonardo Fernández':['Leo Fernández'],'Juan Ignacio Ramírez':['Colo Ramírez'],'Carlos Núñez':['Carlitos Núñez'],'Santiago García':['Morro García'],'Emmanuel Gigliotti':['Puma Gigliotti'],'Maximiliano Silvera':['Maxi Silvera'],'Nicolás López':['Diente López'],'Fabián Estoyanoff':['Lolo Estoyanoff'],'Jonathan Rodríguez':['Cabecita Rodríguez'],'Walter Gargano':['Mota Gargano'],'Diego Rossi':[],'Héctor Acuña':['Romario Acuña']}
def disp(r):
    c=collections.Counter()
    for n in miem[r]:
        g,s=info[n]
        nick=re.search(r"['\"‘(](\w+)",n)
        if not s: s=['']
        g=[x for x in g if len(x)>2 or x in('Jô',)]
        c[(' '.join(g)+' '+s[0]).strip()]+=raw[n][0]
    d=min(c,key=lambda k:(len(k.split()),-c[k]))
    for k,v in SOBRE.items():
        if k in c or d==k:return v
    return d
D={r:disp(r) for r in miem}
def alias(r):
    a=set()
    for n in miem[r]:
        m=re.search(r"['\"‘(]([^'\"’)]+)",n)
        if m and len(m[1])>3 and "D'" not in n and "Sant'" not in n and "N'" not in n:a.add(m[1])
        n=re.sub(r"\s*[\(\"‘].*","",n);g,s=info.get(n) or partir(n)
        if not s:continue
        a|={n}|{f'{x} {s[0]}' for x in g}
        if len(s)>1:a|={' '.join(s[:2])}|{f'{x} {s[0]} {s[1]}' for x in g}
    a|=set(ALIAS.get(D[r],[]))
    return a
# --- fama ---
F3='Luis Suárez,Diego Forlán,Álvaro Recoba,Sebastián Abreu,Cristian Rodríguez,Darwin Núñez,Federico Valverde,Marcelo Zalayeta,Antonio Pacheco,Gonzalo Bergessio,Edinson Cavani,Diego Godín,Diego Lugano,Fernando Muslera,Ronald Araújo'.split(',')
F2='''Sebastián Fernández,Gonzalo Castro,Leonardo Fernández,Juan Ignacio Ramírez,Santiago García,Emmanuel Gigliotti,Maximiliano Silvera,Nicolás López,Fabián Estoyanoff,Lucas Viatri,Walter Gargano,Facundo Torres,Agustín Álvarez,David Terans,Agustín Canobbio,Brian Rodríguez,Facundo Pellistri,Jonathan Rodríguez,Maximiliano Gómez,Nicolás de la Cruz,Giorgian de Arrascaeta,Gastón Pereiro,Diego Polenta,Iván Alonso,Hugo Silveira,Rodrigo Amaral,Matías Zunino,Matías Viña,Carlos de Pena,Alexander Medina,Gastón Ramírez,Matías Arezo,Diego Rossi,Matías Britos,Juan Manuel Olivera,Mauricio Pereyra,Tabaré Viudez,Nicolás Lodeiro,Abel Hernández,Diego Laxalt,Joaquín Trasante,Bruno Damiani,Gabriel Báez,Yonatan Rodríguez,Diego Zabala,Alfonso Trezza,Gabriel Fernández,Ignacio Ramírez,Matías Aguirregaray,Darío Rodríguez,Sebastián Coates,Christian Oliva,Santiago Rodríguez,Andrés D'Alessandro,Franco Fagúndez,Guzmán Corujo,Joaquín Piquerez,Giovanni González,Luis Aguiar,Santiago Romero,Hernán Novick,Kevin Méndez,Nicolás Fonseca,Jaime Báez,Christian Stuani,Rodrigo Mora,Alejandro Martinuccio,Santiago Mele,Washington Aguerre,Maxi Gómez,Mauro Arambarri,Héctor Villalba,Camilo Mayada,Diego Hernández,Javier Cabrera,Eduardo Darias'''.replace('\n','').split(',')
NF={N(x):60 for x in F3}|{N(x):28 for x in F2}
fama=collections.Counter()
for y,c,o,n,m,_ in ev:
    fama[root(n)]+=(1.5 if c in('Nacional','Peñarol') else .7)*(1+(y-2010)/16)
def pf(r): return NF.get(N(D[r]),0)+min(35,fama[r]**.8)
def niveles(items):
    """items: [(nombre, alias, puntaje)] -> [[nombre,nivel,alias]] con un solo Marichal"""
    u={}
    for n,a,s in items:
        if n in u:u[n][0]|=set(a);u[n][1]=max(u[n][1],s)
        else:u[n]=[set(a),s]
    L=sorted(u.items(),key=lambda x:(-x[1][1],x[0]));n=len(L)
    c=[max(1,round(n*q)) for q in(.14,.38,.75)]
    out=[]
    for i,(k,(a,s)) in enumerate(L):
        t=4 if i==n-1 else 0 if i<c[0] else 1 if i<c[1] else 2 if i<c[2] else 3
        a=sorted({x for x in a if N(x)!=N(k)});out.append([k,t]+([a] if a else []))
    return out
def dejug(cont,peso=2):
    return niveles([(D[r],alias(r),pf(r)+peso*g) for r,g in cont.items()])
Q=[]
def add(id,tipo,q,r,nota=''):
    assert len(r)>=7,(id,len(r));Q.append(dict(id=id,tipo=tipo,q=q,r=r,**({'nota':nota} if nota else {})))
def nom(y): return {2016.5:'2016 (Especial)',2010:'2009-10',2011:'2010-11',2012:'2011-12',2013:'2012-13',2014:'2013-14',2015:'2014-15',2016:'2015-16',2020:'2020'}.get(y,str(y))
CAMP={}
X={'Defensor Sporting':'Defensor','Maldonado':'Deportivo Maldonado','Plaza':'Plaza Colonia'}
TW=collections.defaultdict(collections.Counter);AG=collections.defaultdict(collections.Counter);YR=collections.defaultdict(collections.Counter)
for y,c,o,n,m,k in ev: r=root(n);TW[c,y][r]+=1;AG[o,y][r]+=1;YR[y][r]+=1
if __name__=='__main__':
    for c,y in [('Nacional',2022),('Peñarol',2024),('Peñarol',2018),('Danubio',2014)]:
        print(c,y,[(a[0],a[1]) for a in dejug(TW[c,y])])
    print([ (a[0],a[1],a[2:]) for a in dejug(TW['Nacional',2022])][:6])
    print(collections.Counter({D[r]:v for r,v in YR[2024].items()}).most_common(8))
    m=collections.Counter()
    for y,c,o,n,mm,k in ev:
        if {c,o}=={'Nacional','Peñarol'}:m[root(n)]+=1
    print(len(m),[(D[r],v) for r,v in m.most_common()])
