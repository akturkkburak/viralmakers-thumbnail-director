# Higgsfield MCP üretim rehberi

Tüm görsel üretimi ve revizyon mevcut Higgsfield MCP (`mcp__Higgsfield__*`) ile yapılır. Bağlantıyı
yeniden kurma, değiştirme, başka görsel servisi ekleme. Araçlar "deferred" ise önce ToolSearch ile
şemalarını yükle: `generate_image`, `generate_image_batch`, `jobs_wait`, `estimate_image_cost`,
`models_explore`, `balance`, `media_upload`, `media_confirm`, `media_import_url`, `upscale_image`,
`outpaint_image`.

## Her görevin başında
1. `balance` → kredi ve plan. Kredi yetersizse önce en güçlü 3 görseli üret ve durumu söyle.
2. `models_explore {action:"list", type:"image"}` → model listesi değişmiş mi (30 günde bir yeterli;
   değişiklik varsa `model-log.md` başına not).
3. `references/model-log.md` → bu konsept türünde geçmişte ne işe yaradı.
Bir araç hata verirse uydurma: hatayı aynen raporla, o adımı "yapılamadı" olarak işaretle.

## Referans fotoğraf yükleme
- Yerel dosya: `media_upload {files:[{filename}]}` → dönen `upload_url`'e
  `curl -X PUT -H "Content-Type: image/jpeg" --data-binary @dosya '<upload_url>'` (HTTP 200) →
  `media_confirm {type:"image", media_id}`. İmzalı URL'yi hiçbir dosyaya kaydetme.
