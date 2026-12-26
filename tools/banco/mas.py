# Segunda tanda de consignas. gen2.py la agrega al final del banco, sin tocar los días anteriores.
PF=lambda r:r in clubes['Nacional'] or r in clubes['Peñarol']
por=collections.defaultdict(lambda:collections.defaultdict(collections.Counter)) # club → jugador → {temporada: goles}
for y,c,o,r,m,k in GOL: por[c][r][y]+=1
TE='hecho un gol para *{}* en el Uruguayo'
# compañeros: hicieron goles en las mismas temporadas que un ídolo
for c in G:
    for r,ys in por[c].items():
        if pf(r)<66 or len(ys)<2:continue
        t={x:sum(v[y] for y in ys)/2 for x,v in por[c].items() if x!=r and set(v)&set(ys)}
        T_=[yy(y) for y in sorted(ys)]
        if len(t)>=10 and len(ys)<=6:add(f'junto-a-{N(D[r]).replace(" ","-")}-{N(c)}','junto',f'Nombrá un jugador que haya {TE.format(c)} en alguna de las temporadas en las que también los hizo *{D[r]}* ({", ".join(T_[:-1])} y {T_[-1]})',dejug(t),ent=[c+'gol',D[r]])
# nombre de pila e inicial del apellido, solo goleadores de los grandes
ambos=collections.Counter({r:sum(clubes[c][r] for c in G) for r in tot if PF(r)})
pila=collections.defaultdict(dict);ini=collections.defaultdict(dict)
for r,n in ambos.items():
    pila[D[r].split()[0]][r]=n/3
    w=D[r].split();ap={s[0] for x in miem[r] for s in [info[x][1]] if s}
    a=next((x for x in ap if D[r].endswith(' '+x) or f' {x} ' in D[r]),w[-1])
    for l in {N(a)[0],N(w[-1])[0] if a.lower().startswith('d') else N(a)[0]}: ini[l.upper()][r]=n/3 # "de los Santos" vale con D y con S
for n,t in pila.items():
    if len(t)>=8:add(f'se-llama-{N(n)}','nombre',f'Nombrá un jugador llamado *{n}* que haya hecho un gol para *Nacional o Peñarol* en el Uruguayo {D0}',dejug(t),ent=['nombre'])
for l,t in ini.items():
    if 10<=len(t):add(f'apellido-{l.lower()}','nombre',f'Nombrá un jugador con apellido que *empiece con {l}* que haya hecho un gol para *Nacional o Peñarol* en el Uruguayo {D0}',dejug(t),ent=['nombre'])
# goleadas, cinco goles en un año, triunfos
marc=collections.Counter((e[5],e[1]) for e in GOL)
for c in G:
    for a,b,tx in((2010,2014,'2009-10 y 2013-14'),(2015,2018,'2014-15 y 2018'),(2019,2022,'2019 y 2022'),(2023,2026,'2023 y 2026')):
        add(f'goleada-{N(c)}-{a}','jugada',f'Nombrá un jugador que haya hecho un gol en un partido en el que *{c} metió 4 o más*, por el Uruguayo *entre {tx}*',dejug(cuenta(lambda e:SI(c,a,b)(e) and marc[e[5],c]>=4)),ent=[c+'goleada'])
        add(f'5-en-un-uruguayo-{N(c)}-{a}','jugada',f'Nombrá un jugador que haya hecho *5 goles o más en un mismo Uruguayo* para *{c}*, *entre {tx}*',dejug({r:1 for r,v in por[c].items() if any(a<=y<=b and n>=5 for y,n in v.items())}),ent=[c+'cinco'])
        add(f'gol-unico-{N(c)}-{a}','jugada',f'Nombrá un jugador que haya hecho *un solo gol* para *{c}* en los Uruguayos *entre {tx}*',dejug({r:1 for r,v in por[c].items() if sum(n for y,n in v.items() if a<=y<=b)==1}),ent=[c+'unico'])
# rivales que no daban para un solo grande
for r in sorted({o for y,c,o,*_ in GOL if c in G}-set(G)):
    t=cuenta(lambda e:e[1] in G and e[2]==r)
    if len(t)>=11 and not any(q['id'].startswith(f'a-{N(cn(r))}-'.replace(' ','-')) for q in Q):add(f'a-{N(cn(r))}-grandes'.replace(' ','-'),'rival',f'Nombrá un jugador que le haya hecho un gol a *{cn(r)}* jugando para *Nacional o Peñarol* en el Uruguayo, {D0}',dejug(t),ent=['a'+r])
