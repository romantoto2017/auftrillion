# --- selección ---
TIL=dict(p.split(':') for p in 'Martin:Martín Sanchez:Sánchez Chevanton:Chevantón Nicolas:Nicolás Matias:Matías Nestor:Néstor Alvaro:Álvaro Angel:Ángel Sebastian:Sebastián Oscar:Óscar Gaston:Gastón Rúben:Rubén Ruben:Rubén Mathias:Mathías Hector:Héctor Alcides:Alcides Gomez:Gómez Nandez:Nández Nuñez:Núñez Forlan:Forlán Araujo:Araújo Rolán:Rolan Rodriguez:Rodríguez Gonzalez:González Fernandez:Fernández Martinez:Martínez Munua:Munúa Giacomazzi:Giacomazzi Alvez:Álvez Goncalvez:Gonçalves Adrian:Adrián Mario:Mario Jimenez:Jiménez Julio:Julio Cesar:César Alvarez:Álvarez'.split())
USA2={'Fernando':'Muslera','Martín':'Cáceres','Fabián':'Carini Coelho','Sebastián':'Abreu Viera','Paolo':'Montero','Darío':'Rodríguez Silva Pereyra','Alejandro':'Lembo','Diego':'López','Nicolás':'Olivera','Gabriel':'Cedrés Correa','Brian':'Rodríguez','Javier':'Zeoli'}
DOBLE={'José Luis','José María','Juan Carlos','Juan Alberto','José Pedro','José Leandro','Juan Ramón','Juan Martín','Julio César','Miguel Ángel','José Emilio','Juan Pedro'}
DOSAP={'Montero Castillo','Rodríguez Andrade','Pintos Saldanha','Arévalo Ríos'}
def persona(s):
    t=s.replace('Wash.','Washington ').replace('J.E.','J. E.').split();cap=[i for i,x in enumerate(t) if len(x)>1 and x==x.upper() and x not in('GK',)]
    if not cap:return None
    g=[TIL.get(x.title(),x.title()) for x in t[:cap[0]] if x not in('Lolo',)];ap=[TIL.get(x.title(),x.title()) for x in t[cap[0]:] if x!='GK' and len(x)>1 and not x.endswith('.')]
    j=0
    while ap[j].lower() in('de','la','los','da'):ap[j]=ap[j].lower();j+=1
    s1=' '.join(ap[:j+1]);s2=' '.join(ap[:j+2]);sm=s2 if s2 in DOSAP else s1
    if not g:return None
    n=g[0]
    if len(g)>1 and s1 in USA2.get(g[1],'').split() and not(g[0],s1) in {('Ignacio','González')}: n=g[1]
    if ' '.join(g[:2]) in DOBLE:n=' '.join(g[:2])
    sm=' '.join(w.capitalize() if i or not w in('de','da') else w for i,w in enumerate(sm.split())).replace(' La ',' la ').replace(' Los ',' los ').replace('Gonçalves','Gonçalves')
    al={f'{x} {s1}' for x in g}|{f'{x} {s2}' for x in g}|{f'{" ".join(g)} {s1}',f'{" ".join(g)} {s2}'}
    return f'{n} {sm}',al
IN={}
for parte in open('intl.txt').read().split('Goalscoring for Uruguay National Team')[1:]:
    for l in parte.replace('\t',' ').replace('´',"'").split('\n'):
        m=re.match(r"\s*(?:\d+\.)?\s*([^\d*(]+?)\s*\*?\s+(\d+)\s+(?:\([-\s]*\d+\))?\s*(GK)?\s*(\d+|)\s*(?:GK)?\s*\*?\s*(\d\d\.\d\d\.\d{4})\s+(\d\d\.\d\d\.\d{4})",l)
        if not m:continue
        p=persona(re.sub(r'\bE\.(?=[A-Z])',' ',m[1]))
        if not p:continue
        a,b=int(m[2]),int(m[4] or 0)
        caps,gol=(b,a) if (len(IN)>400 and parte.startswith('\n\n   Name                     Gls')) else (a,b)
        IN.setdefault(p[0]+m[5],dict(n=p[0],al=p[1],caps=caps,gol=gol,ini=int(m[5][-4:]),fin=int(m[6][-4:]),gk='GK' in l))
for v in IN.values():
    if v['n']=='Lucas Torreira':v['ini']=2018
    if v['n']=='José Herrera':v['n']='José Oscar Herrera'
    if v['n']=='José Perdomo':v['n']='José Batlle Perdomo'
