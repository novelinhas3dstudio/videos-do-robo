import numpy as np,subprocess as sp,json,sys
from scipy.signal import butter,sosfilt
SR=48000;D=sys.argv[1];R=sys.argv[2]
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',D+'/voz.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
# pausas de comedia: antes e depois da frase final
def q(a,b):
    i=np.arange(int(a*SR),int(b*SR),240);e=[np.abs(x[j-240:j+240]).mean() for j in i];j=int(i[int(np.argmin(e))]);print('corte',j/SR,min(e));return j
c1=q(17.9,18.12);c2=q(19.25,19.5)
f=240
def ed(s,i=1,o=1):
    s=s.copy()
    if i:s[:f]*=np.linspace(0,1,f)
    if o:s[-f:]*=np.linspace(1,0,f)
    return s
P1,P2=.55,.75
v=np.concatenate([ed(x[:c1],0),np.zeros(int(P1*SR)),ed(x[c1:c2]),np.zeros(int(P2*SR)),ed(x[c2:],1,0),np.zeros(int(.9*SR))])
v=v/np.abs(v).max()*.8
n=len(v);T=n/SR
json.dump({'T':T,'c1':c1/SR,'c2':c2/SR,'p1':P1,'p2':P2,'env':[float(np.sqrt((v[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) if i*SR/30<n else 0 for i in range(int(T*30)+1)]},open(R+'/audio.json','w'))
m=np.zeros(n);fx=np.zeros(n);rng=np.random.default_rng(3)
def put(b,s,t,g=1):
    i=int(t*SR);k=min(len(s),n-i)
    if i>=0 and k>0:b[i:i+k]+=s[:k]*g
t_=lambda d:np.arange(int(d*SR))/SR
def pluck(fr,d=.35):
    t=t_(d);return (np.sin(2*np.pi*fr*t)+.35*np.sign(np.sin(2*np.pi*fr*t))*np.exp(-t*30))*np.exp(-t*9)
def kick():t=t_(.22);return np.sin(2*np.pi*(48*t+18*(1-np.exp(-t*30))/3))*np.exp(-t*16)
def hat():t=t_(.05);return rng.normal(size=len(t))*np.exp(-t*90)
def clap():
    t=t_(.14);z=rng.normal(size=len(t))*np.exp(-t*32);return sosfilt(butter(2,[900,4000],'band',fs=SR,output='sos'),z)
K=c1/SR # musica para no susto
volta=c2/SR+P1+P2
bt=60/112;riff=[0,7,12,7,3,7,10,7];ch=[45,41,48,43]
def beat(t0,t1):
    i=0
    while t0+i*bt/2<t1:
        t=t0+i*bt/2;b=ch[(i//8)%4]
        hz=440*2**((b-69)/12)
        if i%8 in(0,3,6):put(m,pluck(hz,.3),t,.5)
        put(m,pluck(hz*4*2**([0,7,12,7,4 if b in(41,48,43) else 3,7,12,7][i%8]/12),.25),t,.13)
        if i%4==0:put(m,kick(),t,.7)
        if i%4==2:put(m,clap(),t,.5)
        put(m,hat(),t,.06);i+=1
beat(0,K);beat(volta,T-.3)
fa=np.ones(n);a=int(K*SR);fa[a-1200:a]=np.linspace(1,0,1200);fa[a:int(volta*SR)]=0
m*=fa
def pop(fr=520):t=t_(.12);return np.sin(2*np.pi*(fr*t+fr*3*t*t))*np.exp(-t*30)
def ding():t=t_(.6);return (np.sin(2*np.pi*1320*t)+.6*np.sin(2*np.pi*1980*t))*np.exp(-t*7)
def buzz():t=t_(.28);return sosfilt(butter(2,1800,fs=SR,output='sos'),np.sign(np.sin(2*np.pi*140*t)))*np.minimum(1,(.28-t)*20)
def whoosh():t=t_(.35);return sosfilt(butter(2,[500,3500],'band',fs=SR,output='sos'),rng.normal(size=len(t)))*np.sin(np.pi*t/.35)**2
def boom():t=t_(1.1);return np.sin(2*np.pi*(55*t+6*(1-np.exp(-t*12))))*np.exp(-t*3.5)
for t,s,g in[(0.02,pop(),.4),(1.86,pop(),.45),(4.4,pop(700),.45),(5.36,pop(),.45),(6.9,whoosh(),.4),(8.0,ding(),.22),(8.64,pop(),.45),(9.45,buzz(),.18),(10.5,whoosh(),.4),(11.6,ding(),.22),(12.44,pop(),.45),(14.9,whoosh(),.4),(16.2,pop(),.45),(K+.02,whoosh(),.3),(c1/SR+P1+.68,boom(),.9),(volta+.03,pop(),.45),(volta+.9,ding(),.2)]:put(fx,s,t,g)
e=np.abs(v);e=sosfilt(butter(1,6,fs=SR,output='sos'),e);duck=1-.55*np.clip(e/.08,0,1)
mix=v+m*.30*duck+fx*.6
mix=np.tanh(mix*1.05)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ac','2','-ar','48000',D+'/som.wav'],input=mix.astype(np.float32).tobytes())
print('T',T,'K',K,'volta',volta)
