"""'How it works' background: isometric data centre — server racks with blinking status LEDs,
overhead cable trays carrying data packets between racks. Seamless 12 s loop."""
import sys, math, subprocess, os
import numpy as np, cv2
W,H,FPS,SECS=1440,1560,30,12
N=FPS*SECS
rng=np.random.default_rng(11)
S=58.0
C30,S30=math.cos(math.radians(30)),math.sin(math.radians(30))
def iso(x,y,z,ox,oy):
    return (ox+(x-y)*C30*S, oy+(x+y)*S30*S-z*S)
RW,RD,RH=1.0,1.5,3.4          # rack width (x), depth (y), height (z)
ROWS=[-14,-9.5,-5,-0.5,4,8.5,13]  # y of each row's front
XS=list(range(-12,14))       # rack x positions
racks=[]
for ry in ROWS:
    gap=rng.integers(-12,12)
    for x in XS:
        if x in (gap,gap+1): continue           # aisle cut-through
        units=[]
        for u in range(14):
            kind=rng.random()
            leds=[]
            for l in range(rng.integers(0,3)):
                col=[(120,255,140),(255,190,90),(90,200,255),(255,170,70)][rng.choice(4,p=[.5,.25,.15,.1])]  # BGR: green, blue, cyan-ish, amber? (BGR)
                leds.append((0.08+0.09*l, col, int(rng.integers(1,7)), rng.uniform(0,1), rng.uniform(.2,.8)))
            units.append((kind,leds))
        racks.append((x,ry,units))
racks.sort(key=lambda r:(r[0]+r[1]))
# cable trays: along x above each row, plus a few cross links along y
paths=[]
for ry in ROWS:
    z=RH+0.55
    paths.append([(XS[0],ry+RD*0.5,z),(XS[-1]+1,ry+RD*0.5,z)])
for k in range(7):
    x=float(rng.integers(-10,12))+0.5
    a,b=sorted(rng.choice(len(ROWS),2,replace=False))
    paths.append([(x,ROWS[a]+RD*0.5,RH+0.55),(x,ROWS[b]+RD*0.5,RH+0.55)])
packets=[]
for pi,p in enumerate(paths):
    for _ in range(rng.integers(2,5)):
        packets.append((pi,rng.uniform(0,1),int(rng.choice([1,1,2])),rng.choice([1,-1]),[(255,220,140),(255,200,90),(200,255,255)][rng.integers(0,3)]))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.zeros((H,W,3),np.float32)
