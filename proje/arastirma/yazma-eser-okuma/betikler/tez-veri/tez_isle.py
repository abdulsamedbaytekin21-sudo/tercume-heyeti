"""Bir tez için uçtan uca hazırlık.
  python tez_isle.py hazirla TEZNO [azami_pdf_sayfa=14]   → tıpkıbasım sayfalarını seç, çıkar; sayfa yollarını yazdırır
  python tez_isle.py hizala  TEZNO                         → metni ayır, hizala
"""
import sys,os,subprocess,json,glob
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
from tipki_bul import bul
PY='/home/user/kraken-env/bin/python'
def hazirla(tez,azami=14):
    kok=f'/home/user/veri/tezveri/{tez}'; os.makedirs(kok,exist_ok=True)
    b=bul(tez); json.dump(b,open(f'{kok}/tipki.json','w'))
    S=[p for r in b['araliklar'] for p in range(r[0],r[1]+1)]
    if len(S)<4: return []
    S=S[1:-1] if len(S)>8 else S                 # ilk/son (kapak, zahriye) çoğu kez metin değil
    if b['cift_sayfa_orani']<0.5: azami*=2       # tek sayfalıksa iki katı PDF sayfası
    if len(S)>azami:
        adim=len(S)/azami; S=[S[int(i*adim)] for i in range(azami)]
    for p in S:
        subprocess.run(['python3',f'{B}/sayfa_cikar.py',tez,str(p),str(p)],capture_output=True)
    return sorted(glob.glob(f'{kok}/sayfa/*.png'))
def hizala(tez):
    kok=f'/home/user/veri/tezveri/{tez}'
    r1=subprocess.run(['python3',f'{B}/metin_ayir.py',tez],capture_output=True,text=True); print(r1.stdout.strip()[:160],r1.stderr.strip()[-200:])
    r2=subprocess.run([PY,f'{B}/hizala.py',tez],capture_output=True,text=True); print(r2.stdout.strip(),r2.stderr.strip()[-300:])
    # ikinci geçiş: ilk hizalama umut veriyorsa satır resimlerini tek tek okut, yeniden hizala
    try: R=[json.loads(l) for l in open(f'{kok}/hizali.jsonl')]
    except Exception: R=[]
    bz=sorted(r['benzerlik'] for r in R)
    if os.environ.get('IKINCI') and len(R)>=30 and bz[len(bz)//2]>=0.45:   # ikinci okuma yalnız istenirse (eşleştirme artık alt ajanlarda)
        subprocess.run([PY,f'{B}/satir_oku.py',tez],capture_output=True,text=True)
        r3=subprocess.run([PY,f'{B}/hizala.py',tez],capture_output=True,text=True); print(r3.stdout.strip(),r3.stderr.strip()[-300:])
if __name__=='__main__':
    if sys.argv[1]=='hazirla':
        for f in hazirla(sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 14): print(f)
    else: hizala(sys.argv[2])
