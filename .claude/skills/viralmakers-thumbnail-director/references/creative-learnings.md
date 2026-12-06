# Creative learnings (canlı)

Her projeden sonra güncelle. Üç kanıt düzeyi: **[Analytics]** gerçek YouTube verisi ·
**[Kullanıcı]** Burak'ın onay/ret gerekçesi · **[Gözlem]** public veri veya görsel inceleme.
Tek videodan kural çıkarma; aynı örüntü ≥3 kez görülünce "kural adayı"na taşı.

## Kullanıcı tercihleri [Kullanıcı]
- (2026-12-04, geri bildirim) **Karşılaştırma (compare/vs) videolarında iki taraf da tek görselde
  görünmeli.** Tek ucu vurgulayan konsept ana aday olamaz.
- (2026-12-04) **Videonun amacına sadakat:** çarpıcı ama videonun asıl derdi olmayan bir detayı
  (ör. hesap tutarı) merkeze koyma. Brief'te "bu videonun amacı ne?" netleşmeden üretme.
- (2026-12-04) **Videoda Burak'la birlikte olan kişi (ör. Tuana ile date) thumbnail'de de olmalı.**
  Kimlerin videoda olduğu brief'te yoksa üretimden önce sor.
- (2026-12-04) **Yüz birebir benzemeli.** Fotoğraf gönderilmemişse kendin araştır: YouTube video
  kareleri (bkz. assets/photos/README.md) ve diğer public görseller.