bg[:]=(0.10,0.045,0.02)
bg+=np.exp(-(((xx-W*.55)/(W*.6))**2+((yy-H*.45)/(H*.45))**2))[...,None]*np.array([0.20,0.10,0.03])
vign=np.clip(1-0.6*(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.75))**2),0.2,1)[...,None]
def P(pts,ox,oy): return np.array([iso(*q,ox,oy) for q in pts],np.float32)
def frame(i):
    t=i/N
    ox=W*0.5+26*math.sin(2*math.pi*t); oy=H*0.42+14*math.sin(2*math.pi*t+1.2)
    sc=np.zeros((H,W,3),np.float32); gl=np.zeros((H,W,3),np.float32)
    # floor grid
    for g in range(-30,31,2):
        a=iso(g,-30,0,ox,oy); b=iso(g,30,0,ox,oy)
        cv2.line(sc,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(0.32,0.16,0.06),1,cv2.LINE_AA)
        a=iso(-30,g,0,ox,oy); b=iso(30,g,0,ox,oy)
        cv2.line(sc,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(0.32,0.16,0.06),1,cv2.LINE_AA)
    # cable trays (drawn first, racks occlude lower parts; trays sit above racks)
    trays=[]
    for p in paths:
        a=iso(*p[0],ox,oy); b=iso(*p[1],ox,oy); trays.append((a,b))
    for (x,ry,units) in racks:
        x0,x1,y0,y1=x,x+RW,ry,ry+RD
        top=P([(x0,y0,RH),(x1,y0,RH),(x1,y1,RH),(x0,y1,RH)],ox,oy)
        front=P([(x0,y1,0),(x1,y1,0),(x1,y1,RH),(x0,y1,RH)],ox,oy)
        side=P([(x1,y0,0),(x1,y1,0),(x1,y1,RH),(x1,y0,RH)],ox,oy)
        if front[:,1].min()>H+40 or top[:,1].max()<-40 or front[:,0].max()<-40 or side[:,0].min()>W+40: continue
        cv2.fillPoly(sc,[side.astype(np.int32)],(0.15,0.08,0.045),cv2.LINE_AA)
        cv2.fillPoly(sc,[top.astype(np.int32)],(0.24,0.13,0.07),cv2.LINE_AA)
        cv2.fillPoly(sc,[front.astype(np.int32)],(0.09,0.05,0.028),cv2.LINE_AA)
        for poly in (top,front,side):
            cv2.polylines(sc,[poly.astype(np.int32)],True,(0.6,0.36,0.16),1,cv2.LINE_AA)
        # rack units on the front face
        for u,(kind,leds) in enumerate(units):
            z0=0.25+u*0.215; z1=z0+0.18
            q=P([(x0+0.08,y1,z0),(x1-0.08,y1,z0),(x1-0.08,y1,z1),(x0+0.08,y1,z1)],ox,oy)
            cv2.polylines(sc,[q.astype(np.int32)],True,(0.36,0.2,0.09),1,cv2.LINE_AA)
            if kind<0.35:   # vent stripes
                for v in range(4):
                    a=iso(x0+0.45+v*0.1,y1,z0+0.05,ox,oy); b=iso(x0+0.45+v*0.1,y1,z1-0.05,ox,oy)
                    cv2.line(sc,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(0.3,0.17,0.08),1,cv2.LINE_AA)
            for (lx,col,freq,ph,duty) in leds:
                on=((t*freq+ph)%1.0)<duty
                c=np.array(col)/255.0
                p=iso(x0+lx+0.06,y1,(z0+z1)/2,ox,oy)
                if on:
                    cv2.circle(sc,(int(p[0]),int(p[1])),2,(c*1.1).tolist(),-1,cv2.LINE_AA)
                    cv2.circle(gl,(int(p[0]),int(p[1])),3,(c*0.9).tolist(),-1,cv2.LINE_AA)
                else:
                    cv2.circle(sc,(int(p[0]),int(p[1])),2,(c*0.18).tolist(),-1,cv2.LINE_AA)
    # trays + packets on top
    for (a,b) in trays:
        cv2.line(sc,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(0.55,0.32,0.14),2,cv2.LINE_AA)
    for (pi,off,laps,dirn,col) in packets:
        (a,b)=trays[pi]
        u=(off+dirn*t*laps)%1.0
        c=np.array(col)/255.0
        for k in range(10):   # trail
            uu=u-dirn*k*0.006
            if not 0<=uu<=1: break
            px=a[0]+(b[0]-a[0])*uu; py=a[1]+(b[1]-a[1])*uu
            f=(1-k/10)
            cv2.circle(gl,(int(px),int(py)),max(1,int(3*f)),(c*f).tolist(),-1,cv2.LINE_AA)
        px=a[0]+(b[0]-a[0])*u; py=a[1]+(b[1]-a[1])*u
        cv2.circle(sc,(int(px),int(py)),3,(c*1.4).tolist(),-1,cv2.LINE_AA)
    img=bg+sc+gl+cv2.GaussianBlur(gl,(0,0),7)*1.8+cv2.GaussianBlur(gl,(0,0),22)*1.1
    img*=vign
    return np.clip(img*255,0,255).astype(np.uint8)
if sys.argv[1]=='preview':
    for i in (0,120): cv2.imwrite(f'gen/dc_{i}.jpg',frame(i))
else:
    tmp='gen/tmp_dc.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart','-an',tmp],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
    os.replace(tmp,'site/process-bg.mp4')
    cv2.imwrite('site/assets/process-poster.jpg',frame(0),[cv2.IMWRITE_JPEG_QUALITY,80])
