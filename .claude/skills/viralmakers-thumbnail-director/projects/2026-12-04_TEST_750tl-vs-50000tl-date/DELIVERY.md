# TEST — "750TL VS. 50.000TL DATE'E ÇIKMAK!" thumbnail teslimi

Tarih: 2026-12-04 · **Bu bir kurulum testidir.** Yayınlanmış video (12 gün önce, 1,1 Mn izlenme)
için alternatif thumbnail tasarlandı; amaç skill'in her aşamasının çalıştığını doğrulamak.

**Varsayımlar (doğrulanmadı, video izlenmedi):** içerik yalnızca başlıktan ve mevcut thumbnail'den
okundu: ucuz tarafta döner + ayran, pahalı tarafta fine-dining biftek, iki bütçe 750 TL ve 50.000 TL.
"50.000 TL'lik hesap fişi" ve "smokinle dönerci" sahnelerinin videoda birebir karşılığı olduğu
doğrulanmadı; gerçek görevde kullanıcıya sorulur.
**Yüz referansı:** gerçek fotoğraf yok; kanalın kendi thumbnail'inden kırpılan tek kare kullanıldı
(`assets/photos/burak/thumbcrop_ExRhFyz8yIs.jpg`). Mevcut thumbnail'deki kadının fotoğrafı/onayı
olmadığı için hiçbir tasarımda konuk yüzü üretilmedi.

## Seçimler
| # | Dosya | Konsept | Mekanizma | Model(ler) | Puan |
|---|---|---|---|---|---|
| Ana | `final/01_MAIN_hesap-soku.jpg` | Hesap şoku: Burak upuzun fişi kameraya uzatıyor, kırmızı daire içinde 50.000 TL | Sonuç şoku + kanıt nesnesi | gpt_image_2_6 (high) → seedream_5_5 yüz revizyonu | 84 |
| A/B 1 | `final/02_AB_tek-masa-iki-dunya.jpg` | Tek masa, iki dünya: yarısı kapüşonlu/dönerci, yarısı smokinli/fine-dining | Tek kişi iki dünya | gpt_image_2_6 (high) → seedream_5_5 | 80 |
| A/B 2 | `final/03_AB_date-pov.jpg` | Date'in gözünden: smokinli Burak dönercide dürüm uzatıyor, mum + ayran kabında gül | POV | gpt_image_2_6 (high) → seedream_5_5 → nano_banana_pro | 80 |

## Stratejik açıklama
- **Ana — Hesap şoku.** Başlık zaten "750 TL vs 50.000 TL" diyor; görsel bunu tekrar etmek yerine
  en uç ucu ve tepkiyi gösteriyor: "50.000 TL'ye ne yendi?" sorusu açık kalıyor. Rakam 160 px'te okunuyor.
- **A/B 1 — Tek masa, iki dünya.** Karşılaştırmayı tek karede, başlıksız da anlaşılır biçimde veriyor.
  En net olan bu; ama Orkun Işıtmak ve Nick DiGiovanni'nin sahiplendiği düzene en yakın olan da bu.
- **A/B 2 — POV.** Kanalın güçlü olduğu ilişki/dating eksenini kullanıyor; izleyiciyi date'in yerine
  koyuyor ve komik bir uyumsuzluk (smokin + dürüm) kuruyor. Fiyat karşılaştırması yalnızca tek rakamla var.

## Puan dökümü
| Ölçüt (max) | Ana | A/B 1 | A/B 2 | Gerekçe özeti |
|---|---|---|---|---|
| Curiosity gap (20) | 17 | 14 | 15 | Ana: "ne yendi?" açık. A/B1 her şeyi gösteriyor. A/B2: "date ne dedi?" |
| Instant clarity (20) | 17 | 19 | 16 | A/B1 başlıksız en net; A/B2'de "vs" yok |
| Mass audience appeal (15) | 13 | 13 | 13 | Para + yemek + date evrensel |
| Emotional impact (10) | 9 | 6 | 8 | A/B1'de ifade nötr-kararsız |
| Hierarchy & mobile (10) | 9 | 9 | 8 | A/B2 ön plandaki eller küçükte belirsiz |
| Face & identity (10) | 7 | 7 | 7 | Gerçek fotoğrafla doğrulanamadı → tavan 7 |
| Title synergy (10) | 8 | 9 | 8 | |
| Originality (5) | 4 | 3 | 5 | A/B1 türün standart düzeni |
| **Toplam** | **84** | **80** | **80** | |

Puanlar tasarım değerlendirmesidir, CTR tahmini değildir.

## Başlık alternatifleri
1. 750TL VS. 50.000TL DATE'E ÇIKMAK! (mevcut)
2. 50.000 TL'LİK DATE'E DEĞER Mİ?
3. DATE'İME 750 TL Mİ 50.000 TL Mİ HARCADIM?
4. EN UCUZ VS. EN PAHALI DATE (HANGİSİNİ SEÇTİ?)
5. 750 TL'LİK DATE vs 50.000 TL'LİK DATE

Eşleşme: Ana görsel 1 ve 5 ile (görselde 750 yok, başlık tamamlıyor); A/B 1 görseli 2 ve 4 ile;
A/B 2 görseli 3 ile.

