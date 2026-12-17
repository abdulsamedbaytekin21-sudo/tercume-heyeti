"""PDF'te tıpkıbasım (büyük resim + az metin) sayfa aralıklarını bulur. Kullanım: python tipki_bul.py TEZNO"""
import sys,subprocess,re,json
def bul(tez):
    pdf=f'/home/user/veri/tezler/{tez}.pdf'
    t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout.split('\f')
    L=subprocess.run(['pdfimages','-list',pdf],capture_output=True,text=True).stdout.split('\n')[2:]
    buyuk={}
    for l in L:
        p=l.split()
        if len(p)<5 or p[2]!='image': continue
        pg,w,h=int(p[0]),int(p[3]),int(p[4])
        if min(w,h)>=450 and w*h>buyuk.get(pg,(0,0,0))[0]: buyuk[pg]=(w*h,w,h)
    aday=[pg for pg in sorted(buyuk) if pg-1<len(t) and len(re.sub(r'\s','',t[pg-1]))<250]
    # ardışık koşular
    R=[];
    for pg in aday:
        if R and pg-R[-1][1]<=2: R[-1][1]=pg
        else: R.append([pg,pg])
    R=[r for r in R if r[1]-r[0]>=5]
    boyut=[buyuk[pg][1:] for r in R for pg in range(r[0],r[1]+1) if pg in buyuk]
    cift=sum(1 for w,h in boyut if w>h*1.15)
    return {'tez':tez,'sayfa':len(t),'araliklar':R,'resim':len(boyut),'cift_sayfa_orani':round(cift/max(len(boyut),1),2),'ornek_boyut':boyut[:3],
            'metin_karakter':sum(len(x) for x in t)}
if __name__=='__main__':
    for tez in sys.argv[1:]: print(json.dumps(bul(tez)))
