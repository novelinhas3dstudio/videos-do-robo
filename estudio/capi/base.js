// Legendas e desenho. A cena define: cena(t) -> SVG. ST = inicio de cada frase (blocos.json vai junto do audio.json)
const W=PAL_,A=SOM_,ST=A.b.map(q=>q[0]),EN=A.b.map(q=>q[1]),w=W.map(x=>({t:x[0],s:x[1],e:x[2]})),ch=[];
{let c=[];w.forEach((q,i)=>{c.push(q);const n=w[i+1],len=c.map(z=>z.t).join(' ').length;if(!n||/[.!?:,]$/.test(q.t)||n.s-q.e>.15||c.length>=3||len+n.t.length>17){ch.push(c);c=[]}})}
const fala=t=>{const i=t*30|0;return C((A.env[i]||0)/.16)},dito=(i,k=0)=>{const s=ST[i];const l=w.filter(q=>q.s>=s-.01&&q.e<=EN[i]+.02);return (l[k]||l[0]).s};
function leg(t){let i=ch.findIndex((c,k)=>t>=c[0].s-.05&&t<Math.min(c.at(-1).e+.35,ch[k+1]?ch[k+1][0].s-.05:1e9));if(i<0)return'';const c=ch[i],p=B((t-c[0].s+.05)/.16);return`<div class=leg style="transform:scale(${.8+.2*p})">${c.map((q,k)=>`<span class="${t>=q.s-.04&&t<(c[k+1]?c[k+1].s-.04:1e9)?'on':''}">${q.t}</span>`).join(' ')}</div>`}
function draw(t){document.getElementById('sv').innerHTML=cena(t);document.getElementById('lg').innerHTML=leg(t)}
