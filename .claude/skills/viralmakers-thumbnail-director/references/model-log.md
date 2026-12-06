# Model performans kaydı (canlı)

Her projeden sonra satır ekle. Yalnızca gerçekten üretilip açılarak incelenen sonuçlar yazılır.
Tek gözlem kural değildir; "n" büyüdükçe güven artar.

## Özet (güncel inanç)
- **Önerilen hat (n=2 proje turu):** `gpt_image_2_6` ile kurgu → `nano_banana_pro` edit ile yüz (gerçek kare referanslarıyla).
- **Referans türü belirleyici:** thumbnail kırpmasıyla yüz kullanıcı tarafından reddedildi; gerçek video kareleriyle belirgin iyileşme.
- **Sıfırdan kurgu:** `gpt_image_2_6` (high, 2k) → talimata ve yazıya en sadık (n=3/3 konsept doğru).
- **Yüz yakınlaştırma (edit):** `seedream_5_5` kompozisyonu korur (n=3/3), cildi hafif pürüzsüzleştirir;
  `nano_banana_pro` edit olarak kimliği ve cilt dokusunu daha iyi toparladı (n=1).
- **`nano_banana_pro` sıfırdan:** yüz daha genç/benzer ama kurgu talimatını kaçırabiliyor (n=1/3 hatalı).
- İş kayıtlarında `nano_banana_pro` istekleri model alanında `nano_banana_2` olarak görünüyor
  (2026-12-04). Hangi modelin gerçekten çalıştığı bu araçtan doğrulanamıyor; davranış buna göre okunmalı.

## Kayıtlar

