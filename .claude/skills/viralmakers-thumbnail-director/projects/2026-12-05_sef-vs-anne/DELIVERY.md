# ŞEF VS ANNE: KİM DAHA İYİ YEMEK YAPIYOR? — Thumbnail teslimi

Tarih: 2026-12-05 · Brief: 1 anne ve 1 şef aynı yemekleri yapıyor; jüri (Burak, Tuana İrem, Havva,
Alper) kimin yaptığını bilmeden tadıp hangisinin daha iyi olduğunu söylüyor. Zorunlu: yalnız Burak'lı
en az bir versiyon + jürili versiyonlar. **Tur 2 isteği:** şef ve anne de ekranda görünsün; şef
profesyonel şef, anne tipik Türk annesi.

**Varsayımlar (doğrulanmadı):** yemek türü (köfte + pilav yer tutucu) · şef ve anne **kurgusal jenerik
karakterlerdir**, videodaki gerçek kişilere benzemez · jürinin farklı tabakları seçmesi · mekân.

## Güncel seçimler (tur 2)
| # | Dosya | Konsept | Mekanizma | Puan |
|---|---|---|---|---|
| Ana (solo) | final/01_MAIN_solo_sef-burak-anne.jpg | Burak ortada; şef ve anne iki yandan aynı köfteyi uzatıyor | İkili çatışma / ikilem | 88 |
| A/B 1 (jürili) | final/02_AB_juri-masasi_sef-anne.jpg | Jüri masada iki özdeş tabakla; arkada şef ve anne | Gizli kimlik + bölünmüş jüri | 83 |
| A/B 2 (jürili) | final/03_AB_juri_yuzlesme.jpg | Önde şef ve anne aynı tabağı uzatıyor, ortada jüri | Yüzleşme / karar anı | 82 |
| Yedek (solo) | final/04_ALT_solo_karar-ani.jpg | Burak iki tabağın başında, arkasında anne ve şef | Karar anı | 84 |

Modeller: gpt_image_2_6 (kurgu) → nano_banana_pro (Burak ve jüri yüzleri). Tur 1 finalleri: `final/tur1/`.

## Tur 3 (kullanıcı: "1 ve 2 iyi; yüzleri aydınlat; yazılı alternatifler") → `final/tur3/`
Yüzler bölgesel olarak aydınlatıldı (yerel işlem, yüzler yeniden üretilmedi → kimlik değişmedi). Yazılar Inter Display
Black ile sonradan eklendi (Türkçe karakter hatasız).
| Dosya | Yazı |
|---|---|
| 1A_solo_yazisiz / 2A_juri_yazisiz | yok |
| 1B / 2B `_etiket_SEF-ANNE` | "ŞEF" ve "ANNE" koyu etiket |
| 1C / 2C `_HANGISI-ANNENIN` | "HANGİSİ ANNENİN?" |
| 1D / 2D `_SEF-MI-ANNE-MI` | "ŞEF Mİ? ANNE Mİ?" |
Öneri: "HANGİSİ ANNENİN?" — başlığı tekrar etmiyor, kör tadımı anlatıyor. Varsayım: jüri videoda hangi yemeğin
anneye ait olduğunu da tahmin ediyor.

## Tur 4 (kullanıcı Havva ve Alper için Instagram referansları iletti) → `final/tur4/`
Jüri kapağında yalnızca Alper ve Havva'nın yüzleri yeni referanslarla yeniden işlendi (nano_banana_pro, 2 geçiş);
diğer dört kişi ve kompozisyon aynı. Aydınlatma ve yazı varyantları (2A–2D) aynı yöntemle yeniden üretildi.
Referanslar: `assets/photos/guests/havva-alper/ig_*.jpg`.

