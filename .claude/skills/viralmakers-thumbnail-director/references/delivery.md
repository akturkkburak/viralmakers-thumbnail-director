# Teslim

## Proje klasörü
```
projects/YYYY-MM-DD_<slug>/
  DELIVERY.md              # kullanıcının okuyacağı tek sayfa (şablon: templates/DELIVERY.template.md)
  research-report.md       # araştırma + 7 soru + 6+ konsept (uzun; sohbete dökülmez)
  final/                   # 01_MAIN_*.jpg, 02_AB_*.jpg, 03_AB_*.jpg  (1920×1080, <2 MB)
  generations/             # üretilen tüm görseller, tur ve model adıyla (A_gpt26_r2_seedream55.jpg)
  prompts/prompts.md       # kullanılan tüm promptlar, modeller, ayarlar, media/job id'leri
  references/              # reference_sheet.jpg, references.json, img/
  qc/                      # board_*.jpg, feed_mock_*.jpg, face_compare.jpg
```

## Sohbetteki teslim sırası
1. **Görseller önce:** ana seçim + 2 A/B alternatifi (dosyaları gönder/göster).
2. Her biri için 1–2 cümle strateji ve toplam puan.
3. 5 başlık alternatifi; hangi başlık hangi görselle eşleşir.
4. Bilinmesi gerekenler: varsayımlar, zayıf noktalar, eksik referans fotoğraf, çalışmayan araç.
5. Dosya yolları: `DELIVERY.md`, `research-report.md`.
6. Tek soru: "Hangisini onaylıyorsun / neyi değiştireyim?" Cevabı `creative-learnings.md` içine işle.

Uzun araştırma anlatımıyla başlama. Puanların CTR tahmini olmadığını bir kez belirt.

## A/B testi önerisi
YouTube "Test & Compare" en fazla 3 thumbnail alır ve kazananı izlenme süresi payına göre seçer.
Üç görsel farklı mekanizmaları sınamalı; yalnızca renk farkı olan varyantları test etme. Test
sonucunu `performance/` içine kaydet.
