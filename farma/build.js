const fs=require('fs');const {PL}=require('../cult/dump.js');
const F={secc:[['que','Qué es'],['hace','Qué hace en el cuerpo'],['como','Cómo se saca y se usa'],['ojo','Precauciones'],['junta','Con qué no mezclarlo'],['sabe','Qué se sabe de verdad']],
grupos:{calma:['🫧','Calman y protegen'],aroma:['🌬','Aromáticos'],digestion:['🍽','Digestión'],nervios:['🌙','Nervios y sueño'],dolor:['🩹','Dolor e inflamación'],pecho:['🫁','Tos y pecho'],corazon:['❤','Circulación'],orina:['💧','Orina'],color:['🎨','Colores para teñir'],veneno:['☠','Venenos y tóxicos']},
riesgo:{1:'Suave',2:'Con cuidado',3:'Solo con consejo profesional',4:'Veneno: no usar'},
lecc:require('./lecciones.js'),pa:require('./principios.js'),pt:require('./terminos.js').sort((a,b)=>a[0].localeCompare(b[0],'es'))};
const ids=new Set(PL.map(p=>p.id)),bad=[];const seen=new Set();
for(const x of F.pa){if(seen.has(x.id))bad.push('dup '+x.id);seen.add(x.id);if(!F.grupos[x.g]||!F.riesgo[x.r])bad.push('grupo '+x.id);for(const [k] of F.secc)if(!x[k])bad.push(x.id+' sin '+k);for(const p of x.pl)if(!ids.has(p))bad.push(x.id+': no existe '+p)}
for(const l of F.lecc){const s=new Set();for(const [k,t,d] of l.s){if(!k||!t||!d||s.has(k))bad.push(l.id+' sección '+k);s.add(k)}for(const q of l.test)if(!(q.c<q.o.length))bad.push('test '+l.id)}
if(bad.length){console.log(bad);process.exit(1)}
fs.writeFileSync(__dirname+'/../farma.js','/* Microcurso de principios activos. Se edita en farma/*.js y se genera con: node farma/build.js */\nwindow.FARMA='+JSON.stringify(F)+';\n');
const con=new Set(F.pa.flatMap(x=>x.pl));console.log('lecciones',F.lecc.length,'principios',F.pa.length,'términos',F.pt.length,'plantas enlazadas',con.size,'bytes',fs.statSync(__dirname+'/../farma.js').size);
console.log('medicinales sin principio:',PL.filter(p=>!con.has(p.id)&&!p.huerto&&!p.tags.includes('madera')&&!p.tags.includes('taller')).map(p=>p.id).join(' '));