## Tur 5 (kullanıcı: "Havva ve Alper asla benzemiyor; profillerini incele") → `final/tur5/`
Instagram bu ortamdan erişilemedi (ağ engeli). @havvahf YouTube kanalındaki 19 video tarandı (kapak + 3 kare), en net
önden kareler seçildi (`assets/photos/guests/havva-alper/yt_*.jpg`). Kişi başına ayrı geçiş, ayrı referans görselleri.
Karşılaştırma: `qc/face_compare_alper_t5.jpg`, `qc/face_compare_havva_t5.jpg`. Tur 4 çıktıları geçersiz.

## Tur 6 (kullanıcı: Havva'ya kendi gözlüğü; Burak yalnız siyah tişört + gözlüklü; Burak ve Tuana yüzleri yeniden) → `final/tur6/`
@akturkkburak (12 video) ve @ttuanaireem (4 video) kareleri tarandı. Zincirleme düzenleme görüntüyü bozduğu için
(aşırı keskinlik, pembe hale) her kişi temiz orijinalden TEK geçişte üretildi ve fark maskeleriyle yerelde birleştirildi
(`scripts/composite_people_example.py`). Solo kapakta da Burak yeniden işlendi. Karşılaştırma: `qc/face_compare_t6.jpg`
(üst sıra gerçek kare, alt sıra kapak). Bilinen: Burak'ın sağ kolundaki gerçek dövme kapakta yok; Tuana biraz
"rötuşlu" görünüyor; solo kapakta gözlük camı renksiz.

## Tur 7 (kullanıcı: "her şey iyi; soluk görünüyor, biraz daha canlı olsun") → `final/tur7/`
Yerel renk işlemi (yeniden üretim yok): kontrast +%10, doygunluk ~+%28, soluk renkleri daha çok artıran "vibrance".
Önce/sonra: `qc/grade_before_after_t7.jpg`. Güncel teslim klasörü budur.

## Tur 8 (kullanıcı: "çok fazla canlı oldu; renk dengesini yakala") → `final/tur8/`
Orta seviye renk işlemi: kontrast +%5, doygunluk ~+%13, hafif vibrance. Üçlü karşılaştırma (tur6 / tur8 / tur7):
`qc/grade_compare_t8.jpg`. Güncel teslim klasörü budur.

## Tur 9 (kullanıcı: tur 8 renkleri "süper"; "hangisi annenin yazmasın, amaç hangisinin iyi olduğunu bulmak") → `final/tur9/`
"HANGİSİ ANNENİN?" kaldırıldı (videonun sorusu kimin yemeği olduğu değil, hangisinin daha iyi olduğu).
Yazılar: A yazısız · B "ŞEF"/"ANNE" etiket · C "HANGİSİ DAHA İYİ?" · D "ŞEF Mİ? ANNE Mİ?" · E "KAZANAN KİM?".
Renk: tur 8 dengesi. Güncel teslim klasörü budur.

## SEÇİLEN (kullanıcı onayı: "şef mi anne mi çok iyi") → `final/SECILEN/`
`1D_solo_SEF-MI-ANNE-MI.jpg` ve `2D_juri_SEF-MI-ANNE-MI.jpg` (yazısız yedekleri de klasörde).

## Tur 10 (kullanıcı: "Havva ve Tuana benzemiyor; başka referanslarla bir kez daha, başka hiçbir şeye dokunma") → `final/tur10/`
Yalnız Havva ve Tuana farklı karelerle temiz orijinalden yeniden üretildi, birleştirildi. Piksel farkı kontrolü:
Alper, Burak, şef, anne bölgeleri tur 9 ile aynı (ortalama fark ≈ 0). Solo kapak değişmedi. İfadeler artık
referanslardaki doğal gülümseme. Karşılaştırma: `qc/face_compare_tuana_t10.jpg`, `qc/face_compare_havva_t10.jpg`.
`final/SECILEN/` içindeki jüri dosyaları güncellendi.

