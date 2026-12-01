import cv2, numpy as np, os
R='/tmp/claude-0/-home-user-miranna-viral-research/4f0700b4-a5e3-51bd-b64b-df324f6ea55f/scratchpad/ref/fr/'
os.makedirs('clean',exist_ok=True)
cuts=[0,93,182,318,415,513,602,696,782,791]
bands=[(330,455),(570,705),(720,830),(345,465),(680,865),(715,855),(785,900),(780,860),None]
EDGE=12  # старая подпись задерживается на кадры после склейки — у краёв сцены чистим и полосы соседних сцен
k=np.ones((3,3),np.uint8)
for i in range(len(cuts)-1):
    for f in range(cuts[i],cuts[i+1]):
        im=cv2.imread(R+'%04d.png'%(f+1))
        bl=[bands[i]]
        if f-cuts[i]<EDGE and i>0: bl.append(bands[i-1])
        if cuts[i+1]-f<=EDGE and i+1<len(bands): bl.append(bands[i+1])
        for b in bl:
          if not b: continue
          if True:
            y0,y1=b; reg=im[y0:y1]
            g=cv2.cvtColor(reg,cv2.COLOR_BGR2GRAY); s=cv2.cvtColor(reg,cv2.COLOR_BGR2HSV)[...,1]
            m=((g>175)&(s<60)).astype(np.uint8)*255
            m[:, :30]=0; m[:, 690:]=0
            m=cv2.dilate(m,k,iterations=4)
            full=np.zeros(im.shape[:2],np.uint8); full[y0:y1]=m
            im=cv2.inpaint(im,full,6,cv2.INPAINT_TELEA)
        cv2.imwrite('clean/%04d.png'%(f+1),im)