LEY={'Luis Suárez':99,'Edinson Cavani':90,'Diego Forlán':88,'Enzo Francescoli':80,'Diego Godín':82,'Álvaro Recoba':78,'Federico Valverde':80,'Diego Lugano':74,'Fernando Muslera':72,'Darwin Núñez':74,'Sebastián Abreu':74,'Obdulio Varela':66,'Giorgian de Arrascaeta':62,'Ronald Araújo':62,'Alcides Ghiggia':60,'José Nasazzi':58,'Juan Alberto Schiaffino':55,'José María Giménez':60,'Rodrigo Bentancur':55,'Maximiliano Pereira':54,'Cristian Rodríguez':54,'Martín Cáceres':52,'Paolo Montero':52,'Fernando Morena':52,'Rubén Sosa':50,'Pablo Bengoechea':48,'Carlos Aguilera':46,'Pedro Rocha':44,'Ladislao Mazurkiewicz':48,'Rodolfo Rodríguez':44,'Héctor Scarone':46,'Darío Silva':50,'Marcelo Zalayeta':44,'Egidio Arévalo Ríos':50,'Diego Pérez':42,'Sebastián Coates':46,'Nicolás de la Cruz':44,'Facundo Pellistri':46,'Sergio Rochet':50,'Manuel Ugarte':48,'Hugo de León':46,'Fabián Carini':40,'Daniel Fonseca':42,'Maximiliano Araújo':44,'Christian Stuani':44,'Walter Gargano':42,'Nicolás Lodeiro':42,'Óscar Míguez':32,'Roque Máspoli':38,'Luis Cubilla':34,'Rubén Paz':38,'José Leandro Andrade':38,'Héctor Castro':34,'Pablo Dorado':32,'José Pedro Cea':36,'Jorge Barrios':34,'Nelson Gutiérrez':34,'Lucas Torreira':46,'Matías Vecino':44,'Matías Viña':42,'Agustín Canobbio':44,'Mathías Olivera':40,'Santiago Mele':40,'Pedro Petrone':34,'Gustavo Poyet':34,'Maximiliano Gómez':46,'Brian Rodríguez':42,'Federico Viñas':40,'Rodrigo Aguirre':36,'Joaquín Piquerez':42,'Diego Laxalt':34,'Nahitan Nández':44,'Guillermo Varela':36,'Carlos Sánchez':38,'Álvaro Pereira':44,'Jorge Fucile':44,'Mauricio Victorino':32,'Abel Hernández':44,'Gastón Ramírez':38,'Facundo Torres':42,'Nicolás Marichal':36,'Richard Morales':44,'Gustavo Munúa':38,'Pablo García':36,'Darío Rodríguez':40,'Nicolás Olivera':30,'Sebastián Fernández':36,'Andrés Scotti':34,'Sebastián Eguren':36,'Álvaro González':30,'Juan Castillo':34,'Martín Silva':34,'Jonathan Rodríguez':36,'Emiliano Martínez':34,'Franco Israel':30,'Cristian Olivera':32,'Brian Ocampo':34,'Fernando Gorriarán':26,'Camilo Cándido':24,'Giovanni González':32,'Gastón Pereiro':34,'Martín Campaña':32,'Sebastián Sosa':28,'José Luis Rodríguez':24,'Rodrigo Zalazar':30,'Juan Manuel Sanabria':24,'Santiago Bueno':28,'Sebastián Cáceres':30,'Lucas Olaza':22,'Jonathan Urretaviscaya':30,'Marcelo Saracchi':22,'Carlos Bueno':34,'Javier Chevantón':42,'Fabián Estoyanoff':32,'Antonio Alzamendi':34,'Waldemar Victorino':34,'Ignacio González':22,'Fabián O\'Neill':34}
APODO={'Luis Suárez':['Lucho','Lucho Suárez'],'Sebastián Abreu':['Loco Abreu'],'Álvaro Recoba':['Chino Recoba','Chino'],'Cristian Rodríguez':['Cebolla Rodríguez','Cebolla'],'Maximiliano Pereira':['Maxi Pereira'],'Maximiliano Gómez':['Maxi Gómez'],'José María Giménez':['Josema Giménez','José Giménez'],'Sebastián Fernández':['Papelito Fernández'],'Richard Morales':['Chengue Morales','Chengue'],'Egidio Arévalo Ríos':['Cacha Arévalo','Cacha','Arévalo'],'Diego Pérez':['Ruso Pérez'],'Álvaro Pereira':['Palito Pereira','Palito'],'Fernando Morena':['Nando Morena'],'Carlos Aguilera':['Pato Aguilera'],'Ignacio González':['Nacho González'],'Héctor Castro':['Manco Castro'],'Christian Stuani':['Cristhian Stuani'],'Obdulio Varela':['Negro Jefe'],'Jonathan Rodríguez':['Cabecita Rodríguez'],'José Luis Rodríguez':['Puma Rodríguez'],'Álvaro González':['Tata González'],'Javier Chevantón':['Chevantón'],'Fabián O\'Neill':['ONeil'],'Walter Gargano':['Mota Gargano'],'Víctor Rodríguez Andrade':['Rodríguez Andrade'],'Roque Máspoli':['Roque Gastón Máspoli'],'Maximiliano Araújo':['Maxi Araújo'],'Matías Viña':['Tino Viña']}
POR={N(v['n']):v for v in IN.values()}
def fs(n):
    v=POR.get(N(n));b=0
    if v:b=(v['caps']+1.2*v['gol'])**.75*((v['fin']-1880)/140)**2
    return max(LEY.get(n,0),min(b,30),MEM.get(N(n),0)*.45)