## Puan dökümü
| Ölçüt (max) | Ana | A/B 1 | A/B 2 | Yedek | Gerekçe özeti |
|---|---|---|---|---|---|
| Curiosity gap (20) | 16 | 17 | 16 | 16 | Cevap yok; A/B 1'de jüri ayrışması ek soru |
| Instant clarity (20) | 18 | 17 | 16 | 17 | Kep ve önlük 160 px'te okunuyor; yazı gerekmiyor |
| Mass audience appeal (15) | 15 | 15 | 15 | 15 | Anne + şef yüzleriyle bahis kişiselleşti |
| Emotional impact (10) | 9 | 8 | 8 | 8 | Ana'da üçlü bakış oyunu en canlı |
| Hierarchy & mobile (10) | 9 | 7 | 7 | 8 | Jürili karelerde 6 yüz var |
| Face & identity (10) | 8 | 7 | 7 | 8 | Gerçek karelerle karşılaştırıldı; Tuana ve E2'de Alper en zayıf |
| Title synergy (10) | 9 | 9 | 9 | 9 | Yazısız; başlığı tekrar etmiyor |
| Originality (5) | 4 | 3 | 4 | 3 | |
| **Toplam** | **88** | **83** | **82** | **84** | |

Puanlar tasarım değerlendirmesidir, CTR tahmini değildir.

## Başlık alternatifleri
1. ŞEF VS. ANNE! KİM DAHA İYİ YEMEK YAPIYOR?? (seri dili)
2. 1 ŞEF VS. 1 ANNE: AYNI YEMEK, 4 JÜRİ
3. HANGİSİ ANNE YEMEĞİ?? (BİLMEDEN TATTIK)
4. ANNE YEMEĞİ PROFESYONEL ŞEFİ GEÇER Mİ?
5. ANNE Mİ ŞEF Mİ? (≤40 karakter)
Dört görsel de yazısız; hepsi her başlıkla eşleşir. Jürili görseller için 2 numara en uygun.

## Bilinen zayıflıklar ve açık noktalar
- Şef ve anne kurgusal; videoyu izleyen kişi thumbnail'deki yüzleri videoda bulamaz. Gerçek fotoğraf/kare
  gelirse yüzler değiştirilir.
- "Tipik Türk annesi" başörtüsüz, topuzlu yorumlandı; başörtülü versiyon bölgesel düzenlemeyle yapılabilir.
- Yemek yer tutucu (köfte + pilav).
- Tuana'nın yüzü referanstan biraz olgun; Havva gerçek karelerde çoğu zaman gözlüklü, burada gözlüksüz.
- Solo görsellerde "kör tadım" görünmüyor: şef ve anne kendi yemeklerini açıkça sunuyor (metafor).
- QC: `qc/board_t2.jpg`, `qc/feed_mock_t2_main.jpg`.

## Tur 1 (şef ve anne yüzsüz) — arşiv
`final/tur1/`: iki kaşık (83), jüri masası (82), iki tabak (81), jürinin gözünden (73). Kullanıcı: "genel
olarak beğendim, ama şef ve anne de ekranda olsun."

## Global referanslar
`references/reference_sheet.jpg` · `references/references.json` (33 video)

## Geri bildirim (kullanıcı)
Tur 1: genel beğeni; şef ve anne yüzleriyle istendi. Tur 2: bekleniyor.

## Tur 11 (2026-12-06) — test sonucu sonrası yeni konseptler
Kullanıcı bildirimi: "ŞEF Mİ? ANNE Mİ?" solo + jüri kapakları testte düşük tıklama aldı (rakam paylaşılmadı).
Yorumum (kanıt değil): iki kapak da poz verilmiş, sakin stüdyo kareleriydi; olay/gerilim yoktu, yemek küçüktü, jüri kapağında 6 küçük yüz vardı.
Yeni konseptler (`final/tur11/`): K1 Yüzleşme · K2 Baskı anı · K3 Minik tabak/dev tencere · K4 Göz bağlı tadım.
Açık noktalar: K4'te göz bağı videoda doğrulanmadı; K3'te sunum farkı (minik porsiyon/dev tencere) varsayım; yemek (köfte) yer tutucu;
şef ve anne kurgusal; jüri (Tuana, Havva, Alper) bu turda yok; Burak'ın sağ kol dövmesi yok. Tıklama tahmini yapılmadı.
