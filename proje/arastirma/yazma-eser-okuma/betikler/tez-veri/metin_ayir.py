"""Tez PDF'inin metin katmanından çeviriyazıyı varak ve (varsa) satır satır ayırır.
Kullanım: python metin_ayir.py TEZNO [--bas N --bit M] [--varak REGEX] [--satir REGEX]
Çıktı: tezveri/TEZNO/metin.json = {"varaklar":[{"ad":"1b","satirlar":[...]|None,"metin":"..."}], "satir_numarali":bool}"""
import sys,re,json,subprocess,argparse,os
sys.path.insert(0,os.path.dirname(__file__)); from ortak import *
VARAK_ADAY=[r'^\s*\[(\d{1,3})\s*[-/]?\s*([abAB])\]\s*$', r'^\s*\((\d{1,3})\s*[-/]?\s*([abAB])\)\s*$', r'\[(\d{1,3})\s*[-/]?\s*([abAB])\]', r'\((\d{1,3})\s*[-/]?\s*([abAB])\)',
            r'^\s*(\d{1,3})\s*[-/]?\s*([abAB])\s*$', r'\b(\d{1,3})\s*[-/]?\s*([ab])\b']
def sayfalar(tez,bas=None,bit=None):
    a=['pdftotext','-layout']+(['-f',str(bas)] if bas else [])+(['-l',str(bit)] if bit else [])+[f'/home/user/veri/tezler/{tez}.pdf','-']
    t=subprocess.run(a,capture_output=True,text=True).stdout
    return t.split('\f')
def dipnot_kes(s):
    L=s.split('\n')
    # sondaki sayfa numarası
    while L and not L[-1].strip(): L.pop()
    if L and re.match(r'^\s*\d{1,4}\s*$',L[-1]): L.pop()
    for i,l in enumerate(L):
        if re.match(r'^\s{0,6}\d{1,3}\s*$',l) and i+1<len(L) and L[i+1].strip() and (i==0 or not L[i-1].strip() or i>len(L)*0.5):
            return '\n'.join(L[:i])
        if re.match(r'^\s{0,4}\d{1,3}\s{1,3}\S',l) and i>len(L)*0.4 and i>0 and not L[i-1].strip() and re.search(r'[.:]',l) and len(l)<200 and not re.match(r'^\s*\d+\s+\(',l):
            # "12 Metinde ..." biçimli dipnot
            if all(re.match(r'^\s{0,4}(\d{1,3}\s|\S)',x) or not x.strip() for x in L[i:]) and re.search(r'[Mm]etinde|yazılmış|nüsha|bk\.|s\.\s*\d|A\.e\.|a\.g\.e',' '.join(L[i:])):
                return '\n'.join(L[:i])
    return '\n'.join(L)
def varak_bul(t,ozel=None):
    en=None
    for rx in ([ozel] if ozel else VARAK_ADAY):
        M=[(m.start(),m.end(),int(m.group(1)),m.group(2).lower()) for m in re.finditer(rx,t,re.M)]
        if len(M)<6: continue
        sira=[n*2+(v=='b') for _,_,n,v in M]; i=0; eniyi=(0,0,0)
        while i<len(M):
            j=i
            while j+1<len(M) and 0<sira[j+1]-sira[j]<=2: j+=1
            if j-i>eniyi[0]: eniyi=(j-i,i,j)
            i=j+1
        if eniyi[0]>=8 and (en is None or eniyi[0]>en[0]*1.2): en=(eniyi[0],rx,M[eniyi[1]:eniyi[2]+1])
    return en
def temizle(s):
    s=re.sub(r'-\s*\n\s*','-',s)                # satır sonu tire
    s=re.sub(r'\s*\n\s*',' ',s)
    s=re.sub(r'(?<=[^\s\d(\[/])\d{1,3}(?=[\s.,:;!?”"’\')]|$)','',s)   # kelimeye yapışık dipnot no
    s=re.sub(r'(?<=\s)\d{1,3}(?=\s)',' ',s)       # tek başına dipnot no
    s=re.sub(r'\s+',' ',s).strip()
    return s
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('tez'); ap.add_argument('--bas',type=int); ap.add_argument('--bit',type=int)
    ap.add_argument('--varak'); ap.add_argument('--satir',default=r'\((\d{1,2})\)'); a=ap.parse_args()
    S=sayfalar(a.tez,a.bas,a.bit)
    ham='\n'.join(S)
    eski=eski_font_mu(ham)
    if ham.count('Ģ')>len(ham)*0.002:      # bozuk Türkçe kodlaması (ş→Ģ, Ş→ġ, İ→Ġ)
        S=[x.replace('Ģ','ş').replace('ġ','Ş').replace('Ġ','İ') for x in S]
    S=[dipnot_kes(duzelt(s) if eski else s) for s in S]
    t='\n'.join(S)
    kok=f'/home/user/veri/tezveri/{a.tez}'; os.makedirs(kok,exist_ok=True)
    akis=temizle(re.sub(r'[\[(]\s*\d{1,3}\s*[-/]?\s*[abAB]\s*[\])]',' ',re.sub(a.satir,' ',t))).split()
    v=varak_bul(t,a.varak)
    if not v:
        json.dump({'tez':a.tez,'eski_font':eski,'satir_numarali':False,'varaklar':[],'akis':akis},open(f'{kok}/metin.json','w'),ensure_ascii=False)
        print(f'{a.tez}: varak işareti yok; akış {len(akis)} kelime, eski font: {eski}'); return
    _,rx,M=v
    out=[]; satir_sayisi=0
    for k,(s,e,n,x) in enumerate(M):
        son=M[k+1][0] if k+1<len(M) else min(len(t),e+6000)
        govde=t[e:son]
        P=list(re.finditer(a.satir,govde))
        nums=[int(p.group(1)) for p in P]
        satirlar=None
        if len(P)>=3 and nums[:3]==[1,2,3]:
            satirlar=[]
            for q,p in enumerate(P):
                if nums[q]!=q+1: break
                b=P[q+1].start() if q+1<len(P) and nums[q+1]==q+2 else len(govde)
                satirlar.append(temizle(govde[p.end():b]))
            satir_sayisi+=len(satirlar)
        out.append({'ad':f'{n}{x}','satirlar':satirlar,'metin':temizle(re.sub(a.satir,' ',govde))})
    num=sum(1 for o in out if o['satirlar'])
    json.dump({'tez':a.tez,'eski_font':eski,'varak_regex':rx,'satir_numarali':num>len(out)*0.7,'varaklar':out,'akis':akis},open(f'{kok}/metin.json','w'),ensure_ascii=False,indent=1)
    print(f'{a.tez}: {len(out)} varak yüzü ({out[0]["ad"]}–{out[-1]["ad"]}), satır numaralı: {num}, toplam satır {satir_sayisi}, eski font: {eski}, regex: {rx}')
main()
