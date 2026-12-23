"""Bölümlerdeki olgu kayıtlarını tek CSV'de toplar: python3 analiz/rapor_olgu_csv.py <bolum_klasoru> <cikti.csv> [haric_onek ...]"""
import json,sys,csv,pathlib
k,c,*h=sys.argv[1:]; n=0
with open(c,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['no','bolum','iddia','deger','hesap','dosya','gosterge','bolge','donem','satir_degerleri','kaynak'])
    for p in sorted(pathlib.Path(k).glob('b*.jsonl')):
        if p.name[:3] in h: continue
        for s in p.read_text(encoding='utf-8').splitlines():
            if not s.strip(): continue
            x=json.loads(s); L=x['satirlar']; u=lambda a:'; '.join(dict.fromkeys(str(r.get(a,'')) for r in L))
            w.writerow([x['id'],p.stem,x['iddia'],round(x['sonuc'],6),x.get('formul',''),u('dosya'),u('indicator')[:600],u('region')[:200],u('period')[:400],'; '.join(str(r.get('value','')) for r in L[:40]),x.get('kaynak','')]); n+=1
print(n,'kayıt')
