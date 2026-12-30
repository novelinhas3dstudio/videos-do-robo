// node estudio/render.js PASTA ver 0.5,3,8   |   node estudio/render.js PASTA fr INICIO PASSO
const{chromium}=require('playwright'),fs=require('fs');const R=__dirname,[,,D,m,a,b]=process.argv;
const V=require('path').resolve(D),W=JSON.parse(fs.readFileSync(V+'/palavras.json','utf8'));
(async()=>{const A=fs.readFileSync(V+'/audio.json','utf8');fs.writeFileSync(R+`/p${process.pid}.html`,fs.readFileSync(V+'/cena.html','utf8').replace('WORDS',JSON.stringify(W)).replace('AUDIO',A));
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+R+`/p${process.pid}.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);console.log(await p.title());
if(m=='ver'){for(const t of a.split(',')){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:`${V}/s_${t}.jpg`,type:'jpeg',quality:80})}}
else{fs.mkdirSync(V+'/fr',{recursive:true});const N=Math.round(JSON.parse(A).T*30);for(let i=+a;i<N;i+=+b){await p.evaluate(t=>draw(t),i/30);await p.screenshot({path:`${V}/fr/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}
await br.close();fs.unlinkSync(R+`/p${process.pid}.html`)})()
