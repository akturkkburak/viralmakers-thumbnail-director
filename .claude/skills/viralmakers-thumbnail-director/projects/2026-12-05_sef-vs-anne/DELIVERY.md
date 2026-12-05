# ŞEF VS ANNE: KİM DAHA İYİ YEMEK YAPIYOR? — Thumbnail teslimi

Tarih: 2026-12-05 · Brief: 1 anne ve 1 şef aynı yemekleri yapıyor; jüri (Burak, Tuana İrem, Havva,
Alper) kimin yaptığını bilmeden tadıp hangisinin daha iyi olduğunu söylüyor. Zorunlu: yalnız Burak'lı
en az bir versiyon + jürili versiyonlar.

**Varsayımlar (doğrulanmadı):** yemek türü (köfte + pilav yer tutucu) · şef ve annenin görünümü
(yüzleri üretilmedi; beyaz ceket / hırka / kareli önlük simge) · jürinin farklı tabakları seçmesi ·
tadımda göz bağı yok · mekân.

## Seçimler
| # | Dosya | Konsept | Mekanizma | Model(ler) | Puan |
|---|---|---|---|---|---|
| Ana (solo) | final/01_MAIN_solo_iki-kasik.jpg | İki kaşık: şefin ve annenin eli aynı köfteyi Burak'a uzatıyor | İkili çatışma / ikilem | gpt_image_2_6 → nano_banana_pro | 83 |
| A/B 1 (jürili) | final/02_AB_juri-masasi.jpg | Jüri masası: iki özdeş tabak, Tuana ve Havva farklı tabağı gösteriyor | Gizli kimlik + bölünmüş jüri | gpt_image_2_6 → nano_banana_pro ×2 | 82 |
| A/B 2 (solo) | final/03_AB_solo_iki-tabak.jpg | İki tabak, iki "?": şapka vs önlük | Gizli kimlik | gpt_image_2_6 → nano_banana_pro | 81 |
| Yedek (jürili) | final/04_ALT_jurinin-gozunden.jpg | Sırtı dönük şef ve anne arasında jüri | Karar anı | gpt_image_2_6 → nano_banana_pro | 73 (zayıf) |

## Stratejik açıklama
- **Ana — İki kaşık.** Tek fikir, 3 odak; 160 px'te en net okunan ve feed testinde doygun rakipler
  arasında sakinliğiyle ayrışan görsel. İki taraf da karede (kullanıcı kuralı), yüz yok ama roller belli.
- **A/B 1 — Jüri masası.** Dört jüri de var; "aynı yemek, iki tabak" ve jürinin anlaşamaması tek
  bakışta. Yazısız olduğu için başlığı tekrar etmiyor.
- **A/B 2 — İki tabak.** Kör tadımı en doğrudan anlatan solo seçenek; ifade en güçlü burada.
- **Yedek — Jürinin gözünden.** En sinematik olan; ama yüzler küçük, feed'de koyu kalıyor ve "kimin
  yaptığını bilmeden" fikriyle çelişebilir. 80 altı: nihai aday olarak önerilmiyor.

## Puan dökümü
| Ölçüt (max) | Ana | A/B 1 | A/B 2 | Yedek | Gerekçe özeti |
|---|---|---|---|---|---|
| Curiosity gap (20) | 16 | 17 | 16 | 15 | Cevap hiçbirinde yok; A/B 1'de jüri ayrışması ek soru |
| Instant clarity (20) | 19 | 17 | 16 | 13 | Ana etiketli ve simetrik; yedekte roller sırttan okunuyor |
| Mass audience appeal (15) | 14 | 14 | 14 | 13 | Anne yemeği + şef evrensel |
| Emotional impact (10) | 7 | 8 | 7 | 7 | Ana'da ifade sakin; daha belirgin şüphe iyi olurdu |
| Hierarchy & mobile (10) | 9 | 7 | 8 | 6 | Jürili karelerde 4 yüz küçülüyor |
| Face & identity (10) | 8 | 7 | 8 | 7 | Gerçek video kareleriyle karşılaştırıldı; Tuana en zayıf, cilt hafif pürüzsüz |
| Title synergy (10) | 6 | 9 | 9 | 8 | Ana'daki "ŞEF/ANNE" başlığı tekrar ediyor |
| Originality (5) | 4 | 3 | 3 | 4 | A/B'ler türün "iki tabak" diline yakın |
| **Toplam** | **83** | **82** | **81** | **73** | |

Puanlar tasarım değerlendirmesidir, CTR tahmini değildir.

## Başlık alternatifleri
1. ŞEF VS. ANNE! KİM DAHA İYİ YEMEK YAPIYOR?? (seri dili)
2. 1 ŞEF VS. 1 ANNE: AYNI YEMEK, 4 JÜRİ
3. HANGİSİ ANNE YEMEĞİ?? (BİLMEDEN TATTIK)
4. ANNE YEMEĞİ PROFESYONEL ŞEFİ GEÇER Mİ?
5. ANNE Mİ ŞEF Mİ? (≤40 karakter)

Eşleşme: Ana görsel (üstünde ŞEF/ANNE yazıyor) 3 ve 4 ile; A/B 1 ve A/B 2 (yazısız) 1, 2 veya 5 ile.

## Diğer üretilen tasarımlar (generations/)
| Dosya | Model | Durum |
|---|---|---|
| A1/A2/B1/C1 `_gpt26.jpg` | gpt_image_2_6 | Tur 1: kurgu 4/4 doğru, Burak ~10 yaş büyük → yüz revizyonu |
| B1_juri-masasi_r2_nbpro.jpg | nano_banana_pro | Tuana başı geride ve yaşlı, Burak ifadesiz → tur 3 |

## Global referanslar
`references/reference_sheet.jpg` · `references/references.json` (33 video; izlenme, kanal medyanına oran)

## Bilinen zayıflıklar ve açık noktalar
- Yemek yer tutucu; gerçek yemek söylenince tabaklar/kaşıklar bölgesel düzenlemeyle değişir.
- Tuana'nın yüzü (A/B 1) referanstan biraz olgun; Havva gerçek karelerde çoğu zaman gözlüklü, burada gözlüksüz.
- Şef ve annenin fotoğrafı yok; gelirse GMM tarzı "iki köşede iki yüz" veya yüzlü jüri sahnesi üretilebilir.
- Göz bağlı tadım (K5) ve sonuç şoku (K6) doğrulanmadığı için üretilmedi.
- QC: `qc/board_final.jpg`, `qc/feed_mock_*.jpg`, `qc/face_compare_r2.jpg`.

## Geri bildirim (kullanıcı)
Onaylanan: · Reddedilen: · Gerekçe:
