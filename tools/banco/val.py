from goles import *
A={'maldonado':'Maldonado','torque':'Torque','plaza':'Plaza','tanque':'El Tanque','defensor':'Defensor Sporting','sud am':'Sud América','villa esp':'Villa Española','villa ter':'Villa Teresa','la luz':'La Luz','miramar':'Miramar Misiones','central esp':'Central Español','bella vista':'Bella Vista','cerro largo':'Cerro Largo','rampla':'Rampla Juniors','boston':'Boston River','river':'River Plate'}
def cl(n):
    l=n.lower()
    for k,v in A.items():
        if k in l:return v
    for v in 'Nacional Peñarol Danubio Liverpool Wanderers Racing Cerrito Cerro Fénix Progreso Juventud Rentistas Atenas Tacuarembó Albion'.split():
        if v.lower() in l:return v
    return n
if __name__=='__main__':
  for y in [*range(2010,2017),2016.5,*range(2017,2027)]:
    t=primera(y);r=temporada(y);m=partidos(t)[1];g=collections.Counter();pj=collections.Counter()
    for x in r:
        if x[0].startswith(('Final','Semifinal','Championship','Relegation','Tabla')) : continue
        g[x[1]]+=x[3];g[x[2]]+=x[4];pj[x[1]]+=1;pj[x[2]]+=1
    k=t.find('\nTabla Anual 20') if y>2010 else t.find('\nAggregate Table'); 
    tb={}
    for a in re.finditer(r'^\s*\d+\.(.+?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)',t[k:],re.M):
        tb.setdefault(cl(a[1]),(int(a[2]),int(a[6])))
    bad={c:(pj[c],g[c],tb.get(c)) for c in g if tb.get(c)!=(pj[c],g[c])}
    print(y,len(r),len(tb),'mal',[(a[:44],b[:70]) for a,b in m],'DIF',bad)
