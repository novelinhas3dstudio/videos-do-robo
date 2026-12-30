# python estudio/capi/tempos.py PASTA  (usa PASTA/frases.txt, uma frase por pausa; "-" = juntar) -> palavras.json, blocos.json
import subprocess as s,re,json,sys
D=sys.argv[1];th=sys.argv[2] if len(sys.argv)>2 else '-35dB:d=0.18'
o=s.run(['ffmpeg','-hide_banner','-i',D+'/voz.mp3','-af','silencedetect=noise='+th,'-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
if st[0]<.1:a=en;b=st[1:]
else:a=[0]+en;b=st
if len(a)>len(b):b=b+[float(s.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',D+'/voz.mp3'],capture_output=True,text=True).stdout)]
seg=[(x,y) for x,y in zip(a,b) if y-x>.1]
F=[l.strip() for l in open(D+'/frases.txt') if l.strip()]
print(len(seg),len(F))
for i in range(max(len(seg),len(F))):
    q=seg[i] if i<len(seg) else None;f=F[i] if i<len(F) else '';print(i,q and (round(q[0],2),round(q[1],2),round(q[1]-q[0],2)),f,q and f and round(len(f)/(q[1]-q[0]),1))
if len(seg)==len(F):
    # pausas.json opcional: {"3":0.3} = 0,3 s a mais antes da frase 3 -> voz_p.wav
    import os
    if os.path.exists(D+'/pausas.json'):
        P=json.load(open(D+'/pausas.json'));f=[];n=[];o=0;u=0
        for i,(x,y) in enumerate(seg):
            e=P.get(str(i),0)
            if e:c=(seg[i-1][1]+x)/2;f.append(f'[0]atrim={u}:{c},asetpts=N/SR/TB,apad=pad_dur={e}[a{len(f)}]');u=c;o+=e
            n.append((x+o,y+o))
        f.append(f'[0]atrim={u},asetpts=N/SR/TB[a{len(f)}]');s.run(['ffmpeg','-v','error','-y','-i',D+'/voz.mp3','-filter_complex',';'.join(f)+';'+''.join(f'[a{i}]' for i in range(len(f)))+f'concat=n={len(f)}:v=0:a=1','-ar','48000','-ac','1',D+'/voz_p.wav'],check=True);seg=n;print('fim',n[-1])
    W=[]
    for (x,y),f in zip(seg,F):
        ws=f.split();L=[len(w.strip('.,!?:'))+1.6+(1.8 if w[-1] in ',:' else 0) for w in ws];T=sum(L);p=x
        for w,l in zip(ws,L):d=(y-x)*l/T;W.append([w,round(p,3),round(p+d,3)]);p+=d
    json.dump(W,open(D+'/palavras.json','w'),ensure_ascii=False);json.dump([list(q) for q in seg],open(D+'/blocos.json','w'))
