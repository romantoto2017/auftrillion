import re,json,collections
ABR={'Wanderers':'Wanderers','Maldonado':'Deportivo Maldonado','Torque':'Torque'}
def primera(y,seg='p'):
    t=open(f'r{y}.txt').read().replace('\r','')
    if y==2016.5: return t[t.index('Primera Divisi&oacute;n Profesional',t.index('Primera Divisi&oacute;n Profesional')+40):t.index('Segunda Divisi&oacute;n Profesional',2000)]
    P='\nPrimera División Profesional\n';S='\nSegunda División Profesional\n'
    i=t.index(P,t.index(P)+5); j=t.index(S,i)
    if seg=='s':
        k=re.search(r'\n(Segunda Divisional Amateur de la AUF|Segunda División B Amateur|Primera Divisional Amateur|Tercera Divisional de AUF)\n',t[j:]);return t[j:j+k.start()]
    t=t[i:j]
    for m in ('\nSupercopa','\nCopa de la Liga AUF'):
        k=t.find(m+' ') if m!='\nCopa de la Liga AUF' else t.find(m)
        while k>0 and '|' in t[k:k+60].split('\n')[1]: k=t.find(m,k+5)
        if k>0:t=t[:k]
    return t
FIX=[('66pen;                   to crowd trouble; result stood]','66pen;'),('64og Mat','64og; Mat'),('30 /Dam','30; Dam'),('80 /Álv','80; Álv'),
('Agustín Viana 90+1; Juan Manuel Ortiz 10, Mathías Porcari 46','Juan Manuel Ortiz 10, Mathías Porcari 46; Agustín Viana 90+1'),
('Santiago Silva 88\n','Santiago Silva 88]\n'),(';\n   match interrupted for 15 minutes during second half',''),
('[Gastón Rodríguez Maeso 17, 32, Sergio Blanco 76pen,','[Gastón Rodríguez Maeso 17, 32, Sergio Blanco 76pen;'),
('Malán 53\n','Malán 53]\n'),('Balboa 90+1\n','Balboa 90+1]\n'),('Olivera López, Luis Urruti 15','Olivera López 1, Luis Urruti 15'),
('14, 23: Dio','14, 23; Dio'),('Bergessio 19. ','Bergessio 19, '),('78pen\n[Apr 3]','78pen]\n[Apr 3]'),('45+1pen\nCerrito','45+1pen]\nCerrito'),
('Mayuncaldi 90+6\n','Mayuncaldi 90+6]\n'),
('[Cristian Olivera Ibarra 30,             87\' due to crowd trouble; goal records unchanged]\n','[Cristian Olivera Ibarra 30,'),
('52pen;   ineligible player; goal records unchanged]\n','52pen;'),('Viana 5. Á','Viana 5, Á'),
('19, 46,      referee by Cerro; result stood]\n','19, 46,'),('Rosano 31.\n','Rosano 31,\n'),
('10,             result stood, Cerro 1 point deducted]\n','10,'),('Berroa 80\nDef','Berroa 80]\nDef'),('  [NO Hubo.\n',''),('Suárez 8ec','Suárez 8og')]
def names(side):
    side=re.sub(r"\s+",' ',side).strip().rstrip(';,')
    out=[];cur=None
    for tok in [x.strip() for x in side.split(',') if x.strip()]:
        m=re.match(r"^([^\d]*?)\s*(\d+(?:\s?\+\d+)?)?\s*((?:pen|ogc?|ec|p)?\.?)$",tok.strip())
        if not m: return None
        n=m[1].strip()
        if n: cur=n
        if not cur or not m[2]: return None
        out.append((cur,'og' if re.search('og|ec',m[3]) else m[3]))
    return out
def partidos(txt):
    for a,b in FIX: txt=txt.replace(a,b)
    txt=re.sub(r' / (?=[A-ZÁÉÍÓÚ])','; ',txt)
    L=txt.split('\n');res=[];mal=[];i=0;fase='';ronda=''
    while i<len(L):
        l=L[i]
        if re.match(r'^(Torneo|Championship|Tabla|Final|Semifinal|Relegation|Round|Serie|Grupo|Competencia|Regular)',l): 
            (fase:=l.strip())
        m=re.match(r"^(\S.*?)\s{1,}(\d+)-\s?(\d+)\s+(\S.*?)\s*(\[.*)?$",l)
        if m and not re.match(r'^\s*\d+\.',l) and len(m[1])<24:
            h,a,b,v=m[1].strip(),int(m[2]),int(m[3]),m[4].strip();v=re.sub(r'\s{2,}.*','',v)
            k=i+1;det=''
            while k<len(L) and L[k].strip()=='' and k<i+1:k+=1
            if k<len(L) and L[k].lstrip().startswith('[') and L[k].startswith(' '):
                while k<len(L):
                    det+=' '+L[k].strip()
                    if ']' in L[k]:break
                    k+=1
                d=det.strip()[1:].split(']')[0]
                if a and b: s=d.split(';')
                elif a: s=[d,'']
                else: s=['',d]
                if len(s)==2:
                    x,y=names(s[0]) if s[0].strip() else [],names(s[1]) if s[1].strip() else []
                    if x is not None and y is not None and len(x)==a and len(y)==b: res.append((fase,h,v,a,b,x,y));i=k+1;continue
                mal.append((l,d))
            elif a+b==0: res.append((fase,h,v,0,0,[],[]))
            else: mal.append((l,'sin detalle'))
        i+=1
    return res,mal
EXTRA={2012:[('Danubio','Racing','Mathías Guzmán','Aníbal Hernández'),('Fénix','Racing','Martín Cardozo,Cecilio Waterman','Rodrigo Pastorini,Rodrigo Pastorini,Manuel Fernández')],
2015:[('Cerro','Peñarol','','Jonathan Sandoval,Marcelo Danubio Zalayeta,Luis Aguiar')],2017:[('Sud América','Danubio','Agustín González Pereira','Abdiel Arroyo')],
2018:[('Liverpool','Boston River','Federico Martínez Berroa,Sebastián Píriz','Maximiliano Callorda,Maximiliano Callorda')],
2019:[('Progreso','Cerro','Emanuel Gularte','José Luis Tancredi')],
2020:[('Fénix','River Plate','Luciano Nequecaur','Douglas Matías Arezo Martínez'),('Wanderers','Progreso','Maximiliano Pérez Tambasco','Fabricio Fernández Pertusso,Rodrigo Viega Alves,Esteban González Maciel')],
2021:[('Cerro Largo','Nacional','Leandro Otormín Fumero','Mario Risso Caffiro')]}
def temporada(y):
    r,_=partidos(primera(y))
    for h,v,a,b in EXTRA.get(y,[]):
        a=[(n,'') for n in a.split(',') if n];b=[(n,'') for n in b.split(',') if n];r.append(('Round',h,v,len(a),len(b),a,b))
    return r
if __name__=='__main__':
    for y in range(2010,2027):
        r,m=partidos(primera(y));print(y,len(r),len(m),[(a[:45],b[:110]) for a,b in m[:7]]); print('   ',sorted({x[1] for x in r}|{x[2] for x in r}))
