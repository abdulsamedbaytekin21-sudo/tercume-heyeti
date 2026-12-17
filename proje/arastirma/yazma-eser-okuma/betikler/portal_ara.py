import re,html,sys,json,subprocess,urllib.parse
CA='/home/user/veri/sertifika/yek-bundle.pem'
def get(url,params=None):
    if params: url+='?'+urllib.parse.urlencode(params,doseq=True)
    return subprocess.run(['curl','-sS','-m','60','-A','Mozilla/5.0','--cacert',CA,url],capture_output=True,text=True).stdout
def temiz(s):
    s=re.sub(r'<script.*?</script>','',s,flags=re.S); s=re.sub(r'<[^>]+>','|',s)
    return re.sub(r'(\s*\|\s*)+','|',re.sub(r'\s+',' ',html.unescape(s)))
ALAN=['Müellif adı','Dil','Tasnif no./Konu','İstinsah tarihi','Fiziksel özellikler','Kütüphane adı','Koleksiyon','Koleksiyon no.','Bibliyografik kayıt no.','Materyal türü','Yazı türü','Müstensih']
def ara(key,rpp=100,sayfa=1):
    t=get('https://portal.yek.gov.tr/works/search/full',{'key':key,'search_key_type':1,'search_form_type':'ALL_FIELDS','rpp':rpp,'go_to_page':sayfa})
    m=re.search(r'Toplam\s*(?:<[^>]+>\s*)*([\d\.]+)',t); top=int(m.group(1).replace('.','')) if m else 0
    out=[]
    for blok in re.split(r'(?=<[^>]+>\s*\d+\.\s*</)',t):
        if 'Bibliyografik kayıt no' not in blok: continue
        s=temiz(blok); p=s.split('|')
        d={'ham':s[:600]}
        m=re.match(r'\|?\s*(\d+)\.\|([^|]+)',s); d['baslik']=m.group(2).strip() if m else ''
        for i,x in enumerate(p):
            x=x.strip()
            if x in ALAN and i+2<len(p):
                v=p[i+1].strip(); v=p[i+2].strip() if v==':' else v.lstrip(': ')
                d[x]=v
        out.append(d)
    return top,out
if __name__=='__main__':
    top,r=ara(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 50)
    print('TOPLAM',top,'listelenen',len(r))
    for d in r: print(' *',d.get('baslik','')[:70],'|',d.get('Kütüphane adı'),'|',d.get('Koleksiyon'),d.get('Koleksiyon no.'),'| kayıt',d.get('Bibliyografik kayıt no.'),'|',d.get('Dil'))