# clubes: víctimas de más jugadores y resultados
hechos={q['id'] for q in Q}
for r,n in tot.most_common(400):
    vi=collections.Counter(e[2] for e in GOL if e[3]==r);id=f'victimas-{N(D[r]).replace(" ","-")}'
    if pf(r)>=57 and len(vi)>=9 and id not in hechos:clubs(id,f'Nombrá un club al que *{D[r]}* le haya hecho un gol por el Uruguayo entre {yy(min(per[r]))} y {yy(max(per[r]))}',vi,{c:3*x for c,x in vi.items()},ent=['club',D[r]])
for a,b,tx in((2010,2013,'2009-10 y 2012-13'),(2014,2018,'2013-14 y 2018'),(2019,2022,'2019 y 2022'),(2023,2026,'2023 y 2026')):
    for g in G:
        e_=collections.Counter();v_=collections.Counter();m3=collections.Counter()
        for y,h,v,x,z in RES:
            if not a<=y<=b or g not in(h,v):continue
            o,gc=(v,z) if h==g else (h,x)
            e_[o]+=x==z;v_[o]+=h==g and z>x;m3[o]+=gc>=3
        for id,q,w in(('empato-con',f'*empatado con {g}*',e_),('gano-de-visita-a',f'*ganado a {g} jugando de visitante*',v_),('tres-a',f'hecho *3 goles o más a {g} en un partido*',m3)):
            w=+w
            if len(w)>=8:clubs(f'{id}-{N(g)}-{a}',f'Nombrá un club que haya {q} por el Uruguayo entre {tx}'.replace('haya *ganado a','le haya *ganado a').replace('haya hecho *3','le haya hecho *3'),w,{c:3*n for c,n in w.items()},ent=['club',g+'r'])
# cruces: dos rivales, dos temporadas salteadas, caras nuevas
RIV=['Defensor Sporting','Danubio','Liverpool','Wanderers','River Plate','Cerro','Fénix','Racing','Cerro Largo','Boston River']
for c in G:
    le=collections.defaultdict(collections.Counter)
    for e in GOL:
        if e[1]==c:le[e[2]][e[3]]+=1
    for i,(a,b) in enumerate(itertools.combinations(RIV,2)):
        t={r:min(le[a][r],le[b][r]) for r in le[a] if r in le[b]}
        if len(t)>=14:add(f'le-hizo-a-dos-{N(a)}-{N(b)}-{N(c)}'.replace(' ','-'),'cruce',f'Nombrá un jugador que les haya hecho goles *a {a} y también a {b}* jugando para *{c}* en el Uruguayo, {D0}',dejug(t),ent=['a'+a,'a'+b,c+'riv'])
    for i,y in enumerate(Y):
        if i+1<len(Y):
            z=Y[i+1];t={r:v[z] for r,v in por[c].items() if v[z] and not v[y]}
            if len(t)>=9 and not(c=='Peñarol' and 2011 in(y,z)):add(f'nuevos-{N(c)}-{idy(z)}','cruce',f'Nombrá un jugador que haya hecho un gol para *{c}* en el *{ST(z)}* pero *no* en el *{ST(y)}*',dejug(t),ent=[c+'gol',c+str(z)])
        for z in Y[i+2:i+4]:
            t={r:(v[y]+v[z])/2 for r,v in por[c].items() if v[y] and v[z]}
            if len(t)>=8 and not(c=='Peñarol' and 2011 in(y,z)):add(f'saltadas-{N(c)}-{idy(y)}-{idy(z)}','cruce',f'Nombrá un jugador que haya hecho goles para *{c}* en el *{ST(y)}* y también en el *{ST(z)}*',dejug(t),ent=[c+'gol',c+str(y),c+str(z)])
# por temporada: los que metieron varios, y los que también gritaron goles con otra camiseta
for c in G:
    for y in Y:
        if c=='Peñarol' and y==2011:continue
        t={r:v[y]/3 for r,v in por[c].items() if v[y]>=3}
        if len(t)>=8:add(f'3-goles-{N(c)}-{idy(y)}','tres',f'Nombrá un jugador que haya hecho *3 goles o más* para *{c}* en el *{ST(y)}*',dejug(t),ent=[c+'gol',c+str(y)])
        t={r:v[y] for r,v in por[c].items() if v[y] and any(clubes[b][r] for b in clubes if b!=c)}
        if len(t)>=9:add(f'otra-camiseta-{N(c)}-{idy(y)}','otra',f'Nombrá un jugador que haya hecho un gol para *{c}* en el *{ST(y)}* y que también haya hecho alguno para *otro club* en el Uruguayo, {D0}',dejug(t),ent=[c+'gol',c+str(y)])
