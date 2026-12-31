# python estudio/capi/audio.py PASTA -> som.wav, audio.json. PASTA/som.json: {"fx":[[t,nome,ganho]],"mudo":[[a,b]],"tom":"alegre"}
import os,numpy as np,subprocess as sp,json,sys
from scipy.signal import butter,sosfilt
D=sys.argv[1];SR=48000;c=json.load(open(D+'/som.json'))
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',D+('/voz_p.wav' if os.path.exists(D+'/voz_p.wav') else '/voz.mp3'),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
v=np.concatenate([x,np.zeros(int(.9*SR))]);v=v/np.abs(v).max()*.8;n=len(v);T=n/SR
json.dump({'T':T,'b':json.load(open(D+'/blocos.json')),'env':[round(float(np.sqrt((v[int(i*SR/30):int((i+1)*SR/30)]**2).mean())),4) if int(i*SR/30)<n else 0 for i in range(int(T*30)+1)]},open(D+'/audio.json','w'))
m=np.zeros(n);fx=np.zeros(n);R=np.random.default_rng(3);t_=lambda d:np.arange(int(d*SR))/SR
bp=lambda s,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),s);lp=lambda s,a:sosfilt(butter(2,a,fs=SR,output='sos'),s)
def put(b,s,t,g=1):
    i=int(t*SR);k=min(len(s),n-i)
    if i>=0 and k>0:b[i:i+k]+=s[:k]*g
no=lambda t:R.normal(size=len(t));si=lambda f,t:np.sin(2*np.pi*f*t)
def pizz(f,d=.4):t=t_(d);return (si(f,t)+.5*si(2*f,t)+.2*si(3*f,t))*np.exp(-t*11)
def baixo(f):t=t_(.4);return (si(f,t)+.3*si(2*f,t))*np.exp(-t*7)
def chocalho():t=t_(.05);return bp(no(t),4000,12000)*np.exp(-t*70)
def kick():t=t_(.2);return np.sin(2*np.pi*(50*t+.7*(1-np.exp(-t*30))))*np.exp(-t*18)
hz=lambda b:440*2**((b-69)/12)
bt=60/116;pr=[(48,[60,64,67]),(45,[57,60,64]),(53,[57,60,65]),(55,[59,62,67])];i=0
if c.get('musica')=='bipo':
    bt=60/112;R7=[0,7,12,7,3,7,10,7];lin=lambda q:lp(np.sign(si(q,t_(.25))),1500)*np.exp(-t_(.25)*10)
    while i*bt/2<T-.4:
        t=i*bt/2;k=i%8;b=[45,41,48,43][(i//8)%4]
        if k in(0,3,6):put(m,baixo(hz(b)),t,.6)
        put(m,lin(hz(b+24+R7[k]-(1 if b==45 and k==4 else 0)+(1 if b!=45 and k==4 else 0))),t,.1)
        if k%4==0:put(m,kick(),t,.7)
        if k%4==2:put(m,bp(no(t_(.14)),900,4000)*np.exp(-t_(.14)*32),t,.4)
        put(m,chocalho(),t,.12);i+=1
while i*bt/2<T-.4:
    t=i*bt/2;r,a=pr[(i//8)%4];k=i%8
    if k in(0,3,4,6):put(m,baixo(hz(r-12+(7 if k==6 else 0))),t,.5)
    if k in(1,2,5,7):put(m,pizz(hz(a[[0,1,2,1][[1,2,5,7].index(k)]]+12)),t,.2)
    if k%4==0:put(m,kick(),t,.5)
    put(m,chocalho(),t,.12 if k%2 else .06);i+=1
for a,b in c.get('mudo',[]):
    e=np.ones(n);p,q=int(a*SR),min(n,int(b*SR));f=2400;e[p:q]=0;e[max(0,p-f):p]=np.linspace(1,0,p-max(0,p-f));z=min(f,n-q);e[q:q+z]=np.linspace(0,1,z);m*=e
def chuva(d):t=t_(d);return bp(no(t),900,9000)*np.minimum(1,np.minimum(t*4,(d-t)*3))*.35
F={'pop':lambda:si(520,t_(.12))*np.exp(-t_(.12)*30),'plim':lambda:(si(1320,t_(.6))+.6*si(1980,t_(.6)))*np.exp(-t_(.6)*7),
'erro':lambda:lp(np.sign(si(140,t_(.28))),1800)*np.minimum(1,(.28-t_(.28))*20),'vento':lambda:bp(no(t_(.35)),500,3500)*np.sin(np.pi*t_(.35)/.35)**2,
'carimbo':lambda:(si(70,t_(.3))+.4*lp(no(t_(.3)),900))*np.exp(-t_(.3)*14),
'trovao':lambda:lp(no(t_(2.2)),260)*6*np.exp(-t_(2.2)*1.9)+np.pad(bp(no(t_(.12)),800,8000)*np.exp(-t_(.12)*30)*.9,(0,len(t_(2.2))-len(t_(.12)))),
'granizo':lambda:sum(np.pad(bp(no(t_(.03)),1500,6000)*np.exp(-t_(.03)*120),(int(a*SR),int(1.3*SR)-int(a*SR)-len(t_(.03)))) for a in R.uniform(0,1.2,26)),
'buzina':lambda:(np.sign(si(392,t_(.32)))+np.sign(si(494,t_(.32))))*.4*np.minimum(1,(.32-t_(.32))*30),
'bateria':lambda:sum(np.pad((kick() if j%2==0 else bp(no(t_(.2)),900,6000)*np.exp(-t_(.2)*25)),(int(j*.17*SR),int(1.9*SR)-int(j*.17*SR)-len(t_(.2)))) for j in range(9)),
'galo':lambda:np.concatenate([lp(np.sign(np.sin(2*np.pi*np.cumsum(np.full(int(d*SR),1.)*f*(1+.03*si(28,t_(d))))/SR)),2600)*np.sin(np.pi*t_(d)/d)**.5 for f,d in[(620,.14),(780,.14),(930,.4),(700,.25)]])*.6,
'trava':lambda:np.concatenate([bp(no(t_(.05)),1200,5000)*np.exp(-t_(.05)*60),np.zeros(int(.07*SR)),(si(210,t_(.15))+bp(no(t_(.15)),900,4000)*.5)*np.exp(-t_(.15)*30)]),
'qua':lambda:(lambda t:bp(np.sign(np.sin(2*np.pi*np.cumsum(330-420*t)/SR))*np.minimum(1,t*60)*np.exp(-t*9),700,2600)*1.6)(t_(.26)),
'toc':lambda:np.concatenate([lp(no(t_(.09)),700)*np.exp(-t_(.09)*45)*2.2,np.zeros(int(.1*SR))]*3),
'vibra':lambda:lp(np.sign(si(150,t_(.5))),900)*(si(12,t_(.5))>0)*.5,
'rugido':lambda:(lambda t:lp(np.sign(np.sin(2*np.pi*np.cumsum(95+30*np.sin(np.pi*t/1.1)+14*si(23,t))/SR))+no(t)*.8,900)*np.sin(np.pi*t/1.1)**.7*1.5)(t_(1.1)),
'cresce':lambda:(lambda t:lp(np.sin(2*np.pi*np.cumsum(160+900*t**2)/SR)*np.minimum(1,(.6-t)*12)*np.minimum(1,t*20),3000)*.7)(t_(.6)),
'encolhe':lambda:(lambda t:np.sin(2*np.pi*np.cumsum(900*np.exp(-t*3.5)+120)/SR)*np.minimum(1,(.5-t)*12)*.7)(t_(.5)),
'passo':lambda:(si(48,t_(.35))*1.6+.6*lp(no(t_(.35)),300))*np.exp(-t_(.35)*12),
'chuva1':lambda:chuva(1.2),'chuva3':lambda:chuva(3),'chuva7':lambda:chuva(7.3)}
for t,s,k in c['fx']:put(fx,F[s](),t,k)
e=sosfilt(butter(1,6,fs=SR,output='sos'),np.abs(v));mix=np.tanh((v+m*.26*(1-.5*np.clip(e/.08,0,1))+fx*.55)*1.05)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ac','2','-ar','48000',D+'/som.wav'],input=mix.astype(np.float32).tobytes());print('T',T)
