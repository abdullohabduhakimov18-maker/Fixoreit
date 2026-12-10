"""About closing section: dotted globe swaying over Europe / Middle East with glowing arcs from London and Dubai. Seamless 12 s loop."""
import sys, math, subprocess, os
sys_argv=sys.argv[:]; sys.argv=['x','none']
exec(open('gen/landmask.py').read())
sys.argv=sys_argv
import numpy as np, cv2
W,H,FPS,SECS=1600,900,30,12
N=FPS*SECS
R=H*0.62; CX,CY=W*0.5,H*0.78
# land dots on a fibonacci sphere
n=60000; i=np.arange(n)+.5
lat=np.degrees(np.arcsin(1-2*i/n)); lon=(np.degrees(np.pi*(1+5**.5)*i)%360)-180
keep=[]
for la,lo in zip(lat,lon):
    x,y=proj(lo,la); xi,yi=int(x),int(y)
    keep.append(bool(0<=yi<MH and 0<=xi<MW and mask[yi,xi]))
keep=np.array(keep); LAT=np.radians(lat[keep]); LON=np.radians(lon[keep])
print('dots',keep.sum())
cities={'London':(-0.13,51.5),'Dubai':(55.27,25.2),'Manila':(121.0,14.6),'Namangan':(71.67,41.0),'Islamabad':(73.05,33.7),
        'Paris':(2.35,48.86),'Berlin':(13.4,52.52),'Madrid':(-3.7,40.42),'Warsaw':(21.0,52.23),'Milan':(9.19,45.46),'Riyadh':(46.7,24.7),'Cairo':(31.2,30.0),'Mumbai':(72.88,19.08),'Istanbul':(28.98,41.0)}
routes=[('London','Dubai',1),('London','Paris',2),('London','Berlin',1),('London','Madrid',2),('London','Warsaw',1),('London','Milan',2),
        ('Dubai','Riyadh',2),('Dubai','Mumbai',1),('Dubai','Cairo',1),('Dubai','Islamabad',2),('Dubai','Namangan',1),('Dubai','Manila',1),('London','Istanbul',1)]
def xyz(lo,la):
    lo,la=np.radians(lo),np.radians(la); return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
arcs=[]
for a,b,sp in routes:
    p,q=xyz(*cities[a]),xyz(*cities[b]); om=math.acos(np.clip(p@q,-1,1))
    ts=np.linspace(0,1,64); pts=[]
    for t in ts:
        v=(math.sin((1-t)*om)*p+math.sin(t*om)*q)/math.sin(om); v*=1+0.18*om*math.sin(math.pi*t)
        pts.append(v)
    arcs.append((np.array(pts),sp,np.random.default_rng(len(a)+len(b)).uniform()))
def rot(t):
    lon0=math.radians(32+14*math.sin(2*math.pi*t)); lat0=math.radians(30+4*math.sin(2*math.pi*t+1))
    return lon0,lat0
def project(v,lon0,lat0):
    # v: (...,3) cartesian -> screen x,y and depth z
    x,y,z=v[...,0],v[...,1],v[...,2]
    # rotate around z by -lon0
    c,s=math.cos(-lon0),math.sin(-lon0); x,y=x*c-y*s,x*s+y*c
    # rotate around y by lat0 (tilt so lat0 faces viewer)
    c,s=math.cos(lat0),math.sin(lat0); x,z=x*c+z*s,-x*s+z*c
    return CX+y*R, CY-z*R, x
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg=np.zeros((H,W,3),np.float32); bg[:]=(0.085,0.035,0.012)
dd=np.sqrt((xx-CX)**2+(yy-CY)**2)
atmo=np.clip(1-np.abs(dd-R)/(R*0.09),0,1)**2
glow=np.exp(-((dd-R)/(R*0.18))**2)*(dd>R*0.9)
bg+= (atmo*0.55+glow*0.25)[...,None]*np.array([1.0,0.62,0.25])
bg+= (np.exp(-(dd/(R*1.15))**2)*0.10)[...,None]*np.array([1,.55,.2])
P=np.stack([np.cos(LAT)*np.cos(LON),np.cos(LAT)*np.sin(LON),np.sin(LAT)],-1)
def frame(i):
    t=i/N; lon0,lat0=rot(t)
    img=bg.copy()
    sx,sy,sz=project(P,lon0,lat0)
    vis=sz>0
    L=np.zeros((H,W),np.float32)
    xi=sx[vis].astype(int); yi=sy[vis].astype(int); b=(0.25+0.75*sz[vis])
    ok=(xi>=0)&(xi<W-1)&(yi>=0)&(yi<H-1)
    np.add.at(L,(yi[ok],xi[ok]),b[ok])
    L=cv2.dilate(L,np.ones((2,2),np.uint8))
    img+=L[...,None]*np.array([1.0,.72,.42])*0.55
    G=np.zeros((H,W,3),np.float32)
    for pts,sp,off in arcs:
        ax,ay,az=project(pts,lon0,lat0)
        for k in range(len(pts)-1):
            if az[k]>-0.05 and az[k+1]>-0.05:
                cv2.line(G,(int(ax[k]),int(ay[k])),(int(ax[k+1]),int(ay[k+1])),(0.55,0.42,0.25),1,cv2.LINE_AA)
        u=(t*sp+off)%1.0; m=u*(len(pts)-1); k=int(m)
        if az[k]>0:
            for tr in range(8):
                kk=max(0,k-tr)
                f=1-tr/8
                cv2.circle(G,(int(ax[kk]),int(ay[kk])),max(1,int(3*f)),(np.array([1.0,.9,.6])*f*1.4).tolist(),-1,cv2.LINE_AA)
    for name in ('London','Dubai'):
        cx_,cy_,cz_=project(xyz(*cities[name]),lon0,lat0)
        if cz_>0:
            col=np.array([1.0,.75,.45]) if name=='London' else np.array([.45,.8,1.0])
            ph=(t*3)%1
            cv2.circle(G,(int(cx_),int(cy_)),int(6+22*ph),(col*(1-ph)*1.2).tolist(),2,cv2.LINE_AA)
            cv2.circle(G,(int(cx_),int(cy_)),5,(col*1.6).tolist(),-1,cv2.LINE_AA)
    img+=G+cv2.GaussianBlur(G,(0,0),6)*1.8+cv2.GaussianBlur(G,(0,0),20)*0.8
    return np.clip(img*255,0,255).astype(np.uint8)
if sys.argv[1]=='preview':
    cv2.imwrite('gen/globe_0.jpg',frame(0)); cv2.imwrite('gen/globe_90.jpg',frame(90))
else:
    tmp='gen/tmp_globe.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart','-an',tmp],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0
    os.replace(tmp,'site/about-cta.mp4')
    cv2.imwrite('site/assets/about-cta-poster.jpg',frame(0),[cv2.IMWRITE_JPEG_QUALITY,78])
