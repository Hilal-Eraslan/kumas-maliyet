# TCMB'nin günlük kur dosyasından USD ve EUR döviz satış kurunu alıp kur.json'a yazar.
import json, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone

ADRES = "https://www.tcmb.gov.tr/kurlar/today.xml"
istek = urllib.request.Request(ADRES, headers={"User-Agent": "Mozilla/5.0 (kumas-maliyet kur botu)"})
try:
    with urllib.request.urlopen(istek, timeout=30) as yanit:
        kok = ET.fromstring(yanit.read())
except Exception as hata:
    print("TCMB'ye ulaşılamadı:", hata)
    sys.exit(0)  # eski kur.json olduğu gibi kalır

def satis(kod):
    for c in kok.findall("Currency"):
        if c.get("CurrencyCode") == kod:
            return float(c.findtext("ForexSelling"))
    raise ValueError(kod + " bulunamadı")

try:
    veri = {
        "tarih": kok.get("Tarih"),            # örn. 18.12.2026
        "usd": satis("USD"),
        "eur": satis("EUR"),
        "kaynak": "TCMB döviz satış",
        "guncelleme": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    assert veri["tarih"] and veri["usd"] > 0 and veri["eur"] > 0
except Exception as hata:
    print("Kur okunamadı:", hata)
    sys.exit(0)

try:
    eski = json.load(open("kur.json", encoding="utf-8"))
except Exception:
    eski = {}
if all(eski.get(k) == veri[k] for k in ("tarih", "usd", "eur")):
    print("Kur değişmemiş:", veri["tarih"])
    sys.exit(0)

json.dump(veri, open("kur.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Yeni kur yazıldı:", veri)
