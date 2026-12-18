"""Ajanlara verilecek sayfaları seçer: her tezde satır kesimi en düzgün N sayfayı puanlar, paketini hazırlar, görev listesi yazar.
Kullanım: python ajan_gorev.py CIKTI.json N TEZNO...     (zaten çıktısı olan sayfalar atlanır)
Puan (yalnız geometri, token harcamaz): satır sayısı, satırların eğimi, genişlik tutarlılığı, çözünürlük."""
import sys,os,json,glob,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ajan_hazirla import cokgenler,sira_geo
from PIL import Image
K='/home/user/veri/tezveri'; PY='/home/user/kraken-env/bin/python'
def puan(x):
    try: W,H=Image.open(x[:-4]+'.png').size
    except Exception: return 0,{}
    R=sira_geo(cokgenler(x),W)
    if len(R)<6: return 0,{'n':len(R)}
    en=sorted(r['x1']-r['x0'] for r in R); boy=sorted(r['y1']-r['y0'] for r in R); me=en[len(en)//2]; mb=boy[len(boy)//2]
    genis=[r for r in R if r['x1']-r['x0']>=0.6*me]
    egim=sorted((r['y1']-r['y0'])/max(1,r['x1']-r['x0']) for r in genis)[len(genis)//2]
    tutar=len(genis)/len(R)
    p=1.0
    if len(R)>70: p*=0.4
    if egim>0.22: p*=0.15
    elif egim>0.16: p*=0.6
    p*=tutar
    if mb<22: p*=0.4
    elif mb<30: p*=0.75
    if me<350: p*=0.5
    p*=min(1,len(genis)/12)
    return round(p,3),{'n':len(R),'genis':len(genis),'egim':round(egim,3),'boy':mb,'en':me}
def main():
    cik=sys.argv[1]; N=int(sys.argv[2]); G=[]; ozet={}
    for t in sys.argv[3:]:
        A=f'{K}/ajan/{t}'; S=[]
        for x in sorted(glob.glob(f'{K}/{t}/sayfa/*.xml')):
            s=os.path.basename(x)[:-4]
            if os.path.exists(f'{A}/cikti_{s}.jsonl'): continue
            p,b=puan(x); S.append((p,s,b))
        S.sort(reverse=True); sec=[(p,s,b) for p,s,b in S[:N] if p>=0.35]
        ozet[t]=[(s,p,b) for p,s,b in S[:N]]
        if not sec: continue
        sayf=[s for _,s,_ in sec]
        subprocess.run([PY,f'{K}/betik/ajan_hazirla.py',t]+sayf,capture_output=True)
        sayf=[s for s in sayf if os.path.exists(f'{A}/genel_{s}.png')]
        if sayf: G.append({'tez':t,'sayfalar':sayf})
    json.dump(G,open(cik,'w'),ensure_ascii=False); json.dump(ozet,open(cik[:-5]+'_puan.json','w'),ensure_ascii=False)
    for g in G: print(g['tez'],g['sayfalar'],[o[1] for o in ozet[g['tez']]][:len(g['sayfalar'])])
    print('seçilmeyen:',[t for t in ozet if t not in [g['tez'] for g in G]],[ozet[t][:1] for t in ozet if t not in [g['tez'] for g in G]])
if __name__=='__main__': main()
