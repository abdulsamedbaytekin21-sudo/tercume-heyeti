"""Opus alt ajanı için sayfa paketini hazırlar: numaralı satır kutulu sayfa görüntüsü, numaralı satır şeritleri, tez metni.
Kraken'in yalnız satır YERLERİ kullanılır; okuması kullanılmaz.
Kullanım: python ajan_hazirla.py TEZNO [SAYFA_ADI ...]   (sayfa adı verilmezse XML'i olan bütün sayfalar)
Çıktı: tezveri/ajan/TEZNO/{genel_SAYFA.png, serit_SAYFA_n.png, satir/TEZNO_SAYFA_gNN.png, kutular.json, tez_metni.txt}"""
import sys,os,json,glob,re,subprocess
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
from ortak import kraken_satirlar,eski_font_mu,duzelt
from PIL import Image,ImageDraw,ImageFont,ImageFilter
K='/home/user/veri/tezveri'
F=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def cokgenler(xml):
    t=open(xml,encoding='utf-8').read(); out=[]
    for l in re.findall(r'<TextLine.*?</TextLine>',t,re.S):
        c=re.search(r'<Coords points="([^"]+)"',l)
        if not c: continue
        P=[tuple(map(int,p.split(','))) for p in c.group(1).split()]
        if len(P)<3: continue
        xs=[p[0] for p in P]; ys=[p[1] for p in P]
        out.append({'x0':min(xs),'x1':max(xs),'y0':min(ys),'y1':max(ys),'P':[P]})
    return out
def sira_geo(L,W=None,satir_once=False):
    """Yalnız geometriyle satırlar: Kraken'in satır çokgenleri olduğu gibi alınır; çok küçük parçalar elenir.
    Aynı hizadaki iki parça ancak aralarındaki boşluk çok darsa (aynı satırın kopmuş parçaları) birleştirilir;
    karşılıklı iki sayfa ya da iki sütun birleştirilmez. İki sütun/sayfa varsa sıra: önce sağdaki, sonra soldaki
    (şiirde satir_once=True: satır satır, sağdan sola)."""
    L=[l for l in L if l['x1']-l['x0']>8 and l['y1']-l['y0']>4]
    if not L: return []
    Wm=max(l['x1']-l['x0'] for l in L); W=W or max(l['x1'] for l in L)
    genis=[l for l in L if l['x1']-l['x0']>=0.3*Wm] or L
    H=sorted(l['y1']-l['y0'] for l in genis)[len(genis)//2]
    ana=[l for l in L if (l['y1']-l['y0'])>=0.4*H and (l['x1']-l['x0'])>=0.06*Wm]
    ana.sort(key=lambda l:(l['y0']+l['y1'])/2); sira=[]
    def ayrac(S):
        en_iyi=None
        for c in range(int(0.35*W),int(0.65*W),max(1,W//100)):
            kesen=sum(1 for r in S if r['x0']<c<r['x1']); sag=sum(1 for r in S if r['x0']>=c); sol=sum(1 for r in S if r['x1']<=c)
            if sag>=3 and sol>=3 and kesen<=0.1*len(S) and (en_iyi is None or kesen<en_iyi[0]): en_iyi=(kesen,c)
        return en_iyi[1] if en_iyi else None
    c0=ayrac(ana); sinir=0.02*W if satir_once else 0.08*W      # aynı sütundaki kopuk satır parçaları birleştirilir; şiirde mısralar ayrı kalır
    for l in ana:
        for s in sira[-4:]:
            ort=min(l['y1'],s['y1'])-max(l['y0'],s['y0']); kisa=min(l['y1']-l['y0'],s['y1']-s['y0'])
            bosluk=max(l['x0'],s['x0'])-min(l['x1'],s['x1'])
            karsi=c0 is not None and ((l['x0']+l['x1'])/2-c0)*((s['x0']+s['x1'])/2-c0)<0
            if ort>=0.6*kisa and -0.01*W<=bosluk<sinir and not karsi:
                s['P']+=l['P']; s['x0']=min(s['x0'],l['x0']); s['x1']=max(s['x1'],l['x1']); s['y0']=min(s['y0'],l['y0']); s['y1']=max(s['y1'],l['y1']); break
        else: sira.append(dict(l,P=list(l['P'])))
    c=ayrac(sira); en_iyi=(0,c) if c is not None else None
    # düzyazıda satırlar iki yana yaslıdır: kesicinin kısa bıraktığı satır uçlarını sütunun ortak kenarına kadar uzat
    if not satir_once:
        for grup in ([[r for r in sira if (r['x0']+r['x1'])/2>=c],[r for r in sira if (r['x0']+r['x1'])/2<c]] if c is not None else [sira]):
            if len(grup)<5: continue
            me=sorted(r['x1']-r['x0'] for r in grup)[len(grup)//2]; g=[r for r in grup if r['x1']-r['x0']>=0.6*me]
            if len(g)<5: continue
            X0=sorted(r['x0'] for r in g)[int(len(g)*0.15)]; X1=sorted(r['x1'] for r in g)[int(len(g)*0.85)]
            for r in g:
                if r['x1']-r['x0']<0.75*(X1-X0): continue
                en=r['x1']-r['x0']
                for uc,X in ((min,X0),(max,X1)):
                    xs=uc(x for P in r['P'] for x,y in P); fark=(xs-X) if uc is min else (X-xs)
                    if not 0.01*en<fark<0.15*en: continue
                    ys=[y for P in r['P'] for x,y in P if abs(x-xs)<=0.06*en+2]
                    if not ys: continue
                    a,b=(X,xs+2) if uc is min else (xs-2,X)
                    a,b=int(a),int(b); r['P']=r['P']+[[(a,min(ys)),(b,min(ys)),(b,max(ys)),(a,max(ys))]]
                    r['x0']=min(r['x0'],a); r['x1']=max(r['x1'],b)
    if en_iyi and not satir_once:
        c=en_iyi[1]; sagdaki=[r for r in sira if (r['x0']+r['x1'])/2>=c]; soldaki=[r for r in sira if (r['x0']+r['x1'])/2<c]
        sira=sorted(sagdaki,key=lambda r:(r['y0']+r['y1'])/2)+sorted(soldaki,key=lambda r:(r['y0']+r['y1'])/2)
    else:
        sira.sort(key=lambda r:(round(((r['y0']+r['y1'])/2)/(0.6*H)),-r['x1']))
    return sira
def kes(im,r,pay=6):
    """Satırı çokgenine göre kes: çokgen dışı, sayfanın kâğıt rengiyle doldurulur (komşu satırların taşması görünmesin)."""
    W,H=im.size; yan=max(pay,int(0.035*(r['x1']-r['x0'])))      # satır uçlarında kesicinin dışarıda bıraktığı harf/kelime için yanlara pay
    k=(max(r['x0']-yan,0),max(r['y0']-pay,0),min(r['x1']+yan,W),min(r['y1']+pay,H))
    c=im.crop(k); m=Image.new('L',c.size,0); d=ImageDraw.Draw(m)
    for P in r['P']: d.polygon([(x-k[0],y-k[1]) for x,y in P],fill=255)
    for uc in (min,max):                                         # her uçta, çokgenin o uçtaki yüksekliği kadar bir şerit de açık kalsın
        xs=uc(x for P in r['P'] for x,y in P); ys=[y for P in r['P'] for x,y in P if abs(x-xs)<=0.06*(r['x1']-r['x0'])+2]
        if ys: d.rectangle([min(xs,xs-yan if uc is min else xs)-k[0],min(ys)-k[1],max(xs,xs+yan if uc is max else xs)-k[0],max(ys)-k[1]],fill=255)
    m=m.filter(ImageFilter.MaxFilter(2*pay+1))
    kucuk=c.resize((8,8)).convert('L'); px=sorted(c.resize((16,16)).getdata(),key=lambda p:sum(p)); zemin=px[int(len(px)*0.8)]
    bg=Image.new('RGB',c.size,zemin); bg.paste(c,(0,0),m); return bg,k
def tez_metni(tez,cik,numarasiz=False):
    pdf=f'/home/user/veri/tezler/{tez}.pdf'
    S=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout.split('\f')
    ham='\n'.join(S)
    if eski_font_mu(ham): S=[duzelt(s) for s in S]
    if ham.count('Ģ')>len(ham)*0.002: S=[x.replace('Ģ','ş').replace('ġ','Ş').replace('Ġ','İ') for x in S]
    with open(cik,'w',encoding='utf-8') as f:
        for i,s in enumerate(S):
            s='\n'.join(re.sub(r'[ \t]+',' ',l).strip() for l in s.split('\n') if l.strip())
            if numarasiz: s=re.sub(r'\(\d{1,2}\)\s*','',s)
            if s: f.write(f'=== PDF sayfa {i+1} ===\n{s}\n')
def main():
    tez=sys.argv[1]; ist=[a for a in sys.argv[2:] if not a.startswith('--')]; kok=f'{K}/{tez}'; A=f'{K}/ajan/{tez}'; os.makedirs(f'{A}/satir',exist_ok=True)
    if not os.path.exists(f'{A}/tez_metni.txt'): tez_metni(tez,f'{A}/tez_metni.txt','--numarasiz' in sys.argv)
    X=sorted(glob.glob(f'{kok}/sayfa/*.xml')); 
    if ist: X=[x for x in X if os.path.basename(x)[:-4] in ist]
    KUTU=json.load(open(f'{A}/kutular.json')) if os.path.exists(f'{A}/kutular.json') else {}
    try:
        m={str(q['tez_no']):q for q in json.load(open('/home/user/veri/tezler/manifest.json'))}.get(tez,{})
        SIIR=any(k in (m.get('genre') or '').lower() for k in ('divan','şiir','mecmua','mesnevi','manzum'))
    except Exception: SIIR=False
    for x in X:
        sayfa=os.path.basename(x)[:-4]
        im=Image.open(x[:-4]+'.png').convert('RGB'); W,H=im.size
        R=sira_geo(cokgenler(x),W,SIIR)
        if len(R)<3: continue
        for eski in [a for a in KUTU if a.split('_')[1]==sayfa]: del KUTU[eski]          # sayfa yeniden hazırlanıyorsa eski kutuları sil
        for f in glob.glob(f'{A}/satir/{tez}_{sayfa}_g*.png')+glob.glob(f'{A}/serit_{sayfa}_*.png'): os.remove(f)
        gen=im.copy(); d=ImageDraw.Draw(gen); fs=max(14,int(H/60)); adlar=[]
        renk=[(220,0,0),(0,0,220),(0,130,0),(190,0,190),(210,110,0)]
        for k,r in enumerate(R):
            ad=f'{tez}_{sayfa}_g{k+1:02d}'; c,kutu=kes(im,r); c.save(f'{A}/satir/{ad}.png'); KUTU[ad]={'kutu':kutu,'cokgen':r['P']}; adlar.append(ad)
            for P in r['P']: d.polygon(P,outline=renk[k%5])
            d.text((max(r['x0']-fs*2,0),(r['y0']+r['y1'])//2-fs//2),str(k+1),fill=renk[k%5],font=F(fs))
        o=1500/max(W,H)
        if o<1: gen=gen.resize((int(W*o),int(H*o)))
        gen.save(f'{A}/genel_{sayfa}.png')
        for n in range(0,len(adlar),8):          # şerit sayfaları: 8 satır, her biri numaralı
            P=[]
            for ad in adlar[n:n+8]:
                c=Image.open(f'{A}/satir/{ad}.png'); o=min(1300/c.width,170/c.height); P.append(c.resize((max(1,int(c.width*o)),max(1,int(c.height*o)))))
            sh=Image.new('RGB',(1400,sum(p.height+14 for p in P)+10),'white'); d=ImageDraw.Draw(sh); y=10
            for j,p in enumerate(P):
                d.text((8,y+p.height//2-14),f'{n+j+1:02d}',fill=(0,0,200),font=F(28)); sh.paste(p,(1400-p.width-8,y)); y+=p.height+14
            sh.save(f'{A}/serit_{sayfa}_{n//8+1}.png')
        print(sayfa,len(R),'kutu')
    json.dump(KUTU,open(f'{A}/kutular.json','w'))
if __name__=='__main__': main()
