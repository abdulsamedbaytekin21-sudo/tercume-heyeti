"""Sayfa resimleri için Kraken'i toplu çalıştırır (model bir kez yüklenir). 
Kullanım: python kraken_toplu.py LISTE.txt [isci=4] [parti=12]   (LISTE: her satır bir .png yolu; çıktı aynı adla .xml)"""
import sys,os,subprocess,concurrent.futures as cf
K='/home/user/kraken-env/bin/kraken'; M='/home/user/veri/modeller/kraken-ppocrv6-medium.safetensors'
def calis(parti):
    a=[K,'-d','cpu','--threads','1','-x']
    for p in parti: a+=['-i',p,p[:-4]+'.xml']
    a+=['segment','-bl','ocr','-m',M]
    env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    r=subprocess.run(a,capture_output=True,text=True,env=env)
    return len([p for p in parti if os.path.exists(p[:-4]+'.xml')]),r.returncode
L=[l.strip() for l in open(sys.argv[1]) if l.strip()]
L=[p for p in L if not (os.path.exists(p[:-4]+'.xml') and os.path.getsize(p[:-4]+'.xml')>500)]
isci=int(sys.argv[2]) if len(sys.argv)>2 else 4; n=int(sys.argv[3]) if len(sys.argv)>3 else 12
P=[L[i:i+n] for i in range(0,len(L),n)]
print(len(L),'sayfa',len(P),'parti',flush=True); tam=0
with cf.ThreadPoolExecutor(isci) as ex:
    for ok,rc in ex.map(calis,P):
        tam+=ok; print('tamam',tam,'/',len(L),'rc',rc,flush=True)