# selección: planteles cruzados
TO={'M2002':'el Mundial 2002','CA2007':'la Copa América 2007','M2010':'el Mundial 2010','CA2011':'la Copa América 2011','CO2013':'la Copa Confederaciones 2013','M2014':'el Mundial 2014','CA2015':'la Copa América 2015','M2018':'el Mundial 2018','CA2019':'la Copa América 2019','CA2021':'la Copa América 2021','M2022':'el Mundial 2022','CA2024':'la Copa América 2024','M2026':'el Mundial 2026'}
S.update(CA2007=[can(x) for x in CA07.split(',')],CO2013=[can(x) for x in CO13.split(',')],CA2015=[can(x) for x in CA15.split(',')])
DE={k:('d'+v if v.startswith('el ') else 'de '+v) for k,v in TO.items()}
an=lambda k:int(k[-4:])
for a,b in itertools.combinations(TO,2):
    L=[n for n in S[a] if n in S[b]];F=[n for n in S[b] if n not in S[a]]
    if len(L)>=8 and an(b)-an(a)>=2 and {a,b}!={'M2010','CA2011'} and not(a[0]==b[0]=='M' and an(b)-an(a)==4):
        plantel(f'planteles-{a}-{b}'.lower(),f'Nombrá un jugador que haya estado en los planteles de Uruguay *{DE[a]}* y también *{DE[b]}*',L,ent=[])
    if len(F)>=9 and 1<=an(b)-an(a)<=4 and list(TO).index(b)-list(TO).index(a)<=2:
        plantel(f'nuevos-{a}-{b}'.lower(),f'Nombrá un jugador que haya estado en el plantel de Uruguay *{DE[b]}* pero *no* en el *{DE[a]}*',F,ent=[])
lista('anios-copa-america','seleccion','Nombrá un *año* en el que Uruguay haya ganado la *Copa América*','2011,1995,1987,1983,1967,1916,1942,1956,1935,1959,1924,1926,1923,1920,1917',ent=['anio'])
lista('anios-mundial','seleccion','Nombrá un *año* en el que Uruguay haya jugado un *Mundial*','2010,1930,1950,2018,2014,2022,2026,2002,1970,1990,1986,1974,1954,1966,1962',ent=['anio'])
# más carreras (Wikipedia en español), de más a menos conocido
crack('dario-silva','Darío Silva','Peñarol,Defensor Sporting=Defensor,Málaga,Sevilla,Cagliari,Espanyol=Español,Portsmouth')
crack('ruben-sosa','Rubén Sosa','Nacional,Inter de Milán=Inter|Inter Milan|Internazionale,Lazio,Danubio,Zaragoza=Real Zaragoza,Borussia Dortmund=Dortmund|Borussia,Racing=Racing de Montevideo,Logroñés,Shanghái Shenhua=Shenhua|Shanghai')
crack('fonseca','Daniel Fonseca','Nacional,Juventus=Juve,Napoli=Nápoles,Roma,Cagliari,River Plate=River,Como')
crack('palito-pereira','el Palito Pereira (Álvaro Pereira)','Nacional,Inter de Milán=Inter|Inter Milan,Porto=Oporto,São Paulo=San Pablo,Estudiantes=Estudiantes de La Plata,Argentinos Juniors=Argentinos,Cerro Porteño,Getafe,River Plate=River|River Plate de Uruguay,Quilmes,Miramar Misiones=Miramar,Cluj=CFR Cluj,Estudiantes de Mérida=Mérida,Sereď=Sered|SKF Sered')
crack('carlos-bueno','Carlos Bueno','Peñarol,Boca Juniors=Boca,PSG=Paris Saint-Germain|París Saint-Germain|París,San Lorenzo,Real Sociedad,Sporting de Lisboa=Sporting,Universidad de Chile=La U,Belgrano,Liverpool,Argentinos Juniors=Argentinos,Querétaro,Universidad Católica=Católica,San Martín de San Juan=San Martín,Cerro Largo,Sarmiento=Sarmiento de Junín,Santa Tecla')
crack('chevanton','Javier Chevantón','Danubio,Lecce,Sevilla,Liverpool,Mónaco=Monaco,Atalanta,Colón=Colón de Santa Fe,Queens Park Rangers=QPR')
crack('lodeiro','Nicolás Lodeiro','Nacional,Boca Juniors=Boca,Botafogo,Ajax,Corinthians,Seattle Sounders=Seattle,Orlando City=Orlando,Houston Dynamo=Houston')
crack('bergessio','Gonzalo Bergessio','Nacional,San Lorenzo,Catania,Racing=Racing de Avellaneda,Vélez=Vélez Sarsfield,Benfica,Sampdoria,Platense,Saint-Étienne=Saint Etienne,Atlas,Instituto=Instituto de Córdoba,Tristán Suárez')
