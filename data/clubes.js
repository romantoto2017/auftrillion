// Temporada 2027. Danubio va en la A por pedido, aunque descendió en 2026.
// En la D hay 11 clubes confirmados (Rincón ascendió y no bajó nadie): con vos son 12.
const c = (id, nombre) => ({ id, nombre });
export const DIVISIONES = [
  { id: 'lib', nombre: 'Copa Libertadores', corto: 'la Libertadores', clubes: [
    c('flamengo', 'Flamengo'), c('palmeiras', 'Palmeiras'), c('boca', 'Boca Juniors'), c('fluminense', 'Fluminense'),
    c('sao-paulo', 'São Paulo'), c('estudiantes', 'Estudiantes (LP)'), c('gremio', 'Grêmio'), c('santos', 'Santos'),
    c('cruzeiro', 'Cruzeiro'), c('ldu', 'LDU Quito'), c('cerro-porteno', 'Cerro Porteño'), c('barcelona-sc', 'Barcelona SC')] },
  { id: 'a', nombre: 'Primera División', corto: 'la A', clubes: [
    c('nacional', 'Nacional'), c('penarol', 'Peñarol'), c('defensor', 'Defensor Sporting'), c('liverpool', 'Liverpool'),
    c('wanderers', 'Wanderers'), c('danubio', 'Danubio'), c('racing', 'Racing'), c('cerro', 'Cerro'),
    c('boston-river', 'Boston River'), c('torque', 'Montevideo City Torque'), c('juventud', 'Juventud'), c('plaza-colonia', 'Plaza Colonia')] },
  { id: 'b', nombre: 'Segunda División', corto: 'la B', clubes: [
    c('progreso', 'Progreso'), c('cerro-largo', 'Cerro Largo'), c('river-plate', 'River Plate'), c('fenix', 'Fénix'),
    c('miramar-misiones', 'Miramar Misiones'), c('atenas', 'Atenas'), c('tacuarembo', 'Tacuarembó'), c('la-luz', 'La Luz'),
    c('bella-vista', 'Bella Vista'), c('bella-italia', 'Bella Italia'), c('oriental', 'Oriental'), c('paysandu', 'Paysandú')] },
  { id: 'c', nombre: 'Primera Divisional C', corto: 'la C', clubes: [
    c('cerrito', 'Cerrito'), c('rampla', 'Rampla Juniors'), c('uruguay-montevideo', 'Uruguay Montevideo'), c('artigas', 'Artigas'),
    c('platense', 'Platense'), c('salto', 'Salto'), c('canadian', 'Canadian'), c('alto-peru', 'Alto Perú'),
    c('deportivo-italiano', 'Deportivo Italiano'), c('lsm', 'Deportivo LSM'), c('mar-de-fondo', 'Mar de Fondo'), c('rincon', 'Rincón')] },
  { id: 'd', nombre: 'Divisional D', corto: 'la D', clubes: [
    c('dilio', 'Dilio Sport'), c('keguay', 'Keguay'), c('liffa', 'Liffa'), c('academia', 'Academia'),
    c('boca-juniors-mvd', 'Montevideo Boca Juniors'), c('deportivo-cem', 'Deportivo CEM'), c('estudiantes-del-plata', 'Estudiantes del Plata'),
    c('melilla', 'Deportivo Melilla'), c('nuevo-casabo', 'Nuevo Casabó'), c('paso-de-la-arena', 'Paso de la Arena'), c('real-montevideo', 'Real Montevideo')] },
];
