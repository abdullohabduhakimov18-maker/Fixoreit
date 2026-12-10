import cv2, numpy as np, subprocess, os, math
W,H,FPS=1280,720,30
imgs=[cv2.imread(f'gen/onsite/{n}.jpg') for n in 'bca']
imgs=[cv2.resize(im,(int(im.shape[1]*1.45),int(im.shape[0]*1.45)),interpolation=cv2.INTER_LANCZOS4).astype(np.float32) for im in imgs]
SEG=6.0; XF=1.2; N=int(SEG*len(imgs)*FPS)
moves=[((0.0,0.5),(1.0,0.5),1.04,1.12),((1.0,0.4),(0.2,0.6),1.10,1.03),((0.3,0.3),(0.7,0.7),1.03,1.11)]
def shot(k,u):
    im=imgs[k]; (ax,ay),(bx,by),s0,s1=moves[k]
    s=s0+(s1-s0)*u; fx=ax+(bx-ax)*u; fy=ay+(by-ay)*u
    ih,iw=im.shape[:2]; cw,ch=W*1.0/s* (iw/ (W*1.0)) * (W/iw)*s/s, 0
    # crop window in image px that maps to output at scale s relative to "cover"
    cover=max(W/iw,H/ih)*s
    cw,ch=W/cover,H/cover
    x0=(iw-cw)*fx; y0=(ih-ch)*fy
    M=np.float32([[cover,0,-x0*cover],[0,cover,-y0*cover]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def frame(i):
    t=i/FPS; T=SEG*len(imgs); t%=T
    k=int(t//SEG); lt=t-k*SEG
    # each shot runs SEG+XF so it overlaps the next
    u=(lt+XF)/(SEG+XF)
    f=shot(k,u)
    if lt>SEG-XF:
        a=(lt-(SEG-XF))/XF; a=a*a*(3-2*a)
        nk=(k+1)%len(imgs); g=shot(nk,(lt-(SEG-XF))/(SEG+XF))
        f=f*(1-a)+g*a
    if lt<0: pass
    return np.clip(f,0,255).astype(np.uint8)
# make shot k's start (u at lt=0) equal what crossfade used: crossfade of next uses u=(lt-(SEG-XF))/(SEG+XF) in [0, XF/(SEG+XF)], then shot starts at u=XF/(SEG+XF) -> continuous
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart','-an','gen/tmp_on.mp4'],stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(frame(i).tobytes())
p.stdin.close(); assert p.wait()==0
os.replace('gen/tmp_on.mp4','site/levels-bg.mp4')
cv2.imwrite('site/assets/levels-poster.jpg',frame(30),[cv2.IMWRITE_JPEG_QUALITY,78])
cv2.imwrite('gen/on_mid.jpg',frame(int(5.6*FPS)))
