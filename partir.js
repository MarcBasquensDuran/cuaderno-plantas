/* Parte packs.js (la fuente, completa) en dos para que la app abra antes:
   datos.js = plantas y packs; rem.js = remedios, que se cargan después de pintar la lista. */
const fs=require('fs');const D=__dirname+'/';global.window={};require(D+'packs.js');
const {PACKS,REM,NEWPL}=window;const j=x=>JSON.stringify(x).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
fs.writeFileSync(D+'datos.js','/* Generado por partir.js a partir de packs.js: no editar. */\nwindow.PACKS='+j(PACKS)+';\nwindow.REM={};window.REMIDS='+j(Object.keys(REM))+';\nwindow.NEWPL='+j(NEWPL)+';\n');
fs.writeFileSync(D+'rem.js','/* Generado por partir.js a partir de packs.js: no editar. */\nObject.assign(window.REM,'+j(REM)+');\n');
const back={};global.window=back;eval(fs.readFileSync(D+'datos.js','utf8'));eval(fs.readFileSync(D+'rem.js','utf8'));
if(j(back.PACKS)!==j(PACKS)||j(back.NEWPL)!==j(NEWPL)||j(back.REM)!==j(REM)){console.error('MAL: lo partido no es igual que packs.js');process.exit(1)}
const z=require('zlib');console.log('datos',Math.round(z.gzipSync(fs.readFileSync(D+'datos.js')).length/1024),'KB · rem',Math.round(z.gzipSync(fs.readFileSync(D+'rem.js')).length/1024),'KB ·',Object.keys(REM).length,'remedios, iguales que packs.js');
