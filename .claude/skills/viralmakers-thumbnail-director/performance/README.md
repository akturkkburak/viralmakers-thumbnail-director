# Performans kayıtları

Burada yalnızca **kullanıcının verdiği gerçek YouTube Analytics verisi** tutulur. Public sayfadan
okunan izlenmeler `assets/channel-thumbnails/` içindedir ve Analytics sayılmaz.

## Kayıt
Her video için `performance/videos.csv` dosyasına bir satır (şablon: `videos.template.csv`).
A/B (Test & Compare) sonuçları `performance/ab-tests.csv` içine.
Kullanıcı ekran görüntüsü verirse: oku, değerleri CSV'ye yaz, emin olmadığın hücreyi boş bırak ve sor.

## Analiz yöntemi
1. **Karşılaştırma tabanı:** videoyu kanal ortalamasıyla değil, aynı formatın son 5–10 videosuyla
   ve aynı yaş penceresinde (ilk 24 saat, ilk 7 gün) karşılaştır.
2. **CTR'yi gösterimle birlikte oku:** gösterim arttıkça (özellikle Göz at/Önerilen) CTR doğal olarak
   düşer. Aynı trafik kaynağı içinde karşılaştır: Göz at, Önerilen, Arama, Bildirim/Abonelik ayrı ayrı.
3. **Thumbnail etkisini ayır:** başlık, konu popülerliği, konuk, yayın günü/saati, sezon, önceki
   videonun performansı da değişkendir. Her videonun satırına bunları not et.
4. **İzlenme süresi:** yüksek CTR + düşük ortalama izlenme süresi = vaat ile içerik uyumsuzluğu
   (yanıltıcı thumbnail). İkisini birlikte değerlendir.
5. **Yeni izleyici:** hedef geniş kitle olduğu için yeni izleyici oranını ve abone olmayan izlenme
   payını ayrıca izle.
6. **A/B sonuçları:** YouTube kazananı izlenme süresi payına göre belirler; "sonuçsuz" çıkan testi
   kazanan gibi yorumlama. Hangi mekanizmanın (katalog adıyla) kazandığını yaz.
7. **Genelleme eşiği:** aynı yönde ≥3 bağımsız video/test olmadan `creative-learnings.md` içinde
   kural adayına taşıma. Tek başarılı videoyu "tesadüf olabilir" notuyla hipotez olarak yaz.

## İzlenecek metrikler
Impressions · CTR · trafik kaynağı dağılımı · ilk 24 saat ve ilk 7 gün izlenme · watch time ·
average view duration · new viewers · A/B test sonucu · watch time share.
