// id, grupo, dificultad(0 no cultivar,1 fácil,2 media,3 difícil), vida, luz, frío, suelo, riego, espacio y maceta, siembra[], plantar/esqueje[], poda[], pasos[], problemas[], consejos[], primera cosecha, aviso
const C={};const A=(id,g,d,v,l,t,s,r,m,ms,me,mp,c,x,o,f,w)=>{if(C[id])throw id;C[id]={g,d,v,l,t,s,r,m,ms,me,mp,c,x,o,f,...(w?{w}:{})}};
module.exports={A,C};
