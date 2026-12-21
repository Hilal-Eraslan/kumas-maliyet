# Kumaş Maliyet Hesaplama 📱

Telefondan (Android ve iPhone) hızlıca kumaş maliyeti hesaplamak için uygulama.
Kurulum gerektirmez; GitHub Pages üzerinden açılır, telefonun ana ekranına uygulama gibi eklenir ve internet olmadan da çalışır.

## Özellikler
- USD/TL ve EUR/TL kuru: her gün TCMB'den (döviz satış) otomatik alınır, kurun tarihi yazar; istenirse manuel girilir
- **En / Gramaj** sekmesi: 1 kg kaç metre, 1 metre kaç gram, kg ↔ metre miktar çevirme
- **Çevrim** sekmesi: iplik numarası hesaplama ve Ne, Nm, NeK, NeL, NeW, Nf, Tex, Dtex, Denye dönüşümü
- 8 adede kadar iplik (karışım oranı, döviz: $ / € / ₺, birim fiyat)
- Örme fiyatı ve fire, boyahane fiyatı ve fire
- Kar payı / genel gider, vade ve aylık vade farkı
- Sonuçlar: ham kumaş, boyalı kumaş, kar dahil satış (₺, $, € / kg), metre fiyatı
- Kumaş eni ve gramajından "1 kg kaç metre" hesabı
- **Geçmiş:** Her hesaplama otomatik olarak geçmişe kaydedilir (gün gün listelenir, dokununca tekrar açılır)
- **Kaydet** ile önemli hesaplara ad verip ⭐ ile işaretleme
- WhatsApp / e-posta ile özet paylaşma
- Son girilen değerleri otomatik hatırlar

## Hesaplama formülleri
| Kalem | Formül |
|---|---|
| İplik maliyeti (₺/kg) | Birim fiyat × Kur × Karışım oranı |
| Ham kumaş | (Toplam iplik + Örme fiyatı) ÷ (1 − Örme fire) |
| Boyalı kumaş | (Ham kumaş + Boyahane fiyatı) ÷ (1 − Boya fire) |
| Kar payı tutarı | Boyalı kumaş × Kar oranı |
| Vade farkı | (Boyalı + Kar) × Aylık vade farkı × Vade (ay) |
| Kar dahil satış | Boyalı + Kar + Vade farkı |
| 1 kg kaç metre | 1000 ÷ (En × Gramaj) |
| Metre fiyatı | Satış (₺/kg) ÷ 1 kg'deki metre |

## Adım adım kurulum (GitHub'ı hiç kullanmamış olanlar için)

Tüm dosyalar tek klasörde, alt klasör yok. Bu yüzden yüklemeyi bilgisayardan da telefondan da yapabilirsin. Bilgisayardan yapmak daha kolay.

### 1. Zip'i aç
`kumas-maliyet.zip` dosyasına çift tıkla (telefonda: Dosyalar uygulamasında üzerine dokun). İçinden şu 7 dosya çıkar:
`index.html`, `manifest.json`, `sw.js`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, `README.md`

### 2. GitHub hesabı aç (ücretsiz)
1. https://github.com/signup adresine gir.
2. E-posta adresini, bir şifre ve bir **kullanıcı adı** yaz (örn. `ogunkumas`). Kullanıcı adını bir yere not et; uygulamanın adresinde kullanılacak.
3. "Ben robot değilim" doğrulamasını yap, e-postana gelen kodu gir.
4. Karşına sorular çıkarsa "Skip" (Atla) diyerek geçebilirsin. Ücretsiz plan (Free) yeterli.

### 3. Depo (repository) oluştur
Depo, dosyalarının duracağı klasör gibi düşün.
1. Sağ üstteki **+** işaretine bas → **New repository**.
2. **Repository name** kutusuna `kumas-maliyet` yaz.
3. **Public** seçili olsun (ücretsiz yayın için gerekli).
4. Başka hiçbir şeye dokunmadan en alttaki yeşil **Create repository** butonuna bas.

### 4. Dosyaları yükle
1. Açılan sayfada **uploading an existing file** yazan mavi bağlantıya bas.
   (Görmüyorsan: **Add file → Upload files**.)
2. Zip'ten çıkan 7 dosyayı seçip sayfaya sürükle (veya **choose your files** ile seç).
3. Dosyalar listede görününce en alttaki yeşil **Commit changes** butonuna bas.

### 5. Yayına al (GitHub Pages)
1. Deponun üstündeki menüden **Settings** (⚙️ Ayarlar) sekmesine gir.
2. Sol menüde **Pages**'e bas.
3. **Source** altında **Deploy from a branch** seçili olsun.
4. **Branch** kısmında **None** yazan yeri **main** yap, yanındaki klasör **/(root)** kalsın, **Save**'e bas.
5. 1–2 dakika bekleyip sayfayı yenile. Üstte "**Your site is live at …**" yazısı çıkar. Adres şöyledir:
   `https://KULLANICI-ADIN.github.io/kumas-maliyet/`

### 6. Telefona uygulama olarak ekle
**iPhone:** Adresi **Safari**'de aç → alttaki **Paylaş** (yukarı oklu kare) → **Ana Ekrana Ekle** → **Ekle**.

**Android:** Adresi **Chrome**'da aç → sağ üstteki **⋮** → **Uygulamayı yükle** (veya **Ana ekrana ekle**) → **Yükle**.

Artık ana ekrandaki "Kumaş Maliyet" simgesinden açabilirsin.

### Sorun olursa
- **404 / sayfa bulunamadı:** Birkaç dakika daha bekle. Adreste kullanıcı adını ve `kumas-maliyet` yazımını kontrol et. Dosya adı tam olarak `index.html` olmalı.
- **Ana ekrana ekle çıkmıyor:** iPhone'da Safari, Android'de Chrome kullandığından emin ol.

## Güncelleme
Yeni sürüm gelirse: depoda **Add file → Upload files** ile yeni dosyaları yükle, **Commit changes** de. Aynı isimli dosyalar otomatik değişir. Telefondaki uygulama birkaç dakika içinde (kapatıp açınca) yenilenir.
## Not
Kayıtlar telefonun kendi hafızasında tutulur; başka cihazla paylaşılmaz.

## Otomatik kur
`.github/workflows/kur.yml` her gün TCMB'nin `today.xml` dosyasından USD ve EUR döviz satış kurunu alır ve `kur.json` dosyasına yazar. Uygulama kuru bu dosyadan okur. Elle çalıştırmak için: depoda **Actions → TCMB kurunu güncelle → Run workflow**.