CANON={N(k):k for k in LEY}
def can(n):
    n=n.strip();n={'José Cáceres':'Martín Cáceres','José Giménez':'José María Giménez','Cristhian Stuani':'Christian Stuani','Maxi Pereira':'Maximiliano Pereira','Maxi Gómez':'Maximiliano Gómez','Roque Gastón Maspoli':'Roque Máspoli','Araquem':'','Ruben Moran':'Rubén Morán','Enrique Ballesteros':'Enrique Ballestrero','Gustavo Mendez':'Gustavo Méndez'}.get(n,n)
    return CANON.get(N(n),n)
def plantel(id,q,L,nota='',ent=()):
    L=[can(x) for x in L];add(id,'seleccion',q,niveles([(n,set(APODO.get(n,[]))|(POR[N(n)]['al'] if N(n) in POR else set()),fs(n)) for n in L]),nota,ent)
S=json.load(open('sel.json'))
S['M2022']='Fernando Muslera,José María Giménez,Diego Godín,Ronald Araújo,Matías Vecino,Rodrigo Bentancur,Nicolás de la Cruz,Federico Valverde,Luis Suárez,Giorgian de Arrascaeta,Facundo Pellistri,Sebastián Sosa,Guillermo Varela,Lucas Torreira,Manuel Ugarte,Mathías Olivera,Matías Viña,Maximiliano Gómez,Sebastián Coates,Facundo Torres,Edinson Cavani,Martín Cáceres,Sergio Rochet,Agustín Canobbio,José Luis Rodríguez,Darwin Núñez'.split(',')
S['M1930']=S['M1930'][:22];S['M1950']=S['M1950'][:22];S['M2014']=S['M2014'][:23];S['CA2011']=S['CA2011'][1:24]
S={k:[can(x) for x in v] for k,v in S.items()}
for y,t in ((1930,', cuando Uruguay salió campeón'),(1950,', el del Maracanazo'),(2002,''),(2010,', el del cuarto puesto'),(2014,''),(2018,''),(2022,''),(2026,'')):
    plantel(f'mundial-{y}',f'Nombrá un jugador del plantel de Uruguay en el *Mundial {y}*{t}',S[f'M{y}'],ent=[])
for y,t in ((2011,', la que ganó Uruguay'),(2019,''),(2021,''),(2024,'')):
    plantel(f'copa-america-{y}',f'Nombrá un jugador del plantel de Uruguay en la *Copa América {y}*{t}',S[f'CA{y}'],ent=[])
