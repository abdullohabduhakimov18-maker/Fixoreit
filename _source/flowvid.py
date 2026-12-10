"""Services closing: scattered light particles (the problem) drift in from the left and settle into five calm streams (the right service). Seamless 12 s loop."""
import sys, math, subprocess, os
import numpy as np, cv2
W,H,FPS,SECS=1600,900,30,12
N=FPS*SECS
rng=np.random.default_rng(5)
P=1600
lane=rng.integers(0,5,P)
laneY=H*np.array([.26,.38,.5,.62,.74])
s0=rng.uniform(0,1,P); k=rng.choice([1,1,2],P)
f1=rng.uniform(2,6,P); f2=rng.uniform(5,11,P); ph1=rng.uniform(0,2*np.pi,P); ph2=rng.uniform(0,2*np.pi,P)
amp=rng.uniform(.12,.42,P)*H; y0=rng.uniform(.08,.92,P)*H
jit=rng.normal(0,5,P)
size=rng.uniform(.8,2.2,P)
def pos(s):
    x=-0.08*W+s*1.16*W
    chaos=y0+amp*np.sin(f1*s*2*np.pi+ph1)*0.6+amp*0.4*np.sin(f2*s*2*np.pi+ph2)
    chaos=np.clip(chaos,-50,H+50)
    m=np.clip((s-0.38)/0.3,0,1); m=m*m*(3-2*m)
    y=chaos*(1-m)+(laneY[lane]+jit*(1-m*0.7))*m
    return x,y,m
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.zeros((H,W,3),np.float32); bg[:]=(0.085,0.03,0.012)
bg+=np.exp(-(((xx-W*.72)/(W*.45))**2+((yy-H*.5)/(H*.45))**2))[...,None]*np.array([.22,.1,.03])
def frame(i):
    t=i/N
    s=(s0+t*k)%1.0
    ds=0.012
    x1,y1,m=pos(s); x0,y0_,_=pos(np.maximum(s-ds,0))
    L=np.zeros((H,W,3),np.float32)
    calm=np.array([1.0,.85,.55]); wild=np.array([1.0,.55,.6])
    for j in range(P):
        if s[j]<ds: continue
        c=(wild*(1-m[j])+calm*m[j])*(0.35+0.65*m[j])*(0.6+0.4*size[j]/2.2)
        cv2.line(L,(int(x0[j]),int(y0_[j])),(int(x1[j]),int(y1[j])),c.tolist(),1 if size[j]<1.6 else 2,cv2.LINE_AA)
    # lane guide lines (very faint) on the right
    G=np.zeros_like(L)
    for ly in laneY:
        cv2.line(G,(int(W*.62),int(ly)),(W,int(ly)),(.25,.18,.1),1,cv2.LINE_AA)
    img=bg+G+L*0.9+cv2.GaussianBlur(L,(0,0),4)*1.4+cv2.GaussianBlur(L,(0,0),14)*0.8
    v=np.clip(1-0.5*(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.75))**2),0.3,1)[...,None]
    return np.clip(img*v*255,0,255).astype(np.uint8)
if sys.argv[1]=='preview':
    cv2.imwrite('gen/flow_0.jpg',frame(0))
else:
    tmp='gen/tmp_flow.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','29','-pix_fmt','yuv420p','-movflags','+faststart','-an',tmp],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
    os.replace(tmp,'site/services-cta.mp4')
    cv2.imwrite('site/assets/services-cta-poster.jpg',frame(0),[cv2.IMWRITE_JPEG_QUALITY,78])
