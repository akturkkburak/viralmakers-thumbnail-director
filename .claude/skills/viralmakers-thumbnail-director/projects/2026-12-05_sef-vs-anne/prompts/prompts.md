# Promptlar — ŞEF VS ANNE (2026-12-05)

Ayarlar: 16:9, 2k, `use_unlim:false`. Kurgu: `gpt_image_2_6` quality=high. Yüz düzeltme: `nano_banana_pro` (edit).

## Referans media id'leri (Higgsfield, `media_import_url` ile YouTube video karelerinden)
| Kişi | Kaynak kare | media_id |
|---|---|---|
| Burak | -SHe6x4j6MQ/maxres1 | e44623fe-2d79-4420-b7ce-10b16ede62b1 |
| Burak (gözlüklü) | RxUauJMJXv4/maxres3 | 18180c45-7139-48ba-96e5-9076737bbf85 |
| Tuana | ExRhFyz8yIs/maxres2 | 632dbee0-b907-474e-bc75-4659a87a4d6d |
| Tuana | dRsDZEZstlk/maxres1 | a9858d27-4a50-4cb4-8d86-049a597d1e2a |
| Havva | D-4vkUOFuQ4/maxres1 (@havvahf) | aa3f1e27-7629-429b-8964-014f0b891a6a |
| Alper | prPIJ1ps3zk/maxres1 (@havvahf) | 6d9d2708-938e-4785-85a8-1a1c3aff3d29 |
| Alper (sol) + Havva (sağ) | l8DipSB1cXk/maxres1 (@havvahf) | 8e0001c4-c7a1-45db-b11d-e99eddf69521 |

## Tur 1 — kurgu (gpt_image_2_6 high 2k)
Ortak bloklar: IDENTITY (referans numaralarıyla kişi tarifi, "do not beautify/age") · STYLE (fotogerçekçi,
doğal cilt, olgun nötr palet, "one single continuous photograph, not a collage", 160 px okunurluk).

- **A1 İki kaşık (solo)** · iş `df65d082-f1de-4ddd-ab77-c5add69a5f5f` · ref: Burak×2
  Art direction: Burak tam ortada göğüs üstü; soldan beyaz şef ceketi kollu el çelik kaşıkla, sağdan
  bordo hırka + çiçekli manşet + ince bilezikli anne eli tahta kaşıkla aynı köfteyi ağzına uzatıyor.
  Kapalı ağız, yana kayan şüpheli bakış. Nötr gri fon, solda çelik sağda ahşap. Yazı: sol üst "ŞEF",
  sağ üst "ANNE", sade beyaz sans-serif.
- **A2 İki tabak (solo)** · iş `3fda5c05-bd16-4c43-904b-a860e34eff49` · ref: Burak×2
  Koyu taş masa, önde iki özdeş köfte–pilav tabağı, sol tabağın arkasında şef şapkası, sağda kareli
  önlük + tahta kaşık, tabak önlerinde "?" kartları. Burak çatalla, çiğnerken sağ tabağa şüpheli bakıyor.
- **B1 Jüri masası** · iş `a62f058c-9c92-4290-a2db-c078eef70908` · ref: 7 kare
  Soldan sağa Alper, Havva, Burak (hafif önde), Tuana; beyaz masa, önde iki özdeş tabak, solda şef
  şapkası, sağda kareli önlük. Tuana bir tabağı, Havva diğerini gösteriyor; hepsi kapalı ağız. Yazı yok.
- **C1 Jürinin gözünden** · iş `2c95f22e-f2fc-4ffa-a25b-891f6359fb92` · ref: 7 kare
  Omuz üstü: solda sırtı dönük şef (şapka + beyaz ceket), sağda sırtı dönük anne (topuz, kareli önlük,
  hırka); ortada koyu masada dört jüri, Burak merkezde çatalla. Koyu stüdyo mutfağı. Yazı yok.

