# Kalite kontrol

## Zorunlu adımlar (atlanamaz)
1. Görseli indir ve Read ile **tam boy** aç.
2. `scripts/qc_preview.py board qc/board_<tur>.jpg <görseller>` → 960 / 320×180 / 160×90 yan yana; aç.
3. `scripts/qc_preview.py feed qc/feed_mock.jpg <aday> references/img` → adayı rakip thumbnail'lerin
   arasında gör; aç. Kaybolan aday revize edilir.
4. Yüz karşılaştırması: referans fotoğraf(lar) ile üretilen yüzü yan yana kırpıp aç (`qc/face_compare.jpg`).
5. Yazıyı harf harf oku (özellikle İ/ı, Ş, Ğ, Ü, Ö, Ç ve rakam ayırıcıları: "50.000 TL").
6. Puanla, `DELIVERY.md` içine yaz.

## Otomatik ret (puana bakılmaz)
- Burak yüzü gerçek kişiye benzemiyor veya iki karede birbirinden farklı kişi gibi.
- Fotoğrafı olmayan gerçek bir kişinin yüzü üretilmiş.
- Videoda olmayan olay/rakam/kişi.
- Anatomik hata (parmak, göz, diş), eriyen nesne, anlamsız yazı, istenmeyen marka/logo.
- Plastik cilt, aşırı HDR/hale, bariz "AI" dokusu.
- Yazı hatalı ya da 320 px'te okunmuyor.
- 160 px'te ana fikir anlaşılmıyor.

## 100 puanlık rubrik

| Ölçüt | Puan | 0–düşük | Tam puan |
|---|---|---|---|
| Curiosity gap | 20 | Her şey görselde bitmiş ya da hiçbir soru yok | Tek, net, cevabı videoda olan soru |
| Instant clarity | 20 | 1 sn'de konu anlaşılmıyor | Kanalı tanımayan biri 160 px'te konuyu söyler |
| Mass audience appeal | 15 | İç şaka, niş, yalnız aboneye hitap | Para/aşk/aile/yemek/statü gibi evrensel bahis |
| Emotional impact | 10 | Nötr ya da klişe açık ağız | İnandırıcı, konuya özgü güçlü duygu |
| Visual hierarchy & mobile readability | 10 | >3 odak, küçük figürler, düşük kontrast | 1 ana + 1–2 destek odak, net değer kontrastı |
| Face & identity accuracy | 10 | Benzemiyor (aynı zamanda otomatik ret) | Gerçek fotoğrafla yan yana ayırt edilemez |
| Title–thumbnail synergy | 10 | Başlığı kelimesi kelimesine tekrar | Başlıkta olmayan bilgiyi verir, birlikte tamamlanır |
| Originality | 5 | Kanal şablonu ya da referansın kopyası | Kanal ve tür için yeni bir görsel fikir |

Kurallar:
- Bu puan **tasarım değerlendirmesidir, CTR tahmini değildir.** Teslimde bunu belirt.
- Kendi işine cömert davranma: her ölçüt için bir cümle gerekçe yaz; kusuru yazmadan tam puan verme.
- Yüz doğruluğu gerçek fotoğrafla doğrulanamıyorsa (yalnızca thumbnail kırpması varsa) bu ölçüt
  en fazla 7/10 alır ve teslimde açıkça söylenir.
- <80 veya otomatik ret → revize et (bkz. higgsfield-guide "Revizyon akışı"). 3 turdan sonra hâlâ
  <80 ise "teslim edilmedi / zayıf" olarak işaretle, nihai gibi sunma.

## Teslim öncesi kontrol listesi
- [ ] 1920×1080 JPEG, <2 MB (YouTube sınırı)
- [ ] Sağ alt köşe (süre rozeti) ve alt kenar (ilerleme çubuğu) kritik öğe içermiyor
- [ ] Yazı ≤3–4 kelime, başlığı tekrar etmiyor, hatasız
- [ ] Yüzler referansla karşılaştırıldı
- [ ] 320×180 ve 160×90 gerçekten açılıp bakıldı
- [ ] Feed testinde ayrışıyor
- [ ] Videodaki gerçek içerikle tutarlı (varsayımlar listelendi)