- Public https görsel: `media_import_url {url}` doğrudan `media_id` döndürür.
- Dönen `media_id` değerlerini proje `prompts/prompts.md` başına yaz (kimlik değil, yalnızca id).
- Yüz referansı kuralı: kişi başına 2–3 kaynak; en az biri önden, iyi ışıkta, **rötuşsuz**.
  Öncelik: `real_*` (kullanıcı fotoğrafı) > `frame_*` (video karesi) > `thumbcrop_*` (yalnızca stil).
  Thumbnail kırpması tek başına kimlik için yetersizdir (2026-12-04'te kullanıcı reddetti).
- Fotoğraf yoksa kendin bul: `https://i.ytimg.com/vi/<videoId>/maxres1.jpg` (…2, …3) gerçek video
  kareleridir; kişinin yakın çekim olduğu vlog/sohbet videolarını tara, kontakt tabakasında bak,
  en net 2–3 kareyi `media_import_url` ile içe aktar. Karede birden çok kişi varsa promptta
  hangisi olduğunu tarif et ("the man in the red plaid shirt in reference image 1").
- Bir önceki üretimi düzenlemek için `medias[].value` olarak o işin `job_id` değerini ver.
- Soul karakter eğitimi (`show_characters`/`soul_train_wizard`) tek kişilik kimlik için güçlü bir
  seçenektir ama 5–20 **gerçek** fotoğraf ve kullanıcının açık onayını gerektirir; kendiliğinden başlatma.

## Model seçimi (başlangıç tablosu; kanıt `model-log.md` içinde)

| İhtiyaç | İlk tercih | Neden / not |
|---|---|---|
| Karmaşık kurgu, tek karede çok talimat, yazı (rakam/etiket) | `gpt_image_2_6` quality=high, 2k | Prompta en sadık; yazı doğru; 16 referans. Yüzü yaşlandırma/sertleştirme eğilimi → ardından yüz revizyonu |
| Kompozisyon iyi, yalnızca yüz/el düzeltilecek | `seedream_5_5` 2k (edit) | Hedef dışını neredeyse hiç bozmuyor; cildi bir miktar pürüzsüzleştirir |
| Yüz benzerliği + doğal cilt dokusu düzeltmesi | `nano_banana_pro` 2k (edit) | Referansa en yakın genç/yumuşak yüz; kurguyu sıfırdan üretirken talimatı kaçırabilir |
| Maske ile kesin bölgesel düzenleme | `flux_3_1_image` (mask) / `nano_banana_2_1` (is_inpaint) | Siyah-beyaz maske gerekir; henüz denenmedi |
| Kadraj genişletme (16:9'a tamamlama) | `outpaint_image` | Prompt almaz |
| Çözünürlük artırma | `upscale_image` 4k | 2k üretim zaten 1920×1080 üstü; nadiren gerekir |
| Ağır tipografi, logo benzeri yazı | `ideogram_4_6` | Henüz denenmedi; Türkçe karakter gerektiğinde dene |

Değerlendirme ölçütleri (model-log'a yazarken bunları kullan): fotogerçekçilik, yüz kimliği,
karakter tutarlılığı, referansa sadakat, kompozisyon kontrolü, prompta uyum, yazı doğruluğu,
ışık/renk, düzenleme yeteneği, çıktı çözünürlüğü, maliyet. Bütün thumbnail'leri aynı modelle üretmek
zorunda değilsin; konsept başına seç.

## Parametreler
- `aspect_ratio: "16:9"`, `resolution: "2k"` (≈2688×1520 / 2752×1536; 1920×1080'e küçültülür).
- `gpt_image_2_6` için `quality: "high"`. Varsayılan `low` thumbnail için yetersizdir.
- Kredi ile üretimde `use_unlim: false` ver (aksi halde sunucu soru döndürüp üretmeyebilir).
- Birden çok farklı prompt: `generate_image_batch` (≤12) → `jobs_wait` (15 sn'lik turlar) →
  sonuç URL'lerini `curl` ile proje `generations/` klasörüne indir.
- Maliyet: önce `estimate_image_cost`. 2026-12-04'te 2k tek görsel: gpt_image_2_6 high = 2 kredi,
  nano_banana_pro = 2, seedream_5_5 = 1,5.
- Sonuç dosyaları `d8j0ntlcm91z4.cloudfront.net` üzerinden gelir. İndirme 403 verirse ortamın ağ
  izin listesinde bu host yoktur: kullanıcıya söyle (bulut ortamında izin eklenmesi gerekir),
  görseli görmeden QC yapılmış sayma.

## Prompt iskeleti
Önce Türkçe art direction notu (1 paragraf), sonra İngilizce prompt. Üç blok:

```
IDENTITY: The man is the exact real person shown in reference image 1 [and 2]. Preserve his identity
precisely: face shape, forehead, ears, nose, lips, jawline, short dark-brown spiky textured hair,
thick black acetate rectangular glasses. Do not beautify or change his age (late twenties).
[Guest: the woman is the exact person in reference image 3 ...]

STYLE: Photorealistic premium YouTube thumbnail photograph, full-frame camera, natural skin texture
with visible pores, no plastic skin, no HDR halos, no oversaturation, 16:9. Must read instantly at
160 pixels wide: one dominant face, few large shapes.

SCENE: <tek sürekli fotoğraf mı, bölünmüş mü> · kamera açısı ve lens (28/35/50mm) · karakterlerin
konumu ve kare içindeki boyutu · yüz ifadesi ve bakış yönü · karakterler arası ilişki · ön plan /
arka plan ayrımı · ışık yönü, sıcaklığı, yoğunluğu · renk karşıtlığı · ana merak öğesi · negatif alan
· yazı: tam metin tırnak içinde, nerede, hangi malzeme üzerinde · "No other text anywhere."
```

Pratik notlar:
- "One single continuous photograph, not a collage" yazmazsan bölünmüş sahnelerde model iki ayrı
  kişi üretebilir.
- Yazıyı sahnedeki fiziksel nesneye (kâğıt etiket, fiş, tabela) bağla; düz overlay isteme.
- Türkçe karakterli kelimeler risklidir: üretimden sonra harf harf oku; bozuksa yazısız üretip
  yazıyı ayrıca ekle (PIL/ImageMagick) veya `ideogram_4_6` dene.
- Eller: ön plandaki eller için parmak sayısı ve duruşu açıkça tarif et.
- Marka/logolar: gerçek marka adı isteme (ayran kabı vb. jenerik kalsın); çıkarsa revizyonda sil.

## Revizyon akışı
1. İlk tur: en güçlü 3 konsept, mümkünse 2 alternatif (farklı model veya farklı kadraj).
2. QC (bkz. `qc-rubric.md`). Sorunları somut yaz: "yüz ~10 yaş büyük", "sağ el 6 parmak".
3. İyi kompozisyonu koru: yeniden üretme, **düzenle**. Düzenleme promptu kalıbı:
   `Edit image 1. Keep <her şey> exactly unchanged. Only <tek/iki değişiklik>. ...`
   image 1 = önceki işin job_id'si, image 2 = yüz referansı.
4. Düzenleme sonrası tekrar QC. En fazla 3 tur; hâlâ 80 altıysa konsepti ele veya sorunu
   (ör. yetersiz yüz referansı) kullanıcıya açıkça söyle.
5. Her turda ne denediğini ve sonucunu `model-log.md` içine yaz.
