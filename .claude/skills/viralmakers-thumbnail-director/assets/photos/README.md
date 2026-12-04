# Referans fotoğraflar

Öncelik sırası (yüksekten düşüğe):
1. `real_*.jpg` — kullanıcının gönderdiği gerçek, yüksek çözünürlüklü fotoğraflar.
2. `frame_<videoId>_maxresN.jpg` — YouTube'un otomatik video kareleri (rötuşsuz gerçek yüz).
   Kaynak: `https://i.ytimg.com/vi/<videoId>/maxres1.jpg` (…2, …3; 1280×720). Her videoda 3 kare
   vardır; vlog ve yakın çekimli videolar en iyi sonucu verir. Aynı URL `media_import_url` ile
   Higgsfield'a doğrudan aktarılabilir. Yeni konuk için önce o kişinin kendi kanalındaki videoların
   karelerine bak.
3. `thumbcrop_*.jpg` — yayınlanmış thumbnail kırpmaları (rötuşlu; yalnızca gözlük/saç stili için).

- `burak/` — Burak Aktürk. Güncel thumbnail görünümü: kalın siyah çerçeveli gözlük, kısa dik saç.
  Gerçek karelerde çoğunlukla gözlüksüz; gözlüklü stil için thumbcrop + kare birlikte verilir.
- `guests/tuana-irem/` — Tuana İrem (nişanlısı; kullanıcı 2026-12-04'te thumbnail'lerde yer almasını istedi).
- `guests/<ad-soyad>/` — diğer konuklar. Ne fotoğraf ne video karesi bulunamayan kişi üretilmez.