CA15='Fernando Muslera,José María Giménez,Diego Godín,Jorge Fucile,Carlos Sánchez,Álvaro Pereira,Cristian Rodríguez,Abel Hernández,Diego Rolan,Giorgian de Arrascaeta,Christian Stuani,Rodrigo Muñoz,Gastón Silva,Nicolás Lodeiro,Guzmán Pereira,Maximiliano Pereira,Egidio Arévalo Ríos,Mathías Corujo,Sebastián Coates,Álvaro González,Edinson Cavani,Jonathan Rodríguez,Martín Silva'
CA07='Fabián Carini,Diego Lugano,Diego Godín,Jorge Fucile,Pablo García,Darío Rodríguez,Cristian Rodríguez,Walter Gargano,Gonzalo Vargas,Álvaro Recoba,Fabián Estoyanoff,Juan Castillo,Sebastián Abreu,Carlos Diogo,Diego Pérez,Maximiliano Pereira,Carlos Valdez,Fabián Canobbio,Andrés Scotti,Ignacio González,Diego Forlán,Vicente Sánchez'
CO13='Fernando Muslera,Diego Lugano,Diego Godín,Sebastián Coates,Walter Gargano,Álvaro Pereira,Cristian Rodríguez,Abel Hernández,Luis Suárez,Diego Forlán,Sebastián Eguren,Juan Castillo,Matías Aguirregaray,Nicolás Lodeiro,Diego Pérez,Maximiliano Pereira,Egidio Arévalo Ríos,Gastón Ramírez,Andrés Scotti,Álvaro González,Edinson Cavani,Martín Cáceres,Martín Silva'
JO12='Martín Campaña,Ramón Arias,Diego Polenta,Sebastián Coates,Emiliano Albín,Alexis Rolín,Maximiliano Calzada,Gastón Ramírez,Abel Hernández,Jonathan Urretaviscaya,Matías Aguirregaray,Nicolás Lodeiro,Diego Rodríguez,Tabaré Viudez,Leandro Gelpi,Luis Suárez,Edinson Cavani,Egidio Arévalo Ríos'
for id,t,L in(('copa-america-2015','la *Copa América 2015*',CA15),('copa-america-2007','la *Copa América 2007*',CA07),('confederaciones-2013','la *Copa Confederaciones 2013*',CO13),('juegos-2012','los *Juegos Olímpicos de Londres 2012*',JO12)):
    plantel(id,f'Nombrá un jugador del plantel de Uruguay en {t}',L.split(','),ent=[])
# planteles viejos: RSSSF, uru-squad-wc.html
for y,t,L in((1970,', el del cuarto puesto','Ladislao Mazurkiewicz,Atilio Ancheta,Roberto Matosas,Luis Ubiña,Julio Montero Castillo,Juan Mujica,Luis Cubilla,Pedro Rocha,Víctor Espárrago,Ildo Maneiro,Julio Morales,Héctor Santos,Rodolfo Sandoval,Francisco Cámera,Dagoberto Fontes,Omar Caetano,Rubén Bareño,Alberto Gómez,Oscar Zubía,Julio Cortés,Julio Losada,Walter Corbo'),
 (1986,'','Rodolfo Rodríguez,Nelson Gutiérrez,Eduardo Acevedo,Víctor Diogo,Miguel Bossio,José Batista,Antonio Alzamendi,Jorge Barrios,Jorge da Silva,Enzo Francescoli,Sergio Santín,Fernando Álvez,César Vega,Darío Pereyra,Eliseo Rivero,Mario Saralegui,José Zalazar,Rubén Paz,Venancio Ramos,Carlos Aguilera,Wilmar Cabrera,Celso Otero'),
 (1990,'','Fernando Álvez,Nelson Gutiérrez,Hugo de León,José Oscar Herrera,José Batlle Perdomo,Alfonso Domínguez,Antonio Alzamendi,Santiago Ostolaza,Enzo Francescoli,Rubén Paz,Rubén Sosa,Eduardo Pereira,Daniel Revelez,José Pintos Saldanha,Gabriel Correa,Pablo Bengoechea,Sergio Martínez,Carlos Aguilera,Daniel Fonseca,Rubén Pereira,William Castro,Javier Zeoli')):
    plantel(f'mundial-{y}',f'Nombrá un jugador del plantel de Uruguay en el *Mundial {y}*{t}',L.split(','),ent=[])
MU=[2002,2010,2014,2018,2022,2026];cm=collections.Counter(n for y in MU for n in set(S[f'M{y}']))
for a,b in zip(MU[1:],MU[2:]):
    plantel(f'mundiales-{a}-{b}',f'Nombrá un jugador que haya estado en los planteles de Uruguay de *los Mundiales {a} y {b}*',[n for n in S[f'M{a}'] if n in S[f'M{b}']],ent=[])
plantel('mundiales-3','Nombrá un jugador que haya estado con Uruguay en *3 Mundiales o más* entre 2002 y 2026',[n for n,k in cm.items() if k>=3],ent=[])
plantel('mundiales-1','Nombrá un jugador que haya ido con Uruguay a *un solo Mundial* de los jugados entre 2002 y 2026',[n for n,k in cm.items() if k==1],ent=[])
plantel('mundial-y-america','Nombrá un jugador que haya estado en el plantel del *Mundial 2010* y también en el de la *Copa América 2011*',[n for n in S['M2010'] if n in S['CA2011']],ent=[])
add('goles-mundiales','seleccion','Nombrá un jugador que haya hecho un gol para Uruguay en un Mundial *desde 2002*',niveles([(n,APODO.get(n,[]),i) for i,n in enumerate(reversed('Luis Suárez,Diego Forlán,Edinson Cavani,Diego Godín,Giorgian de Arrascaeta,José María Giménez,Álvaro Recoba,Maximiliano Pereira,Álvaro Pereira,Maximiliano Araújo,Agustín Canobbio,Richard Morales,Darío Rodríguez'.split(',')))]),ent=[])
def hist(id,q,f):
    add(id,'seleccion',q,niveles([(can(v['n']),v['al']|set(APODO.get(can(v['n']),[])),fs(can(v['n']))) for v in IN.values() if f(v)]),ent=[])
