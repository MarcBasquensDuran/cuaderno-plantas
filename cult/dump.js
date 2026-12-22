const fs=require('fs'),vm=require('vm');
const D=__dirname+'/../';
global.window={};require(D+'packs.js');
const h=fs.readFileSync(D+'index.html','utf8');
const i=h.indexOf('const PL=['), a=i<0?h.search(/(const|let|var) PL\s*=/):i;
let d=0,k=h.indexOf('[',a),s=k,q=null;
for(;k<h.length;k++){const c=h[k];if(q){if(c==='\\')k++;else if(c===q)q=null;continue}if(c==="'"||c==='"'||c==='`'){q=c;continue}if(c==='[')d++;if(c===']'&&--d===0)break}
const base=vm.runInNewContext('('+h.slice(s,k+1)+')',{R:(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i)});
module.exports={PL:base.concat(window.NEWPL.filter(p=>!base.some(b=>b.id===p.id))),REM:window.REM,base:base.length};