- (2026-12-04) **Renk:** aşırı doygun, "teenage" hisli palet istenmiyor; daha olgun, premium ton.
- (2026-12-04) Baş–vücut oranı doğal olmalı; gereksiz kostüm (durumla ilgisiz takım elbise) istenmiyor.
- (2026-12-04) **Ibai (@IbaiLlanos) çok beğenilen referans kanal.**
- (kurulum brief'i, 2026-12-04):
- Burak her thumbnail'de ana karakterlerden biri.
- Hedef: mevcut abone değil, Türkiye'de geniş kitle; 1 saniyede anlaşılma.
- Yapay zekâ görünümü istenmiyor (plastik cilt, bozuk yüz, yapay mimik, anlamsız obje, aşırı HDR).
- Premium prodüksiyon hissi. Yanıltıcı sahne yok.
- Geçmiş tasarımlar sorgulanmadan tekrar edilmeyecek.
- Teslimde önce görseller, rapor ayrı dosyada.

- (2026-12-05, sef-vs-anne) **Karşılaştırmanın tarafları (şef, anne) yüzleriyle ekranda görünmeli.** El/sırt/simge nesne
  ile temsil yetmedi. Fotoğrafı olmayan taraf için kullanıcı jenerik karakter istedi: "profesyonel şef" ve
  "tipik Türk annesi". (Yorumum: videodaki kişinin kendisi değil, rolü temsil eden kurgusal yüz kabul.)

## Onaylananlar
- **2026-12-05 · sef-vs-anne tur 1 · genel** [Kullanıcı] "Genel olarak beğendim" (iki kaşık, jüri masası, iki tabak, palet).
  Tek itiraz: şef ve anne görünmüyor.

- **2026-12-04 · TEST 750tl-vs-50000tl · "Tek masa, iki dünya"** [Kullanıcı] En beğenilen. Gerekçe:
  ucuz ve pahalı date tek görselde doğrudan görünüyor. İtiraz: renk skalası "çok teenage"; daha
  olgun/premium palet istendi. Yüz benzemiyordu, Tuana yoktu.

- **2026-12-04 · TEST tur 2 · renk skalası** [Kullanıcı] "Kesinlikle yakaladın": nötr gri gün ışığı
  + koyu amber, sade beyaz rakam, sticker/etiket yok. **Varsayılan palet yönü budur.**
- **2026-12-04 · TEST tur 2 · "Kadeh tokuşturma" (çift yan yana, dikiş aralarından)** [Kullanıcı]
  Genel olarak beğenildi; yüzler "biraz benzemiş, daha iyi olabilir".

- **2026-12-05 · sef-vs-anne tur 2** [Kullanıcı] "1 ve 2 iyi": (1) Burak ortada, şef ve anne iki yandan kaşık uzatıyor;
  (2) jüri masada, şef ve anne arkada. İstek: yüzler daha aydınlık + yazılı alternatifler. (Yorumum: yüzlerde
  varsayılan olarak daha parlak, önden dolgu ışığı kullan.)

- **2026-12-05 · sef-vs-anne tur 4** [Kullanıcı] RED: "Havva ve Alper asla benzemiyor." (Yorumum: model ikisini de
  zayıflatıp "güzelleştirmişti"; gerçek yüz şekli ve yapıları korunmalı. Konuklar için önce kendi kanallarından net,
  önden kareler topla; kişi başına ayrı geçiş yap; istemde fiziksel tarif yerine "referanstaki ile aynı, güzelleştirme,
  zayıflatma, abartma" de. Ayrıntılı tarif karikatüre kaçıyor.)

- **2026-12-05 · sef-vs-anne tur 5** [Kullanıcı] Havva "mutlaka daha önce kullandığı gözlüklerden biriyle"; Burak
  "üstüm sadece siyah tişört", "beni mutlaka gözlüklü yap"; "Burak ve Tuana yüzleri hiç benzememiş" → kanallarından
  araştır. (Yorumum: Burak için varsayılan kıyafet düz siyah tişört + siyah kalın çerçeveli gözlük; her kişi için
  yüzü kendi kanalındaki gerçek karelerden al, YouTube kapakları rötuşlu olduğu için referans olarak kullanma.)

- **2026-12-05 · sef-vs-anne tur 6** [Kullanıcı] "her şey iyi" (yüzler, gözlükler, siyah tişört onaylandı) ama "soluk gibi
  görünüyor, biraz daha canlı olsun". (Yorumum: model çıktıları varsayılan olarak soluk kalıyor; teslimden önce her
  kapağa canlı renk işlemi uygula - scripts/text_variants_example.py içindeki grade().)

- **2026-12-05 · sef-vs-anne tur 7** [Kullanıcı] RED: doygunluk ~+%28 / kontrast +%10 "çok fazla canlı". Ham çıktı ise
  "soluk". (Yorumum: hedef orta nokta - doygunluk ~+%10-15, kontrast ~+%5; grade() varsayılanları buna çekildi.)

- **2026-12-05 · sef-vs-anne tur 8** [Kullanıcı] ONAY: orta seviye renk ("bunlar süper": doygunluk ~+%13, kontrast +%5).
  RED: "HANGİSİ ANNENİN?" yazısı - videonun amacı hangisinin daha iyi olduğunu bulmak. (Yorumum: kapak yazısı
  videonun gerçek sorusunu sormalı; varsayımla farklı bir soru üretme, emin değilsen önce sor.)

- **2026-12-05 · sef-vs-anne tur 9** [Kullanıcı] ONAY: "ŞEF Mİ? ANNE Mİ?" yazısı "çok iyi" (diğer seçenekler: "HANGİSİ DAHA İYİ?",
  "KAZANAN KİM?"). (Yorumum: önceki turlarda başlığı tekrar ettiği için bunu geri plana atmıştım; kullanıcı kısa, iki
  tarafı adlandıran ikilem yazısını tercih ediyor - başlık tekrarı kaygısını bu kanalda fazla büyütme.)

- **2026-12-05 · sef-vs-anne tur 9** [Kullanıcı] RED (ikinci kez): "Havva ve Tuana benzemiyor" - tur 6 yüzleri. (Yorumum:
  sorun "glam/rötuşlu" görünüm ve yapay ciddi ifadeydi: Tuana fazla bronz ve kontürlü, Havva fazla pürüzsüz. Kişinin
  videolardaki gündelik hali ve kendi doğal gülümsemesi benzerliği taşıyor; ifadeyi konsepte göre zorlamak yerine
  referanstaki karakteristik ifadeyi kullan.)

## Reddedilenler
- **2026-12-04 · TEST tur 2 · Burak ortada + iki yanda iki Tuana** [Kullanıcı] "Saçma durmuş."
  Aynı kişiyi bir karede iki kez gösterme.
- **2026-12-04 · TEST tur 2 · İki panel** [Kullanıcı] Ağız/ifade bozuk çıktı. Geniş dişli gülüşler
  üretimde bozulmaya yatkın; kapalı ağız veya hafif gülüş daha güvenli.
- **2026-12-04 · "Hesap şoku" (50.000 TL fiş)** [Kullanıcı] Elendi: videonun amacı hesabın
  50.000 TL gelmesini vurgulamak değil. Not: "konsept olarak thumbnail iyi" dedi → mekanizma
  (sonuç şoku + kanıt nesnesi) uygun videoda yeniden denenebilir.
- **2026-12-04 · "Date POV" (smokinle dönercide)** [Kullanıcı] Elendi: (1) takım elbise beğenilmedi,
  (2) yalnızca ucuz tarafı gösteriyor; karşılaştırma videosunda iki uç da tek görselde olmalı,
  (3) baş–vücut oranı bozuk.
- **2026-12-04 · Üç görselin tamamı — yüz** [Kullanıcı] "Hiçbirinde birebir bana benzemiyor."
  Thumbnail kırpması referans olarak yetersiz kaldı.

## Kural adayları (≥3 kanıt)
(henüz yok)

## Hipotezler (test edilecek)
- [Gözlem, 2026-12-05] Yemek karşılaştırma türünde (33 görsel) tek fikir + ≤2 kelimelik etiket işliyor (Pubity 1,9–2,5×); 3 panel / 4 etiketli düzenler düşük (Pubity 0,36×, kanalın kendi yemek videosu 0,61×).
- [Kullanıcı, 2026-12-05] Fotoğrafı olmayan tarafı el/kol, sırt veya simge nesneyle temsil etmek okunuyor ama kullanıcı yetersiz buldu: taraflar yüzleriyle görünmeli.
- [Gözlem] Kişisel bahis içeren "hangisi gerçek" bölümleri seri medyanının 2–4 katı izlenmiş
  (kız arkadaşım 5,9 Mn, gerçek Burak 4,8 Mn, Tuana'nın kardeşi 3,6 Mn). Thumbnail'de bahsi
  kişiselleştirmek (Burak'ın kendi riski) denenmeli.
- [Gözlem] Üç panelli "HANGİSİ GERÇEK X?" şablonu son 8 ayda 0,5–1,7 Mn bandında; tek sahneli
  hikâye kareleri (saklambaç 2,8 Mn) ayrışıyor olabilir. n küçük, format etkisi ayrıştırılamıyor.
- [Gözlem] Global ucuz–pahalı örneklerinde yazı yalnızca rakam; soru cümlesi yok.
- [Gözlem] Test projesinde "sonuç şoku" (fiş) ve "tek kişi iki dünya" kurguları 160 px'te okunaklı.
  Gerçek performans verisi yok.

## Proje günlüğü
| Tarih | Proje | Teslim edilen | Kullanıcı kararı | Yayınlanan | Sonuç verisi |
|---|---|---|---|---|---|
| 2026-12-04 | TEST 750tl-vs-50000tl-date (kurulum testi) | 3 final | Tur 1: K1 beğenildi (renk + yüz + Tuana revizyonu istendi); K2, K3 elendi. Tur 2 revizyon üretildi | — | — |
| 2026-12-05 | sef-vs-anne | 3 final + 1 yedek (solo iki kaşık, jüri masası, solo iki tabak) | Tur 1 genel olarak beğenildi; şef ve anne yüzleriyle istendi → tur 2 | — | — |

- **2026-12-06 · sef-vs-anne · test sonucu** [Kullanıcı, rakamsız] "ŞEF Mİ? ANNE Mİ?" solo (Burak ortada, iki yandan kaşık) ve
  jüri masası kapakları testte düşük tıklama aldı. Rakam/karşılaştırma tabanı verilmedi; Analytics kaydı sayılmaz.
  (Yorumum, hipotez: kullanıcının beğendiği sakin, poz verilmiş, 6 yüzlü stüdyo karesi ile tıklanan kare aynı şey olmayabilir;
  gerilim/olay ve büyük yüz-büyük yemek dene. Tek test, genelleme yapma.) → tur 11: yüzleşme, baskı anı, minik tabak/dev tencere, göz bağı.

- **2026-12-06 · sef-vs-anne tur 11** [Kullanıcı] ONAY: K2 "Baskı anı" (Burak yakın plan, lokma öncesi; şef ve anne omuz üstünden bakıyor) "çok çok beğendim".
  İtiraz: şef ve anne "çizgi film karakteri gibi". RED: K1 yüzleşme "çocukça"; K3 minik tabak/dev tencere "konsepti anlatmıyor".
  K4 göz bağı "çok güzel ama bizim kanalda işlemedi" (kanal deneyimi, rakamsız). (Yorumum: abartılı kaş çatma/pörtlek göz gibi
  teatral ifadeler çocukça ve çizgi film hissi veriyor; gerilimi yakın kadraj ve bakış yönüyle kur, yan karakterlerde sakin, inandırıcı ifade kullan.)

- **2026-12-06 · sef-vs-anne tur 12** [Kullanıcı] K2 doğal hali için "çok turuncu". (Yorumum: koyu/sıcak mutfak arka planlı karelerde model sıcak döküm
  veriyor; üretim isteminde "neutral white balance, not orange" yaz ve teslimden önce beyaz dengesini kontrol et.)
