require('./c1.js');require('./c2.js');require('./c3.js');require('./c5.js');
const {C}=require('./_a.js'),H=require('./c4.js'),U=require('./gastro.js');
const {PL}=require('./dump.js');const fs=require('fs');
let bad=[];
for(const p of PL){if(p.huerto){if(!H.some(h=>h[0]===p.id))bad.push('H falta '+p.id)}else if(!C[p.id])bad.push('C falta '+p.id)}
for(const h of H){if(h.length!==5)bad.push('H campos '+h[0]);if(!PL.some(p=>p.id===h[0]&&p.huerto))bad.push('H sobra '+h[0])}
for(const id in C){const c=C[id];for(const k of['ms','me','mp'])if(!Array.isArray(c[k]))c[k]=[];
  for(const k of['c','x','o'])if(!Array.isArray(c[k]))bad.push('lista '+k+' '+id);
  if(c.d&&(!c.c.length||!c.l||!c.t||!c.s||!c.r||!c.m))bad.push('incompleta '+id);
  if(!c.d&&!c.w)bad.push('sin motivo '+id);
  for(const m of[...c.ms,...c.me,...c.mp])if(!(m>=1&&m<=12))bad.push('mes '+id)}
if(bad.length){console.log(bad);process.exit(1)}
// resumen corregido de las que decían «no se cultiva» y sí se puede
const RES={gavo:'No es habitual cultivarla, pero se puede: es rústica y mejora la tierra.',herniaria:'No es habitual cultivarla, pero va bien entre piedras y en suelos arenosos.',melilot:'No hace falta cultivarla para casa, pero es muy buena para las abejas y como abono verde.',frangula:'Se planta como arbusto para la fauna, no para hacer remedios en casa.',centinodia:'Crece sola en suelos pisados; casi nunca hace falta sembrarla.',fumaria:'Crece sola en huertos; si no la tienes, se puede sembrar en otoño.',pi:'No se planta para coger yemas: tarda muchos años. Si lo quieres como árbol, así se hace.'};

// traducir los términos vagos a algo que se pueda hacer
const RI=[[/^(Casi nada|Nada)/,'En el suelo, solo si pasan 3–4 semanas sin llover en verano. En maceta, cuando la tierra esté seca del todo.'],
[/^(Muy poc|Poc)/,'En verano, cada 10–15 días en el suelo; en maceta, cuando esté seca hasta la mitad.'],
[/^Moderad/,'En verano, una vez por semana en el suelo; en maceta, cada 3–4 días.'],
[/^(Regular|Riego)/,'En verano, dos veces por semana en el suelo; en maceta, cada 1–2 días. Comprueba antes con el dedo.'],
[/^(Frecuente|Abundante|Constante|Permanente)/,'En verano, en maceta, casi a diario; en el suelo, cada 2–3 días.']];
const MIX={seca:'Mitad sustrato universal y mitad arena gruesa o grava fina.',fresca:'2 partes de sustrato universal, 1 de compost y 1 de perlita, con acolchado encima.',humeda:'3 partes de sustrato universal y 1 de compost.',acida:'Sustrato para plantas ácidas (tierra de brezo) con un poco de arena.',anual:'2 partes de sustrato universal, 1 de compost y 1 de perlita.',huertoc:'2 partes de sustrato universal, 1 de compost y 1 de perlita.',fruita:'2 partes de sustrato universal, 1 de compost y 1 de perlita.',arbol:'En el suelo, rellena el hoyo con la misma tierra que sacaste y echa un cubo de compost por encima, no dentro.'};
let nr=0;
for(const id in C){const c=C[id];if(!c.l||c.l==='—')continue;
  if(/primer/i.test(c.r)&&!/cada|semana|diario/.test(c.r)){c.r+=(c.g==='arbol'?'. En esos veranos, 20–40 litros cada 1–2 semanas, de una vez; después, solo en sequías largas.':'. Ese tiempo, una vez por semana en verano; después, solo en sequías largas.');nr++}
  else if(!/[cC]ada|semana|diario|El de la lluvia|vacía el plato|centímetros|cm de arriba/.test(c.r)){const m=RI.find(x=>x[0].test(c.r));if(m){c.r=c.r.replace(/\.$/,'').replace(/ (siempre )?en verano$/,'')+'. '+(c.g==='arbol'&&/^(Regular|Frecuente|Abundante|Constante|Permanente)/.test(c.r)?'Los primeros 3–4 veranos, unos 40 litros cada semana, de una vez; después, si el sitio no es húmedo, riego de apoyo en las sequías.':m[1]);nr++}else console.log('riego sin traducir',id,c.r)}
  if(!/hora|metro|de joven/.test(c.l)&&c.g!=='casa'){const so=/[Ss]ol/.test(c.l),ms=/media sombra/i.test(c.l);const ex=so&&ms?'desde 3 horas de sol al día':/^Sombra/.test(c.l)?'con 0–3 horas de sol le basta':ms?'3–6 horas de sol, mejor de mañana':so?'6 horas o más al día':'';if(ex)c.l+=' ('+ex+')'}
  const f=c.t.match(/^(?:La raíz aguanta|Aguanta)(?: hasta unos| hasta)? –(\d+)/);
  if(f&&c.g!=='casa'){const n=+f[1];const an=c.g==='anual';c.t=c.t.replace(/\.$/,'')+'. '+(n>=20?'No le asusta ni el invierno de montaña.':n>=15?'Sin problema en la costa y en el interior.':n>=8?'Bien en la costa y en el interior no muy frío; en la montaña, protégela.':an?'En la costa puede pasar el invierno fuera; en el interior, siémbrala en primavera.':'Fuera todo el año solo en la costa; en el interior, en maceta que puedas resguardar.')}
  if(MIX[c.g])c.mix=MIX[c.g];
}
console.log('riegos concretados',nr);
const HU={};H.forEach(([id,d,m,t,e])=>HU[id]={d:+d,m,t,e});
fs.writeFileSync(__dirname+'/../cultivo.js','/* Guías de cultivo y clasificación por uso. Generado por cult/build.js */\nwindow.CULTIVO='+JSON.stringify(C)+';\nwindow.CULTRES='+JSON.stringify(RES)+';\nwindow.HUERTO1='+JSON.stringify(HU)+';\nwindow.USO='+JSON.stringify(U)+';\n');
console.log('fichas',Object.keys(C).length,'huerto',H.length,'bytes',fs.statSync(__dirname+'/../cultivo.js').size);