| Tarih | Proje | Konsept türü | Model / ayar | Rol | Sonuç | Maliyet |
|---|---|---|---|---|---|---|
| 2026-12-04 | TEST 750tl-vs-50000tl | Tek kişi iki dünya (bölünmüş masa, 2 fiyat etiketi) | gpt_image_2_6 high 2k, 2 ref | üretim | Konsept birebir; "750 TL" / "50.000 TL" hatasız; kıyafet tam ortadan bölündü. Yüz ~5–10 yaş büyük | 2 |
| 2026-12-04 | aynı | aynı prompt | nano_banana_pro 2k, 2 ref | üretim | **Ret:** iki ayrı adam üretti (kolaj), "not a collage" talimatına rağmen. Yüzler daha genç | 2 |
| 2026-12-04 | aynı | Sonuç şoku (uzun fiş + rakam) | gpt_image_2_6 high 2k | üretim | Güçlü kadraj, rakam net, eller doğru. Yüz sert/yaşlı | 2 |
| 2026-12-04 | aynı | aynı prompt | nano_banana_pro 2k | üretim | Yüz referansa daha yakın; fiş çapraz, rakam 160 px'te zor okunuyor; kadraj daha durağan | 2 |
| 2026-12-04 | aynı | POV date (ön planda eller) | gpt_image_2_6 high 2k | üretim | Sahne doğru; ön plandaki eller kenetli ve bulanık; jenerik "Ayran" yazılı kap ekledi | 2 |
| 2026-12-04 | aynı | aynı prompt | nano_banana_pro 2k | üretim | Eller bozuk (parmak karmaşası); kap üzerinde marka benzeri yazı | 2 |
| 2026-12-04 | aynı | Yüz kimliği düzeltme (3 görsel) | seedream_5_5 2k, [iş, yüz ref] | edit | 3/3 kompozisyon ve yazılar korundu; yüz gençleşti ve referansa yaklaştı; cilt biraz pürüzsüz; C'de gözlük inceldi | 1,5 |
| 2026-12-04 | aynı | Yüz kimliği düzeltme | gpt_image_2_6 high 2k (edit) | edit | Kompozisyon korundu; yaş/sertlik büyük ölçüde aynı kaldı (seedream'den zayıf) | 2 |
| 2026-12-04 | aynı | Yüz + cilt dokusu + gözlük düzeltme | nano_banana_pro 2k (edit) | edit | Gözlük kalınlığı ve saç referansa döndü, cilt dokusu geri geldi, gerisi değişmedi | 2 |

| 2026-12-04 | TEST tur 2 | 3 yüzlü bölünmüş sahne (Burak + Tuana×2), 5 referans (gerçek video kareleri) | gpt_image_2_6 high 2k | üretim | 3/3 kurgu doğru, beyaz sade rakamlar hatasız, olgun palet talimatına uydu. Burak yine ~10 yaş büyük ve sert; Tuana daha yakın | 2 |
| 2026-12-04 | aynı | Çok kişili yüz düzeltme (1 erkek + 2 kadın) | nano_banana_pro 2k (edit), [iş + 3 gerçek kare] | edit | **En iyi sonuç:** kompozisyon/kıyafet/yazı korundu; Burak gençleşti, göz rengi ve yüz hatları gerçek kareye yaklaştı; Tuana iki yüzde de tutarlı | 2 |
| 2026-12-04 | aynı | aynı prompt | seedream_5_5 2k (edit), tam kare referanslar | edit | **Ret:** referans karedeki ekose gömleği sahneye taşıdı (kıyafet sızıntısı). Tam kare referansla seedream kullanma; yalnızca yüz kırpmasıyla kullan | 1,5 |
| 2026-12-04 | TEST tur 3 | 2 kişilik yüz düzeltme (çift), 2 ifade varyantı | nano_banana_pro 2k (edit), [iş + 4 gerçek kare] | edit | 2/2 kompozisyon ve yazı korundu, Burak belirgin gençleşti, bardaktaki yazı silindi. Yan etki: kalın gözlük çerçevesi inceldi; promptta çerçeveyi ayrıca sabitle | 2 |
| 2026-12-05 | sef-vs-anne | Solo + iki yandan giren eller, 2 kelime yazı ("ŞEF"/"ANNE") | gpt_image_2_6 high 2k, 2 ref | üretim | Kurgu birebir, eller 5 parmak, "Ş" hatasız. Burak yine ~10 yaş büyük | 2 |
| 2026-12-05 | aynı | 4 gerçek kişili jüri sahnesi (2 kurgu), 7 referans kare | gpt_image_2_6 high 2k | üretim | 2/2 dizilim ve jestler doğru; kimlikler kabaca tutuyor, Burak'a istenmeyen ön kol dövmesi ekledi | 2 |
| 2026-12-05 | aynı | 1 ve 4 kişilik yüz düzeltme | nano_banana_pro 2k (edit), [iş + gerçek kareler] | edit | 4/4 kompozisyon ve yazı korundu; Burak/Havva/Alper belirgin yaklaştı, gözlük kalın kaldı ("THICK frame" notu işe yaradı). Tuana en zayıf: yaşlı çıkıyor. Yan etki: ifadeler nötrleşiyor, 3. turda cilt biraz pürüzsüzleşti | 2 |
| 2026-12-05 | sef-vs-anne tur 4 | Gerçek kişi(ler) + 2 kurgusal karakter (şef, anne) tek karede; 3 ve 6 yüz | gpt_image_2_6 high 2k | üretim | 4/4 kurgu doğru, kurgusal karakterler iki üretim arasında bile tutarlı göründü. 1 karede yine ön kol dövmesi + renkli cam ekledi (promptta "no tattoos, clear lenses" yaz) | 2 |
| 2026-12-05 | aynı | Yalnız gerçek kişilerin yüzünü düzelt, kurgusal karakterlere dokunma | nano_banana_pro 2k (edit) | edit | 4/4 şef ve anne değişmedi; Burak ve jüri yaklaştı, ifadeler bu kez korundu | 2 |

Toplam test maliyeti (tur 2 dahil ~30 kredi; aşağıdaki ilk tur): ~20,5 kredi (11 görsel).

## Açık sorular / denenecekler
- Gerçek yüksek çözünürlüklü fotoğraflarla kimlik doğruluğu (şu an referanslar thumbnail kırpması).
- `flux_3_1_image` maske ile yüz bölgesi düzenleme.
- `ideogram_4_6` ile Türkçe karakterli kısa yazı.
- Soul karakter (5–20 gerçek fotoğraf) + `soul_2`/`soul_cinematic` ile kimlik tutarlılığı.
- İki gerçek kişili (Burak + konuk) karelerde kimlik karışması.

- 2026-12-05 · nano_banana_pro: kişi başına 3 karelik yatay referans sayfası (tek media) kimlik için yeterli çalıştı. Genç kadın yüzünde ilk geçiş yaşlandırdı; "25 years old, youthful smooth skin, no forehead lines/nasolabial folds" + ifadenin referanstaki doğal gülümsemeye çekilmesi düzeltti.

- 2026-12-05 · nano_banana_pro kimlik: uzun fiziksel tarif (kilo, sakal, saç) özellikleri abartıp karikatür üretti. "Copy his/her real head from the reference photos as an identity-accurate portrait; same X as references; do not stylize, beautify, slim or exaggerate" kalıbı + 3-4 ayrı net referans + kişi başına tek geçiş belirgin daha iyi benzerlik verdi.

- 2026-12-05 · nano_banana_pro: aynı görsel üzerinde 4-5 zincirleme edit belirgin bozulma yaratıyor (aşırı keskinlik, pembe hale). Çözüm: her değişikliği temiz orijinalden ayrı tek geçişte üret (paralel), sonra |geçiş − orijinal| fark maskesiyle yerelde birleştir (scripts/composite_people_example.py). Geçişler orijinalle piksel hizalı kalıyor.

- 2026-12-05 · nano_banana_pro kimlik: "everyday video frames / natural everyday look / no glam retouching / skin not more tanned than in the photos / her own natural smile from the photos" ifadeleri, model-görünümü kaymasını belirgin azalttı. Kapalı ağız + kaş kaldırma gibi zorlanmış ifadeler benzerliği düşürüyor. count 3 ile üretip karşılaştırmak işe yarıyor.

- 2026-12-06 · gpt_image_2_6: önceki onaylı kareyi (job_id) referans vermek kurgusal şef/anne karakterlerini 4 yeni sahnede tutarlı taşıdı; güçlü ifadeler (kaş çatma, yan bakış) bozulmadan çıktı.
- 2026-12-06 · nano_banana_pro yüz geçişi: 4 referanslı "completely replace the head" isteği yakın planlı 3 kişilik karede sahneyi yeniden kurdu ve referanstaki başka bir kişiyi kareye soktu. "Minimal local edit… change ONLY the face… references are only for his face; do not copy any other person" + yalnızca tek kişilik 2 referans ile düzeldi.
