"""Satır resimlerini (ikinci geçiş) Kraken'le okur: {ad}.png → {ad}.kr.txt. Kullanım: python satir_oku.py TEZNO... [isci=4]"""
import sys,os,glob,subprocess,concurrent.futures as cf
K='/home/user/kraken-env/bin/kraken'; M='/home/user/veri/modeller/kraken-ppocrv6-medium.safetensors'
def calis(parti):
    a=[K,'-d','cpu','--threads','1']
    for p in parti: a+=['-i',p,p[:-4]+'.kr.txt']
    a+=['ocr','-s','-m',M]
    subprocess.run(a,capture_output=True,env=dict(os.environ,OMP_NUM_THREADS='1'))
    return len(parti)
L=[]
for t in sys.argv[1:]:
    L+=[p for p in sorted(glob.glob(f'/home/user/veri/tezveri/{t}/satir/*.png')) if not os.path.exists(p[:-4]+'.kr.txt')]
P=[L[i:i+60] for i in range(0,len(L),60)]; print(len(L),'satır',flush=True); n=0
with cf.ThreadPoolExecutor(4) as ex:
    for k in ex.map(calis,P): n+=k; print('tamam',n,flush=True)