F23=', con datos hasta fines de 2023'
hist('50-partidos',f'Nombrá un jugador con *50 partidos o más* en la selección uruguaya{F23}',lambda v:v['caps']>=50)
hist('10-goles',f'Nombrá un jugador con *10 goles o más* en la selección uruguaya{F23}',lambda v:v['gol']>=10)
hist('sin-goles',f'Nombrá un jugador con *30 partidos o más y ningún gol* en la selección uruguaya{F23}. Valen los arqueros',lambda v:v['caps']>=30 and v['gol']==0 and v['fin']>=1970)
hist('debut-80',f'Nombrá un jugador que haya debutado en la selección uruguaya *en los años 80* y haya jugado 20 partidos o más',lambda v:v['caps']>=20 and 1980<=v['ini']<1990)
hist('debut-90',f'Nombrá un jugador que haya debutado en la selección uruguaya *en los años 90* y haya jugado 20 partidos o más',lambda v:v['caps']>=20 and 1990<=v['ini']<2000)
hist('debut-2000',f'Nombrá un jugador que haya debutado en la selección uruguaya *entre 2000 y 2009* y haya jugado 15 partidos o más',lambda v:v['caps']>=15 and 2000<=v['ini']<2010)
hist('debut-2010',f'Nombrá un jugador que haya debutado en la selección uruguaya *entre 2010 y 2019* y tuviera 10 partidos o más a fines de 2023',lambda v:v['caps']>=10 and 2010<=v['ini']<2020)
hist('arqueros',f'Nombrá un *arquero* con 5 partidos o más en la selección uruguaya entre 1960 y 2023',lambda v:v['gk'] and v['caps']>=5 and v['fin']>=1960)
hist('goles-modernos',f'Nombrá un jugador que haya debutado *desde el año 2000* y tuviera *3 goles o más* en la selección uruguaya a fines de 2023',lambda v:v['gol']>=3 and v['ini']>=2000)
hist('60-79','Nombrá un jugador que haya debutado en la selección uruguaya *entre 1960 y 1979* y haya jugado 25 partidos o más',lambda v:v['caps']>=25 and 1960<=v['ini']<1980)
for k in(70,100): hist(f'{k}-partidos',f'Nombrá un jugador con *{k} partidos o más* en la selección uruguaya{F23}',lambda v:v['caps']>=k)
hist('20-goles',f'Nombrá un jugador con *20 goles o más* en la selección uruguaya{F23}',lambda v:v['gol']>=20)
# mundialistas en el torneo local
MUN={N(n):n for y in MU for n in S[f'M{y}']};VIS=collections.defaultdict(list)
for r in D:
    if N(D[r]) in MUN and fama[r]>0:VIS[N(D[r])].append(r)
HOMO={'Diego Pérez','Sebastián Sosa','Pablo García','Emiliano Martínez','Sebastián Cáceres','José Luis Rodríguez','Gustavo Varela','Álvaro Fernández','Diego Rodríguez'}
VIS[N('Álvaro González')]=['Álvaro González Luengo']
mapa={k:v for k,v in VIS.items() if MUN[k] not in HOMO}
MW=[(k,v) for k,v in mapa.items()]

add('mundialista-local','historia',f'Nombrá un jugador que haya ido a un *Mundial* con Uruguay (de 2002 a 2026) y haya hecho un gol en el *Uruguayo* {D0}',niveles([(MUN[k],alias(v[0])|set(APODO.get(MUN[k],[])),fs(MUN[k])) for k,v in MW]),ent=[])
for c in G:
    add(f'mundialista-{N(c)}','historia',f'Nombrá un jugador que haya ido a un *Mundial* con Uruguay (de 2002 a 2026) y haya hecho un gol para *{c}* en el Uruguayo {D0}',niveles([(MUN[k],alias(v[0])|set(APODO.get(MUN[k],[])),fs(MUN[k])) for k,v in MW if v[0] in clubes[c]]),ent=[])
