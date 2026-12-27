import csv, json, sys
from collections import defaultdict
ham, out_csv, out_json = sys.argv[1:4]
E="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
FLAG={"b":"seride kırılma","d":"tanım farklı","e":"tahmini","i":"Eurostat'ın atadığı değer","p":"geçici"}
BOLGE={"EA21":"Euro Bölgesi","EA":"Euro Bölgesi","DE":"Almanya","FR":"Fransa","IT":"İtalya","ES":"İspanya","US":"ABD","JP":"Japonya"}
# kod: (ad, birim, tema, kaynak, url sablonu ({g}=geo), not)
META={
 "UNE":("İşsizlik oranı (mevsimsellikten arındırılmış)","% işgücü","İşgücü","Eurostat (une_rt_m)",E+"une_rt_m?geo={g}&s_adj=SA&age=TOTAL&unit=PC_ACT&sex=T","15-74 yaş, Eurostat uyumlaştırılmış tanım; ulusal manşet oranlardan (ör. ABD BLS 16+) küçük farklar olabilir. Euro Bölgesi = EA21 (2026'dan itibaren 21 ülkelik sabit bileşim, geriye doğru hesaplanmış)."),
 "HICP":("Uyumlaştırılmış TÜFE (HICP), yıllık değişim","%","Enflasyon","Eurostat (prc_hicp_manr)",E+"prc_hicp_manr?geo={g}&coicop=CP00&unit=RCH_A","Euro Bölgesi = EA (değişen bileşim, ECB'nin manşet serisi). ABD satırı Eurostat'ın HICP benzeri karşılaştırma serisidir, BLS'nin resmî TÜFE'si değildir."),
 "HICPB":("Uyumlaştırılmış TÜFE (HICP), yıllık değişim","%","Enflasyon","Eurostat (prc_hicp_minr)",E+"prc_hicp_minr?geo={g}&coicop18=TOTAL&unit=RCH_A","2026'dan itibaren yeni ECOICOP 2 veri setinden; 2025-12 değeri beş bölgede de eski setle aynı, seri kesintisiz uzuyor."),
 "IP":("Sanayi üretimi (B-D), takvim etkisinden arındırılmış, yıllık değişim","%","Sanayi","Eurostat (sts_inpr_m)",E+"sts_inpr_m?geo={g}&indic_bt=PRD&nace_r2=B-D&s_adj=CA&unit=PCH_SM","Önceki yılın aynı ayına göre değişim; madencilik, imalat ve enerji dahil."),
 "GDP":("Reel GSYH büyümesi, önceki yılın aynı çeyreğine göre","%","Büyüme","Eurostat (namq_10_gdp)",E+"namq_10_gdp?geo={g}&na_item=B1GQ&unit=CLV_PCH_SM&s_adj=SCA","Zincirlenmiş hacim, mevsim ve takvim etkisinden arındırılmış. investing.com takviminde çoğu ülke için çeyreklik (QoQ) değişim de gösterilir; bu seri yıllık karşılaştırmadır."),
 "CCI":("Tüketici güven göstergesi (AB uyumlaştırılmış, denge)","denge puanı","Güven","Eurostat (ei_bsco_m)",E+"ei_bsco_m?geo={g}&indic=BS-CSMCI&s_adj=SA&unit=BAL","AB Komisyonu anketi, net denge (0 nötr). Almanya GfK, Fransa INSEE gibi ulusal endekslerden farklı ölçektir; yön benzerdir."),
}
order=list(META)
def periods(start,freq,n):
    if freq=="M":
        y,m=map(int,start.split("-"))
        for _ in range(n):
            yield f"{y}-{m:02d}"; m+=1
            if m>12: y,m=y+1,1
    else:
        y,q=int(start[:4]),int(start[-1])
        for _ in range(n):
            yield f"{y}-Q{q}"; q+=1
            if q>4: y,q=y+1,1
def parse_flags(fl,n):
    out={}
    if not fl: return out
    if fl.startswith("all="): return {i:fl[4:] for i in range(n)}
    for part in fl.split(";"):
        k,f=part.split("=")
        if "-" in k:
            a,b=map(int,k.split("-")); out.update({i:f for i in range(a,b+1)})
        else: out[int(k)]=f
    return out
rows=[]
for line in open(ham,encoding="utf-8"):
    if line.startswith("#") or not line.strip(): continue
    p=line.rstrip("\n").split("|")
    kod,geo,start,freq,vals=p[:5]
    ad,birim,tema,src,url,not0=META[kod]
    vs=vals.split(",")
    flags=parse_flags(p[5] if len(p)>5 else "",len(vs))
    for i,(per,v) in enumerate(zip(periods(start,freq,len(vs)),vs)):
        if v=="": continue
        f=flags.get(i)
        status="kurum tahmini" if f in ("e","i") else "gerçekleşme"
        notes=[n for n in [not0, f"Eurostat bayrağı '{f}': {FLAG[f]}" if f else ""] if n]
        rows.append({"indicator":ad,"region":BOLGE[geo],"period":per,"value":float(v),"unit":birim,"status":status,
            "source":src,"source_url":url.format(g=geo)+f"&time={per}","note":"; ".join(notes),"tema":tema,"_k":kod})
ro=list(BOLGE.values())
rows.sort(key=lambda r:(order.index(r["_k"]) if r["_k"]!="HICPB" else order.index("HICP"),ro.index(r["region"]),r["period"]))
for r in rows: del r["_k"]
cols=["indicator","region","period","value","unit","status","source","source_url","note","tema"]
with open(out_csv,"w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=cols,quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
json.dump(rows,open(out_json,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
s=defaultdict(list)
for r in rows: s[(r["indicator"][:30],r["region"])].append(r["period"])
for k,v in s.items(): print(len(v),v[0],v[-1],k)
print(len(rows))
