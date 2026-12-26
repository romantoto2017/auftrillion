import re
from sec import *
from val import cl as club
H={'2013-14':['Entrenador inicial','Cambios de entrenador'],'2014-15':['Entrenadores','Cambios de entrenador'],'2019':'Entrenadores actuales','2011-12':'Entrenadores','2012-13':'Entrenadores','2020':'Entrenadores','2021':'Entrenadores','2022':'Entrenadores','2023':'Entrenadores','2024':'Entrenadores','2025':'Entrenadores','2026':'Entrenadores'}
NOC=re.compile(r'(?i)^(equipo|club|entrenador|torneo|jornada|fecha|cesado|renuncia|\||!|\{|\}|v$|nota|racing|cerro|.*(español|plate|juniors|nacional|largo|wanderers|colonia|torque|misiones|sisley|am[eé]rica|spanish|uruguay$|sporting|maldonado|vista|river|danubio$|liverpool|pe[ñn]arol|progreso$|juventud|rentistas|f[eé]nix|cerrito|villa|la luz|atenas|albion|tacuaremb))')
def dts(y):
    s='|'.join(cl(sec('Campeonato Uruguayo de Primera División '+y,h)) for h in (H[y] if isinstance(H[y],list) else [H[y]]))
    s=re.sub(r'<sup>.*?</sup>|<small>.*?</small>|\([^)]*\)|\{\{[^}]*\}\}|<[^>]*>','|',s,flags=re.S)
    out={};FIX={'Martín "Tato" García':'Martín García','Jorge Gonçálvez':'Jorge Gonçalves','Manuel Keosseián':'Manuel Keosseian','Heber Silva Cantera':'Héber Silva Cantera','Ricardo Ortíz':'Ricardo Ortiz','Alejandro Capuccio':'Alejandro Cappuccio','Danielo Nuñez':'Danielo Núñez','Alvaro Pintos':'Álvaro Pintos','Luis "Ronco" López':'Luis López','Marcelo Russo':'Marcelo Russomando','Raúl Moller':'Raúl Möller','Rubén Da Silva':'Rubén da Silva','Jorge Da Silva':'Jorge da Silva'}
    for p in re.split(r'\||\n|!!| - | – | y ',s):
        p=re.sub(r'\s+',' ',p).strip(" '’!-").strip()
        if len(p)<5 or len(p)>32 or re.search(r'\d|=|:|\.\.',p) or ' ' not in p or NOC.match(p): continue
        if re.match(r'Partidos dir|Tipo de|Posición|Común|Fin del|Montevideo C|Mutuo|Malos|Motivo|Fecha|el com|Elección|Fin|Nuevos|Peligro|Reducción|Rescisión|derrota|vs|Mal|DT |Pérdida|Diferencias|Julio C\. ',p):continue
        out.setdefault(FIX.get(p,p),1)
    return list(out)
if __name__=='__main__':
    for y in H: r=dts(y);print(y,len(r),r)
