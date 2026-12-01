# Убирает старые подписи: в своей сцене — белый текст в полосе подписи; в первых кадрах после склейки —
# ещё и «задержавшуюся» подпись прошлой сцены, но только там, где пиксель был белым и в конце прошлой сцены.
import cv2, numpy as np, os
R='/tmp/claude-0/-home-user-miranna-viral-research/4f0700b4-a5e3-51bd-b64b-df324f6ea55f/scratchpad/ref/fr/'
os.makedirs('clean',exist_ok=True)
cuts=[0,93,182,318,415,513,602,696,782,791]
bands=[(330,455),(570,705),(720,830),(345,465),(680,865),(715,855),(785,900),(780,860),None]
EDGE=12
k=np.ones((3,3),np.uint8)
rd=lambda f: cv2.imread(R+'%04d.png'%(f+1))
def white(im): 
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); s=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)[...,1]
    return (g>175)&(s<60)
prev_text={}
for i in range(1,len(cuts)-1):
    st=np.stack([rd(f) for f in range(cuts[i]-12,cuts[i]-2)]).min(0)
    m=white(st); b=bands[i-1]; band=np.zeros_like(m); band[b[0]:b[1],30:690]=True
    prev_text[i]=cv2.dilate((m&band).astype(np.uint8)*255,k,iterations=2)>0
for i in range(len(cuts)-1):
    for f in range(cuts[i],cuts[i+1]):
        im=rd(f); full=np.zeros(im.shape[:2],np.uint8)
        if bands[i]:
            y0,y1=bands[i]; m=white(im)[y0:y1].astype(np.uint8)*255; m[:,:30]=0; m[:,690:]=0
            full[y0:y1]=m
        if i in prev_text and f-cuts[i]<EDGE:
            full[(white(im)|(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)<60)) & prev_text[i]]=255
        if full.any():
            full=cv2.dilate(full,k,iterations=4)
            im=cv2.inpaint(im,full,6,cv2.INPAINT_TELEA)
        cv2.imwrite('clean/%04d.png'%(f+1),im)

# Второй проход: в первых кадрах после склейки место задержавшейся подписи берём из кадра той же сцены,
# где её уже нет (сцены почти статичные) — так не остаётся мутного пятна от inpaint.
for i, m in prev_text.items():
    if cuts[i + 1] - cuts[i] < 30: continue  # хвост из чёрных кадров
    ref = cv2.imread('clean/%04d.png' % (cuts[i] + EDGE + 4 + 1)).astype(np.float32)
    a = cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8) * 255, k, iterations=10).astype(np.float32) / 255, (0, 0), 5)[..., None]
    for f in range(cuts[i], cuts[i] + EDGE + 4):
        p = 'clean/%04d.png' % (f + 1); im = cv2.imread(p).astype(np.float32)
        cv2.imwrite(p, (im * (1 - a) + ref * a).astype(np.uint8))
