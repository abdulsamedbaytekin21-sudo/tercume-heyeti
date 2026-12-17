"""Tez PDF'inden tıpkıbasım resimlerini çıkarır, çift sayfa ise ikiye böler.
Kullanım: python sayfa_cikar.py TEZNO BAS BIT [--tek]   (PDF sayfa aralığı, 1 tabanlı)
Çıktı: /home/user/veri/tezveri/TEZNO/sayfa/s{pdfsayfa:04d}{r|l|t}.png  (r=sağ, l=sol, t=tek)"""
import sys,subprocess,os,glob,numpy as np
from PIL import Image
def bol(im):
    """Çift sayfayı orta bölgedeki en az mürekkepli sütundan böl."""
    g=np.asarray(im.convert('L')).astype(float); h,w=g.shape
    # yerel kontrast: her sütunda koyu piksel oranı (sayfa ortancasına göre)
    esik=np.median(g)*0.6
    koyu=(g<esik)[int(h*0.15):int(h*0.85)].mean(0)
    a,b=int(w*0.40),int(w*0.60)
    pen=25; y=np.convolve(koyu,np.ones(pen)/pen,'same')
    x=a+int(np.argmin(y[a:b]))
    return x
def main():
    tez=sys.argv[1]; bas=int(sys.argv[2]); bit=int(sys.argv[3]); tek='--tek' in sys.argv
    don=int(sys.argv[sys.argv.index('--don')+1]) if '--don' in sys.argv else 0     # 90/270: yan yatmış taramayı çevir
    hedef=sys.argv[sys.argv.index('--hedef')+1] if '--hedef' in sys.argv else 'sayfa'
    kok=f'/home/user/veri/tezveri/{tez}'; os.makedirs(f'{kok}/{hedef}',exist_ok=True); os.makedirs(f'{kok}/ham',exist_ok=True)
    pdf=f'/home/user/veri/tezler/{tez}.pdf'
    for p in range(bas,bit+1):
        if not glob.glob(f'{kok}/ham/p{p:04d}-*.png'):
            subprocess.run(['pdfimages','-f',str(p),'-l',str(p),'-png',pdf,f'{kok}/ham/p{p:04d}'],check=True)
        ims=[]
        for f in sorted(glob.glob(f'{kok}/ham/p{p:04d}-*.png')):
            try: im=Image.open(f); 
            except Exception: continue
            if min(im.size)>=450: ims.append(f)
        for k,f in enumerate(ims[:4]):          # sayfadaki bütün büyük resimler (üstten alta)
            im=Image.open(f).convert('RGB')
            if don: im=im.rotate(don,expand=True)
            w,h=im.size; ek=str(k) if k else ''
            if not tek and w>h*1.15:
                x=bol(im)
                im.crop((x,0,w,h)).save(f'{kok}/{hedef}/s{p:04d}{ek}r.png'); im.crop((0,0,x,h)).save(f'{kok}/{hedef}/s{p:04d}{ek}l.png')
            else: im.save(f'{kok}/{hedef}/s{p:04d}{ek}t.png')
    print(len(glob.glob(f'{kok}/{hedef}/*.png')),'sayfa')
main()
