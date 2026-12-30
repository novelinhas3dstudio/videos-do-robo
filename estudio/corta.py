import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);O=sys.argv[2]
im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
Y0=960
c=im[Y0:].copy();h,w=c.shape[:2]
# escala: crop mostrado (1440x1280) * .75 = aqui
k=.75
m=np.full((h,w),cv2.GC_PR_BGD,np.uint8)
R=c[:,:,2].astype(int);B=c[:,:,0].astype(int);G=c[:,:,1].astype(int)
m[(R<75)]=cv2.GC_BGD
m[((R>185)&(B>110))|((R>215)&(G>90))]=cv2.GC_FGD
cv2.rectangle(m,(int(420*k),int(360*k)),(int(1000*k),int(770*k)),1,-1)
bg=np.zeros((1,65));fg=np.zeros((1,65))
cv2.grabCut(c,m,None,bg,fg,4,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
cv2.rectangle(a,(int(400*k),int(340*k)),(int(1020*k),int(790*k)),1,-1)
cv2.fillPoly(a,[np.array([[int(x*k),int(y*k)] for x,y in [(592,850),(820,850),(826,900),(870,900),(870,960),(550,960),(550,900),(588,900)]])],1)
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
al=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8))*255,(0,0),1.2)
# apaga rosto
f=np.zeros((h,w),np.uint8)
for cx in(566,866): cv2.ellipse(f,(int(cx*k),int(564*k)),(int(92*k),int(96*k)),0,0,360,255,-1)
cv2.rectangle(f,(int(620*k),int(625*k)),(int(810*k),int(720*k)),255,-1)
c2=cv2.inpaint(c,f,5,cv2.INPAINT_TELEA)
bl=cv2.GaussianBlur(c2,(0,0),12);ff=cv2.GaussianBlur(f,(0,0),5)[...,None]/255.
c2=(c2*(1-ff)+bl*ff).astype(np.uint8)
def save(n,mask):
    cv2.imwrite(f'{O}/{n}.png',np.dstack([c2,(al*mask).astype(np.uint8)]))
yy,xx=np.mgrid[0:h,0:w]/k
def poly(p):
    z=np.zeros((h,w),np.uint8);cv2.fillPoly(z,[np.array([[int(x*k),int(y*k)] for x,y in p])],1);return z
head=(yy<856).astype(np.uint8)*(1-poly([(0,800),(330,800),(330,1000),(0,1000)]))*(1-poly([(1110,800),(1440,800),(1440,1000),(1110,1000)]))
Lb=poly([(0,780),(340,800),(440,930),(467,944),(498,940),(511,962),(514,1000),(503,1032),(470,1110),(0,1110)])
Rb=poly([(1440,780),(1090,800),(975,930),(948,944),(917,940),(904,962),(901,1000),(912,1032),(945,1110),(1440,1110)])
L=poly([(0,780),(340,800),(470,900),(545,900),(530,950),(512,1012),(490,1026),(440,1110),(0,1110)])
Rr=poly([(1440,780),(1090,800),(945,900),(870,900),(886,950),(904,1012),(926,1026),(975,1110),(1440,1110)])
Lb,Rb,L,Rr=[z*(1-head) for z in(Lb,Rb,L,Rr)]
save('head',head);save('armL',L);save('armR',Rr)
save('body',((yy>=868)|((yy>=835)&(xx>584)&(xx<830)))*(1-Lb)*(1-Rb)*(xx>440)*(xx<980))
save('tudo',np.ones((h,w)))
t=np.full((h,w,3),(200,60,200),np.uint8)
o=[t]
for n in('tudo','head','body','armL','armR'):
    i=cv2.imread(f'{O}/{n}.png',-1);A=i[...,3:]/255.;o.append((t*(1-A)+i[...,:3]*A).astype(np.uint8))
cv2.imwrite(f'{O}/ver.jpg',cv2.resize(np.hstack(o[1:]),None,fx=.38,fy=.38))