Tam İngilizce promptlar Higgsfield iş kayıtlarında (yukarıdaki iş id'leri) durur.

## Tur 2 — yüz düzeltme (nano_banana_pro 2k edit; medias = [tur-1 işi, ilgili yüz kareleri])
Kalıp: "Edit image 1. Keep composition, hands, objects, text, background, lighting exactly unchanged.
Only change the face(s) so each is exactly the real person in image N… younger 27-year-old face…
thick black acetate glasses with a THICK frame… keep mouths closed… natural skin texture, no smoothing."
- A1 → `28269558-6750-4112-9ce8-bb2c96d856df`
- A2 → `dd583882-841e-4a31-bfa2-d66953369fee`
- B1 → `60f0a395-444f-47aa-9d95-6376f5c5515f` (+ Burak'ın ön kolundaki dövme silindi)
- C1 → `bbc8aa5a-f868-4566-af9d-cfb12a673132`

## Tur 3 — B1 bölgesel (nano_banana_pro; medias = [B1 tur-2, Tuana×2])
Tuana: yüz referansa yaklaştır, baş dik, kapalı ağız yarım gülüş. Burak: şüpheli/çiğneyen ifade.
→ `34d92263-70be-446b-8caa-234f10c8899f`

Maliyet: 4×2 + 4×2 + 2 ≈ 18 kredi.

## Tur 4 — şef ve anne yüzleriyle (kullanıcı isteği, 2026-12-05)
Şef ve anne **kurgusal jenerik karakter** (gerçek kişilere dayanmıyor): şef ~45, kırlaşmış kısa saç, kısa sakal,
beyaz kep + kruvaze ceket; anne ~55, yuvarlak sıcak yüz, ensede topuz, bordo hırka + çiçekli bluz + kırmızı kareli önlük.
Kurgu `gpt_image_2_6` high 2k → yüz `nano_banana_pro` 2k (şef/anne "exactly unchanged").
- **D1 Üç yüz, iki kaşık (solo)**: Burak ortada, solda şef çelik kaşıkla, sağda anne tahta kaşıkla aynı köfteyi uzatıyor; ikisi birbirine rekabetle bakıyor. Yazı yok. `5079aae8-a55d-4b2d-969a-19d1779332fa` → `af531d98-9a6e-4dd6-8b5e-422b762d3700`
- **D2 Karar anı (solo)**: Burak iki özdeş tabağın başında çiğniyor; arkasında bir yanda anne (tahta kaşık), diğer yanda şef (kollar bağlı). `231c3e03-256d-4827-b294-e101827de9cd` → `f3a1b99f-08e7-413f-8bb5-eded08aa54b5`
- **E1 Jüri masası + arkada şef ve anne**: ön sıra Alper, Havva, Burak, Tuana ve iki özdeş tabak; arkada ayakta şef ve anne. `700751c3-5fd9-485d-a6d8-7704d785a4d8` → `8eb1e0ff-1c30-413e-a4ad-5c897f2f6729` (dövme silindi, cam renksizleştirildi)
- **E2 Yüzleşme**: önde solda şef, sağda anne aynı tabağı uzatıyor; ortada dört jüri. `3abd6dfa-ec11-49d2-8e25-a433965029af` → `2c072ee5-a346-441b-8496-89c5170b6fa8`
Maliyet: 16 kredi (proje toplamı ≈ 34).

## Tur 4 — Havva & Alper yüz yenileme (nano_banana_pro 2k edit)
Referans sayfaları (media_upload): Havva `77396332-fd1c-4da5-995e-47bf77e4881d`, Alper `d35141bc-62d9-42aa-a898-b1601f6d61c8`.
- Geçiş 1 (ikisi birden, medias = [E1 r2, Alper sayfası, Havva sayfası]): `717f76f5-dc26-418f-9a37-6fa5e0fc3823`, `c2e2c7e0-dad2-4c21-adf5-cf587470adef` (seçilen: Alper iyi, Havva yaşlı).
- Geçiş 2 (yalnız Havva; "25 years old, youthful smooth skin, soft closed-lip smile, no forehead lines"): `9c1b5838-bf44-4e15-a24f-2de56d6325e8` (seçilen), `3e5a0159-8c5b-402b-a968-8316a4c9fe12`.

## Tur 5 — Havva & Alper, YouTube kareleriyle (nano_banana_pro 2k edit, kişi başına ayrı geçiş)
Referanslar (media_import_url, i.ytimg.com): Havva `52e0f92a-0b8a-4853-83fc-8228c3119dd9` (XV4lmjYMxp4/1), `0759752e-55f3-4e49-923e-2e945ad7e45b` (D-4vkUOFuQ4/1), `25690ef2-ed82-4311-ab5f-519304eef04c` (gD0520USyjo/3); Alper `46fb7d29-7263-410e-9b43-b3fd7e4611e4` (prPIJ1ps3zk/1), `ca40b440-cb4d-46d2-af1c-776cf925477c` (gD0520USyjo/2).
- Alper deneme 1 (ayrıntılı fiziksel tarif): `e1bb2796…`, `c64cc52b…` → karikatür (dev saç, yoğun sakal). RED.
- Alper deneme 2 ("identity-accurate portrait, same … as references, do not stylize/beautify/exaggerate"): `90d499a3-df46-4193-84b3-e43853fb0dcb` (seçilen), `b1c8d9a5…`.
- Havva (taban = 90d499a3, aynı kalıp + "do not slim her face"): `915a94db-8fa7-4d17-867e-ae82c806c448` (seçilen), `d62ac70f…`.

## Tur 6 — dört jüri, temiz orijinalden tek geçiş + yerel birleştirme (nano_banana_pro 2k)
Referanslar: Burak `84dfbab4-27c6-4fb2-89b8-2a5de91aa3fb` (jHd2d5T6tQs/2, gözlük), `8cbb2027-f430-4c2a-a6a0-520960ed0605` (jHd2d5T6tQs/1), `1b30b00c-d7a6-45de-b35d-1f4a512c52d0` (swcmc1eCipA/2); Tuana `9b76f223-1731-4eef-a77b-5a1be29dea67` (_EP2BNT-mQs/3), `448a385b-d01f-4c6b-8a6b-dc8f3c72c131` (xQOcDGN9LkU/1), `5b1ec30f-05fe-4ee2-93ee-54f32ab6ffd4` (ExRhFyz8yIs/3); Havva gözlük `8e6c2603-22af-4097-9ba7-0360fc251141` (3mFap15zrho/1).
Hepsi taban = E1 r2 (`8eb1e0ff…`): Alper `90d499a3…`; Burak+siyah tişört `4da917dd-6e8d-4765-9e12-43282bd7e12b`; Tuana `35a01973-4087-4fa6-9198-d04812bf58d4`; Havva+gözlük `a2abce79-9b7e-4f83-aed6-5ac390ae9a66`.
Solo (taban D1 `af531d98…`): `3387f8b1-6147-4f3b-a40d-8d19cc1af32e` (seçilen), `5a64e267…` (cam fazla kırmızı, RED).
Zincirleme denemeler (d86eb0d3 → 87869123 → 50b1cd73) kalite bozulması nedeniyle kullanılmadı.

## Tur 10 — Havva & Tuana, farklı referanslar (taban = E1 r2, tek geçiş, count 3)
Tuana ref: `1d49df59-fbc2-4132-a1ca-11999a94bd5b` (swcmc1eCipA/3), `87494585-7ebf-45c2-a9d0-661941eb06d1` (xQOcDGN9LkU/3), `dcfa2c46-bdc5-419c-a60a-cef18c423cf9` (A5f00TL23ow/3), `36a64a31-e7e7-4711-8984-17775e87bc32` (Sw_k95d2J4I/1) → seçilen `5ab05919-91d2-456d-b1fe-5fd34b84b96e`.
Havva ref: `b856d5bc-64d7-477a-89b7-b3072b87f305` (3mFap15zrho/2), `e6890b85-17df-4f82-a890-869f85b653b2` (HoVeK9BN0EM/1), `100b3816-408e-4017-921a-47b4a6dfaab6` (JDJkwu127vo/3), `f87cd1f1-5d63-49ec-832b-3685e5a02f86` (2rEgs_vqK4U/3) + IG sayfası → seçilen `b74205cb-8949-4246-8f93-2fd6dc44b838`.
Kalıp farkı: "exactly as she looks in those everyday video frames … natural everyday look, no glam retouching, not more tanned than in the photos … her own natural friendly smile from the photos".

## Tur 11 — düşük tıklama sonrası yeni konseptler (2026-12-06)
Üretim: gpt_image_2_6 high 2k, referans = solo taban `3387f8b1…` (şef/anne karakter sürekliliği) + Burak `84dfbab4…`, `18180c45…`.
Yüz geçişi: nano_banana_pro 2k, tek geçiş.
| Konsept | Mekanizma | Üretim işi | Yüz geçişi (seçilen) |
|---|---|---|---|
| K1 Yüzleşme (şef–anne burun buruna, Burak arada) | İkili çatışma | `cd2cb3e5-cad6-4e2e-b2ad-0c13049702ff` | `606d83eb-d354-4f47-bd1b-30e71acbe6ff` |
| K2 Baskı anı (lokma öncesi yakın plan) | Duygu yakın planı / an öncesi | `f430dad0-ccc7-495a-bf9b-7028f00281ae` | `93ad2ce5-dd74-46f4-a29d-7344d1650d43` (ilk geçiş `3b4bddaa…` RED: şefi değiştirdi, anne yerine referanstaki genç kadını koydu) |
| K3 Minik tabak / dev tencere | Kontrast çifti + ölçek | `0bf0d2b2-02c8-476a-85ed-d823e75a7fff` | `8b4a4931-02a3-450b-9484-42ca7ef5ed26` |
| K4 Göz bağlı tadım | Kör tadım simgesi | `ad0ae514-f4a7-4d18-a41b-6715b38a07e7` | `032a347d-1610-4753-83ad-eab81374007b` (ilk geçiş `0aedd530…`: saç düzleşti) |
Çıktılar: `final/tur11/`, QC: `qc/tur11_board.jpg`. Renk: grade() onaylı denge; yazı yerelde.

## Tur 12 — K2 şef/anne doğallaştırma (2026-12-06)
Taban `93ad2ce5…`, nano_banana_pro 2k, count 3, yalnız yan karakterler ("real ordinary people, candid documentary photograph, subtle believable expressions, no theatrical grimaces").
Seçilen `1e8d5679-747e-4329-b076-65baa37ff267`; `a032baa3…` kadrajı kaydırdı, `f92cb479…` şefi başka birine çevirdi. Çıktı: `final/tur12/`.

## Tur 13 — K2 renk düzeltme + 3 yeni konsept (2026-12-06)
K2 renk: yerel beyaz dengesi (R×0,955, B×1,075) + sıcak tonlarda doygunluk −%14, ardından grade(sat=1.08). Çıktı `final/tur13/K2_baski-ani_renk-duzeltilmis.jpg`.
Yeni üretimler (gpt_image_2_6 high 2k, ref = K2 doğal `1e8d5679…` + Burak 2 kare; "candid, no caricature, neutral white balance"), yüz geçişi nano_banana_pro "minimal local edit":
| Konsept | Mekanizma | Üretim | Yüz geçişi |
|---|---|---|---|
| K5 Hakem (iki bileği tutuyor, kazanan açıklanmadan) | An öncesi | `66de80ca-71ad-4bd8-b1de-4c54c86c0b69` | `f9674053-92a7-417c-b985-b0ef2e4365da` |
| K6 İki dünya (bölünmüş mutfak + ikiye bölünmüş tabak) | Tek kişi iki dünya | `8eda6533-51aa-4b67-aca6-212d64a2d566` | `af6080a3-678d-4f88-9722-83e0754b5219` (yüzden geçen beyaz çizgi de silindi) |
| K7 Karar tabağı (iki aynı tabak, birini öne itiyor) | Kör tadım kararı | `b227838a-a030-4540-8e8f-b3fb9c034b3c` | `0a21f57a-c695-4b01-bfb7-0a8f340afc62` |
