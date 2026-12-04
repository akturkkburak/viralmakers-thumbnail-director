# Global thumbnail araştırması

Her görevde görsel üretiminden önce yapılır. Amaç: bu videonun konusuna en yakın, son dönemde
kendi kanal ortalamasının üzerine çıkmış thumbnail'lerin **mekanizmasını** anlamak.

## Yöntem
1. **Aday listesi.** Konuya göre 10–20 kanal seç (aşağıdaki havuz başlangıçtır; içerik türüne göre
   WebSearch ile yeni kanallar bul: "cheap vs expensive date youtube", "blind date game show" vb.).
2. **Veri toplama.** Tarayıcı aracıyla (Playwright MCP veya Claude in Chrome) `youtube.com` üzerinde
   herhangi bir sayfayı aç ve `scripts/yt_scan.js` içindeki fonksiyonu handle listesiyle çalıştır.
   Çıktı: kanal başına son ~30 video (id, başlık, izlenme, yayın yaşı). Tarayıcı aracı yoksa
   WebSearch/WebFetch ile ilerle ve raporda veri eksikliğini belirt. Ham taramayı
   `assets/global-references/scan_YYYY-MM-DD.json` olarak sakla (30 gün içinde yeniden kullanılabilir).
3. **Oran.** Her video için `izlenme / kanalın son 30 video medyanı` hesapla. ≥1,5× olan ve son
   30–90 günde yayınlananlar önceliklidir. Yeni videolarda (≤7 gün) oran düşük görünür; not düş.
   Gerekirse 12+ ay önceki olağanüstü örnekleri (≥3×) ekle.
4. **Seçim.** Konuyla ilgili en az 20 video seç; yalnızca yüksek oranlıları değil 3–4 düşük oranlıyı
   da al (neyin işlemediğini görmek için).
5. **Görselleri indir ve bak.** `scripts/thumbs.py fetch <proje>/references/img -- <id...>` sonra
   `thumbs.py sheet` ile etiketli kontakt tabakası üret ve **Read ile aç**. İndirilemeyen görsel
   "incelenmedi" olarak işaretlenir; başlıktan tahmin yürütülmez.
6. **Kayıt.** `references/references.json`: id, kanal, başlık, izlenme, yayın yaşı, kanal medyanı,
   oran, video linki, thumbnail linki. CTR alanı yoktur; public veride bulunmaz.
7. **Türkiye taraması.** Aynı konuda 5–10 Türk kanal thumbnail'ine bak (Orkun Işıtmak, Enes Batur,
   Reynmen, Barış Özcan dışı eğlence kanalları, Röportaj Adam, Danla Bilic, Alper Rende vb. konuya göre).
   Amaç ayrışma: onların sahiplendiği düzeni tekrar etme.

## Öncelikli referans: Ibai (@IbaiLlanos) — kullanıcının özellikle beğendiği kanal
Her görevde Ibai'nin son videolarına bak. 2026-12-04'te 30 thumbnail incelendi
(`assets/global-references/ibai/ibai_sheet.jpg`, kanal ~17,5 Mn abone, son videolar 3–12 Mn):
- **Tek net fikir, az öğe:** çoğu karede 1–3 büyük özne; küçük figür dizilimi olsa bile düzenli ve numaralı.
- **Olgun, doğal palet:** nötr/koyu zeminler, gerçekçi cilt tonu, tek vurgu rengi; neon ve şeker
  renkleri yok. Burak'ın "teenage olmayan" renk isteği için ölçü budur.
- **Arayüz benzeri kanıt öğeleri:** "MIENTE" yalan makinesi ekranı, "37% COMPATIBLE" çubuğu,
  "1.760€ / persona", konum etiketi. Yazı küçük bir nesnenin/ekranın parçası.
- **Sade tipografi:** temiz beyaz/siyah sans-serif, 1–3 kelime veya yalnızca rakam ("1€ → 10€" + ok).
- **İfade:** abartısız; şüphe, düşünme, ciddi bakış. Açık ağız şok nadir.
- **Tahmin formatları** (Adivina el Futbolista / Chef / Impostor): iki yanda sunucu + konuk yüzü,
  ortada numaralı, yüzü gizli figürler ve sade başlık. Burak'ın "Hangisi gerçek" serisine doğrudan emsal.
- Dikkat: Ibai'nin tanınırlığı izlenmeyi tek başına taşır; oranları thumbnail kanıtı sayma.

## Başlangıç kanal havuzu (handle)
Yarışma/challenge: IbaiLlanos, MrBeast, Sidemen, MoreSidemen, BetaSquad, AMPEXCLUSIVE, StokesTwins, BenAzelart,
BrentRivera, dudeperfect, airrack, ryan (Ryan Trahan), rug (FaZe Rug), ludwig, NikoOmilana (handle
doğrulanmalı), JesseJamesWest, NickDiGiovanni, YesTheory, OrkunIsitmak.
Dating/sosyal deney: jubilee, cut, BetaSquad ("6 X vs 1 secret Y"), AMPEXCLUSIVE, nectar, Sidemen
(Tinder in Real Life), 20vs1 formatları, The Button.
2026-12-04 taramasında 404 dönenler: `NikoOmilana`, `Michelle-Khare` (handle'ları yeniden bul).

## Analiz çerçevesi (her referans için 1–2 satır)
- **Curiosity gap:** hangi soru açık bırakılmış? Cevap görselde mi, videoda mı?
- **Emotional trigger:** şok, kıskançlık, iğrenme, hayranlık, adaletsizlik, korku, aidiyet.
- **Visual hierarchy:** göz ilk nereye, sonra nereye gidiyor? Kaç odak var?
- **Contrast:** renk (sıcak/soğuk), değer (aydınlık/karanlık), ölçek (dev/minik), durum (zengin/fakir).
- **Composition & subject placement:** yüz boyutu (kare yüksekliğinin kaçta kaçı), bölünme, eğim.
- **Facial expression:** hangi ifade, gerçek mi abartılı mı.
- **Storytelling:** öncesi/sonrası, sebep/sonuç, tehdit/kurban, seçim.
- **Mobile readability:** 160 px'te hâlâ okunuyor mu? Yazı kaç kelime?
- **Title–thumbnail synergy:** başlık görseli tekrar mı ediyor, tamamlıyor mu?
- **Kanala uyarlama:** bu mekanizma Burak'ın videosundaki hangi gerçek öğeyle kurulabilir?

Ardından referansları **mekanizmaya göre grupla** (ör. "tek kişi iki dünya", "fiyat etiketi çifti",
"gizli kişi + ok", "POV") ve hangi grubun oranı tutarlı yüksek, yaz. Tek örnekten kural çıkarma.

## Kalıcı gözlemler (2026-12-04 taraması, 21 kanal, 25 görsel incelendi)
- Ucuz–pahalı türünde baskın düzen: aynı kişi iki kez veya tek kişi ortada + iki fiyat etiketi
  (Nick DiGiovanni, Beta Squad, Sidemen, Orkun). Yazı yalnızca rakam.
- "X kişi vs 1 gizli Y" türünde: koyu zemin, sıra hâlinde gözü bantlı figürler, sağda tek büyük
  gülen/işaret eden yüz, 2–3 kelimelik soru (Beta Squad 6 Asians: kanal medyanının 2,0 katı).
- En yüksek oranlılar çoğu zaman **yazısız tek sahne**: Ryan Trahan (yatak + su kaydırağı, 7,1×;
  "DO NOT open door", 3,0×), Jesse James West (iki grup karşı karşıya, 3,0×).
- Fiyat etiketleri gerçek nesne gibi (kâğıt, altın etiket) işlenmiş; düz yazı katmanı az.