## Diğer üretilen tasarımlar (`generations/`)
| Dosya | Model | Durum |
|---|---|---|
| A_gpt26.jpg | gpt_image_2_6 | Tur 1; yüz yaşlı → revize edildi |
| A_nbpro.jpg | nano_banana_pro | **Ret:** iki ayrı adam (kolaj), konsept kaçtı |
| B_gpt26.jpg | gpt_image_2_6 | Tur 1; yüz sert/yaşlı → revize edildi |
| B_nbpro.jpg | nano_banana_pro | Elendi: çapraz fiş, rakam küçükte zor okunuyor |
| B_gpt26_r2_gpt26.jpg | gpt_image_2_6 (edit) | Elendi: yüz düzelmedi |
| C_gpt26.jpg | gpt_image_2_6 | Tur 1; eller bozuk → revize edildi |
| C_nbpro.jpg | nano_banana_pro | **Ret:** parmak karmaşası |
| C_gpt26_r2_seedream55.jpg | seedream_5_5 (edit) | Eller düzeldi; cilt pürüzsüz, gözlük inceldi → tur 3 |

## QC kanıtı
`qc/board_round1_{A,B,C}.jpg`, `qc/board_round2*.jpg`, `qc/board_round3_C.jpg`, `qc/board_FINAL.jpg`
(960 / 320×180 / 160×90), `qc/face_compare.jpg`, `qc/feed_mock_MAIN.jpg`.

## Global referanslar
`references/reference_sheet.jpg` (25 görsel, hepsi açılıp incelendi) · `references/references.json`.

## Bilinen zayıflıklar
- Yüz benzerliği yalnızca thumbnail kırpmasına göre değerlendirildi. Gerçek fotoğraf gelmeden
  hiçbiri "yüz onaylı" sayılmaz.
- Seedream revizyonu cildi biraz pürüzsüzleştirdi (Ana ve A/B 1'de hafif).
- A/B 2'de kap üzerinde jenerik "Ayran" yazısı var (marka değil); istenirse silinir.
- Ana görselde 750 TL ucu görünmüyor; başlık olmadan "karşılaştırma" okunmuyor.

## Geri bildirim (kullanıcı)
Onaylanan: · Reddedilen: · Gerekçe:

---
# TUR 2 — kullanıcı geri bildirimi sonrası (2026-12-04)

**Geri bildirim:** yüzler benzemiyor · Tuana olmalı (date onunla) · "Hesap şoku" elendi (videonun
amacı tutarı vurgulamak değil) · "Tek masa iki dünya" en beğenilen, renkler "teenage" · POV elendi
(takım elbise, yalnız ucuz taraf, baş–vücut oranı).

**Yapılanlar**
- Yüz referansı: YouTube'un gerçek video kareleri bulundu (`assets/photos/burak/frame_*`,
  `assets/photos/guests/tuana-irem/frame_*`; ikisi doğrudan bu date videosundan).
- Ibai kanalı incelendi (30 thumbnail) ve palet/tipografi yönü oradan alındı: nötr-koyu ton,
  sade beyaz rakam, sticker/etiket yok.
- Videonun gerçek karelerinden doğrulanan: ikisi de gündelik kıyafetli (deri ceket, ekose gömlek),
  ekranda "KALAN ₺687" bütçe sayacı var. Lüks taraftaki smokin/gece elbisesi hâlâ varsayım.

| Dosya | Kurgu | Model | Durum |
|---|---|---|---|
| `final/01_MAIN_v2_tek-masa-iki-dunya_burak-tuana.jpg` | Burak ortada ikiye bölünmüş; solda gündelik Tuana + ayran, sağda şık Tuana + şarap | gpt_image_2_6 high → nano_banana_pro yüz revizyonu (4 referans) | **Öneri** |
| `final/02_ALT_v2_kadeh-tokusturma_…jpg` | Çift yan yana; dikiş aralarından geçiyor; ayran–şarap tokuşturma | gpt_image_2_6 high | Kurgu alternatifi; yüz revizyonu yapılmadı |
| `final/03_ALT_v2_iki-panel_…jpg` | İki panel: dönercide gülen çift / lüks restoranda resmi çift | gpt_image_2_6 high | Kurgu alternatifi; yüz revizyonu yapılmadı |
| `generations/round4/D_r2_seedream55.jpg` | 01'in seedream yüz revizyonu | seedream_5_5 | **Ret:** kapüşonlu+smokini referanstaki ekose gömleğe çevirdi |

**01 puanı (tasarım değerlendirmesi, CTR tahmini değil):** merak 15 · netlik 19 · kitle 14 · duygu 7 ·
hiyerarşi/mobil 8 · yüz 8 (gerçek karelerle karşılaştırıldı; `qc/face_compare_round5.jpg`) ·
başlık uyumu 9 · özgünlük 3 = **83**.
Zayıflıklar: üç yüz + iki rakam ile odak sayısı sınırda; Tuana'nın iki kez görünmesi "ikiz" gibi
okunabilir; solda Tuana'nın gülüşü referanstan biraz geniş; Burak'ın yanağında birkaç ben kaldı.

---
# TUR 3 (2026-12-04)
Geri bildirim: renk skalası onaylandı · iki Tuana'lı kurgu elendi · "kadeh tokuşturma" beğenildi,
yüz daha iyi olmalı · iki panelde ağız bozuk.
Yapılan: kadeh tokuşturma karesine `nano_banana_pro` edit ile yüz düzeltme (4 gerçek kare referansı),
iki ifade varyantı; bardaktaki "Ayran" yazısı silindi.
- `final/01_MAIN_v3_kadeh-tokusturma_gulus.jpg` — açık gülüş (öneri)
- `final/02_ALT_v3_kadeh-tokusturma_kapali-gulus.jpg` — kapalı ağız, daha dik baş
Kanıt: `qc/board_round6.jpg`, `qc/face_compare_round6.jpg`.
Bilinen kusur: gözlük çerçevesi düzenlemede inceldi/alt kenarı açıldı (kalın asetat olmalı).
