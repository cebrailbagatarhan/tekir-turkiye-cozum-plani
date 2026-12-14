"""Retrieve the public BLS monthly series; python fetch_tech50.py OUTPUT_DIR."""
import csv, json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.request import urlopen, Request

API = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
START, END = 1976, 2026
SERIES = [
    ("CES0000000001","Tarım dışı toplam bordro","CES","bin iş","SA","ort"),
    ("CES5000000001","Bilgi sektörü (51)","CES","bin iş","SA","ort"),
    ("CES5051320001","Yazılım yayıncıları (5132)","CES","bin iş","SA","ort"),
    ("CES5051800001","Veri işleme, barındırma ve altyapı (518)","CES","bin iş","SA","ort"),
    ("CES5051900001","Web ve diğer bilgi hizmetleri (519)","CES","bin iş","SA","ort"),
    ("CES5051700001","Telekomünikasyon (517)","CES","bin iş","SA","ort"),
    ("CES6054150001","Bilgisayar sistem tasarımı (5415)","CES","bin iş","SA","ort"),
    ("CES3133400001","Bilgisayar ve elektronik imalatı (334)","CES","bin iş","SA","ort"),
    ("CES3133410001","Bilgisayar ve çevre birimleri (3341)","CES","bin iş","SA","ort"),
    ("CES3133440001","Yarı iletken ve diğer elektronik bileşenler (3344)","CES","bin iş","SA","ort"),
    ("LNS14000000","ABD işsizlik oranı","CPS","%","SA","ort"),
    ("LNU04032237","Bilgi sektörü işsizlik oranı","CPS","%","NSA","ort"),
    ("JTS000000000000000LDL","Tarım dışı işten çıkarma ve fesih (SA)","JOLTS","bin olay","SA","top"),
    ("JTS510000000000000LDL","Bilgi: işten çıkarma ve fesih (SA)","JOLTS","bin olay","SA","top"),
    ("JTS510000000000000HIL","Bilgi: işe alım (SA)","JOLTS","bin olay","SA","top"),
    ("JTS510000000000000QUL","Bilgi: istifa (SA)","JOLTS","bin olay","SA","top"),
    ("JTS510000000000000JOL","Bilgi: açık iş (SA)","JOLTS","bin açık iş","SA","ort"),
    ("JTS540099000000000LDL","Profesyonel/iş hizmetleri: işten çıkarma ve fesih (SA)","JOLTS","bin olay","SA","top"),
    ("JTU000000000000000LDL","Tarım dışı işten çıkarma ve fesih (NSA)","JOLTS","bin olay","NSA","top"),
    ("JTU510000000000000LDL","Bilgi: işten çıkarma ve fesih (NSA)","JOLTS","bin olay","NSA","top"),
    ("JTU510000000000000HIL","Bilgi: işe alım (NSA)","JOLTS","bin olay","NSA","top"),
    ("JTU510000000000000QUL","Bilgi: istifa (NSA)","JOLTS","bin olay","NSA","top"),
    ("JTU510000000000000JOL","Bilgi: açık iş (NSA)","JOLTS","bin açık iş","NSA","ort"),
    ("JTU540099000000000LDL","Profesyonel/iş hizmetleri: işten çıkarma ve fesih (NSA)","JOLTS","bin olay","NSA","top"),
]
META = {s[0]:s[1:] for s in SERIES}

def pull(ids, first, last):
    body = json.dumps(dict(seriesid=ids,startyear=str(first),endyear=str(last))).encode()
    req=Request(API,data=body,headers={"Content-Type":"application/json","User-Agent":"Tekir archive reproducible public data"})
    for i in range(3):
        try:
            with urlopen(req,timeout=35) as resp: obj=json.load(resp)
            assert obj["status"]=="REQUEST_SUCCEEDED", obj.get("message")
            series=obj["Results"]["series"]
            assert set(item["seriesID"] for item in series)==set(ids)
            return series
        except Exception:
            if i==2: raise
            time.sleep(2**i)

def main(path):
    path.mkdir(parents=True,exist_ok=True)
    ids=list(META)
    jobs=[(ids[i:i+20],start,min(start+8,END)) for i in range(0,len(ids),20) for start in range(START,END+1,9)]
    rows={}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for block in pool.map(lambda j:pull(*j),jobs):
            for entry in block:
                sid=entry["seriesID"]
                name,program,unit,sa,agg=META[sid]
                for x in entry["data"]:
                    if not re.fullmatch(r"M(0[1-9]|1[0-2])",x["period"]): continue
                    period=f'{x["year"]}-{x["period"][1:]}'
                    try: value=float(x["value"])
                    except ValueError: continue
                    notes="; ".join(" ".join([f.get("code",""),f.get("text","")]).strip() for f in x["footnotes"] if f)
                    status="geçici" if any(f.get("code")=="P" or "preliminary" in f.get("text","").lower() for f in x["footnotes"] if f) else "resmî istatistik"
                    key=(sid,period)
                    assert key not in rows,key
                    rows[key]=(sid,period,value,unit,sa,program,status,notes,"https://data.bls.gov/timeseries/"+sid)
    by=defaultdict(list)
    for row in sorted(rows.values(),key=lambda x:(ids.index(x[0]),x[1])): by[row[0]].append(row)
    assert set(by)==set(META),list(set(META)-set(by))
    out=[r for sid in ids for r in by[sid]]
    header=["series_id","period","value","unit","seasonal_adjustment","program","status","source_footnote","source_url"]
    def write(name,h,rr):
        with (path/name).open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f,lineterminator="\n"); w.writerow(h);w.writerows(rr)
    write("abd-teknoloji-aylik-1976-2026.csv",header,out)
    coverage=[]
    annual=[]
    for sid in ids:
        name,program,unit,sa,agg=META[sid]
        rr=by[sid]; counts=Counter(r[1][:4] for r in rr)
        keys={r[1] for r in rr}
        missing=[f"{y}-{m:02}" for y in range(int(rr[0][1][:4]),int(rr[-1][1][:4])+1) for m in range(1,13) if rr[0][1]<=f"{y}-{m:02}"<=rr[-1][1] and f"{y}-{m:02}" not in keys]
        coverage.append([sid,name,program,unit,sa,rr[0][1],rr[-1][1],len(rr),len(missing),", ".join(missing),agg,"https://data.bls.gov/timeseries/"+sid])
        groups=defaultdict(list)
        for r in rr:groups[int(r[1][:4])].append(r)
        for y, rrs in groups.items():
            vals=[r[2] for r in rrs]
            annual.append([sid,name,y,len(vals),round(sum(vals) if agg=="top" else sum(vals)/len(vals),6),unit,sa,agg,("tam" if len(vals)==12 else "kısmi"),("geçici veri içerir" if any(r[6]=="geçici" for r in rrs) else "kaynak seriden hesaplandı")])
    write("kapsam.csv",["series_id","indicator","program","unit","seasonal_adjustment","first","last","n","internal_missing_count","internal_missing_months","aggregation","source_url"],coverage)
    write("abd-teknoloji-yillik-1976-2026.csv",["series_id","indicator","year","months","value","unit","seasonal_adjustment","aggregation","coverage","status"],annual)
    doc=dict(accessed=date.today().isoformat(),coverage=coverage,annual=annual,header=header,monthly=out)
    (path/"data.json").write_text(json.dumps(doc,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"monthly":len(out),"annual":len(annual),"coverage":[[r[0],*r[5:10]] for r in coverage]},ensure_ascii=False))

if __name__=="__main__": main(Path(sys.argv[1]))
