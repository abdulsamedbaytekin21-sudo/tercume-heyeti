"""Eğik yazılmış satır resmini yatay hâle getirir (mürekkebin eğimine göre döndürür) ve boş kenarları kırpar."""
import math
import numpy as np
from PIL import Image
def _egim(g):
    es=min(g.mean()-0.6*g.std(),(g.min()+g.mean())/2+10); ys,xs=np.nonzero(g<es)
    if len(xs)<200 or xs.max()-xs.min()<50: return None,None
    a,b=np.polyfit(xs,ys,1); return a,(xs,ys)
def duzelt(im,enaz=1.0):
    im=im.convert('RGB'); g=np.asarray(im.convert('L'),dtype=np.float32); a,_=_egim(g)
    if a is None: return im,0.0
    aci=math.degrees(math.atan(a))
    if abs(aci)<enaz or abs(aci)>25: return im,0.0
    px=im.resize((16,16)).getdata() if False else list(im.resize((16,16)).getdata()); px.sort(key=sum); zemin=px[int(len(px)*0.8)]
    en_iyi=None
    for isaret in (1,-1):
        r=im.rotate(isaret*aci,resample=Image.BICUBIC,expand=True,fillcolor=zemin); a2,_=_egim(np.asarray(r.convert('L'),dtype=np.float32))
        if a2 is not None and (en_iyi is None or abs(a2)<en_iyi[0]): en_iyi=(abs(a2),r)
    if en_iyi is None or en_iyi[0]>=abs(a): return im,0.0
    r=en_iyi[1]; g=np.asarray(r.convert('L'),dtype=np.float32); es=min(g.mean()-0.6*g.std(),(g.min()+g.mean())/2+10)
    sat=np.nonzero((g<es).sum(axis=1)>=2)[0]; sut=np.nonzero((g<es).sum(axis=0)>=1)[0]
    if len(sat)>5 and len(sut)>20:
        r=r.crop((max(int(sut[0])-8,0),max(int(sat[0])-6,0),min(int(sut[-1])+9,r.size[0]),min(int(sat[-1])+7,r.size[1])))
    return r,aci
if __name__=='__main__':
    import sys
    for f in sys.argv[2:]:
        r,a=duzelt(Image.open(f)); r.save(sys.argv[1]+'/'+f.split('/')[-1]); print(f.split('/')[-1],round(a,1),r.size)
