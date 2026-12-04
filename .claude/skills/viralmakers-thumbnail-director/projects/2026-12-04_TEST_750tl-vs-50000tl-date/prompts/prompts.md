# Image generation prompts — TEST 750TL vs 50.000TL date

Referanslar: ref1 = `assets/photos/burak/thumbcrop_ExRhFyz8yIs.jpg` (Higgsfield media 0e1fc613-…),
ref2 = kanal thumbnail'i Sw_k95d2J4I (media edde72b4-…, yalnızca öndeki adamın yüzü için).
Ayarlar: 16:9, 2k. Modeller: `gpt_image_2_6` (quality=high) ve `nano_banana_pro`.

## Ortak kimlik + stil bloğu (her prompta eklenir)
IDENTITY: The man is the exact real person shown in reference image 1 and the large foreground man in reference image 2. Preserve his identity precisely: same face shape, forehead, ears, nose, lips, jawline, short dark-brown spiky textured hair, thick black acetate rectangular glasses with clear lenses. Do not beautify or change his age. Use reference image 2 only for his face, ignore its text, background and other people.
STYLE: Photorealistic premium YouTube thumbnail photograph, full-frame camera, natural skin texture with visible pores, no plastic skin, no HDR halos, no oversaturation, clean edges, 16:9. Must read instantly at 160 pixels wide: one dominant face, few large shapes, strong left/right colour contrast.

## A — "Tek masa, iki dünya"
One single continuous photograph, not a collage: the man sits centred at one dining table that is split exactly down the middle of the frame into two worlds. Camera straight-on at eye level, 35mm lens, he is framed from the chest up and his face occupies about one third of the frame height, looking into the camera with a torn, undecided half-smirk, one eyebrow raised. LEFT HALF: cheap Turkish street döner shop, harsh cool fluorescent light, white tiles, a vertical döner spit blurred behind, plastic table surface; his left side wears a grey hoodie and his hand on that side holds a döner dürüm wrapped in paper, a small plastic cup of ayran on the table. RIGHT HALF: luxury fine-dining restaurant, warm golden candle light, dark wood and bokeh chandeliers, white tablecloth; his right side wears a black tuxedo jacket with bow tie and his hand on that side holds a fork with a piece of steak above an elegant plated steak, a glass of red wine. The seam between the worlds runs vertically through the centre of his body, sharp and clean. Top-left corner: a white torn-paper price tag with bold black text "750 TL". Top-right corner: a gold price tag with bold black text "50.000 TL". No other text anywhere. Cool blue-white left versus warm gold right.

## B — "Hesap şoku"
Close, dynamic shot inside a luxury fine-dining restaurant at night, warm candle light and golden bokeh behind. The man, wearing a black blazer over a black shirt, is on the left third of the frame, shot from slightly below with a 28mm lens, eyes wide and jaw dropped in genuine shock, looking at the camera. With both hands he holds up towards the camera a very long white restaurant receipt that unrolls diagonally across the frame to the bottom right. At the bottom of the receipt, large and perfectly legible, bold black text reads "50.000 TL" circled with a red marker. On the white tablecloth in the lower right a tiny gourmet dish under a silver cloche lid lifted by a waiter's white-gloved hand (waiter's face out of frame). Negative space in the upper right is dark warm bokeh. No other readable text. Face and the "50.000 TL" number are the two brightest elements.

## C — "Date'in gözünden (POV)"
First-person point-of-view photograph from across a small table, as if the viewer is his date: in the bottom foreground, out of focus, two feminine hands with neutral nail polish rest on the table, no face visible. The man sits opposite, centred slightly left, 35mm lens at eye level, leaning forward and proudly offering half of a paper-wrapped döner dürüm towards the camera with his right hand, big hopeful cheeky grin, eyebrows up, looking straight into the lens. He wears a smart black tuxedo with bow tie, comically overdressed, in a cheap brightly lit Turkish döner shop: white tiles, red plastic chairs, a döner spit glowing behind him to the right. On the table a single small candle and a red rose in a plastic ayran cup. Top-right: a white torn-paper tag with bold black text "750 TL". No other text. Warm skin tones against cool fluorescent background, shallow depth of field.

---
# Tur 1 işleri (Higgsfield job id)
A gpt_image_2_6 cc9bcad8… · A nano_banana_pro 6ab4b9e0… · B gpt_image_2_6 3a3c12cb… ·
B nano_banana_pro 7adf559c… · C gpt_image_2_6 e8a9b0f1… · C nano_banana_pro d05785f1…

# Tur 2 — bölgesel yüz revizyonu (medias: [tur-1 iş id'si, yüz referansı])
Model: `seedream_5_5` 2k (A, B, C) + karşılaştırma için `gpt_image_2_6` high (B).
Prompt kalıbı:
> Edit image 1. Keep the entire composition, [öğeler ve yazılar] exactly unchanged. Only refine the
> man's face so it matches the identity of the man in image 2 more precisely: same younger age (late
> twenties), same face shape, nose, lips, jaw, hairline and spiky hair, same thick black glasses.
> Keep his current expression and head angle. Natural skin texture, no smoothing, no plastic look.
C için ek: ön plandaki kenetli bulanık eller → masaya düz duran, beşer parmaklı iki doğal kadın eli.

# Tur 3 — C için kimlik + cilt dokusu
Model: `nano_banana_pro` 2k, medias: [C tur-2 işi c52a7c50…, yüz referansı].
> Edit image 1 and keep its composition … exactly unchanged. Only fix the man's head so he is
> unmistakably the same person as in image 2 … the same thick, chunky black acetate rectangular
> glasses (thicker frames than now) … Restore realistic skin texture with visible pores …

---
## Tur 4–6 (2026-12-04)
- Tur 4: `gpt_image_2_6` 2k/high ile D (iki Tuana), E (kadeh tokuşturma, iş `1e38c3cd-5265-41a3-bf00-17eba9b82e70`), F (iki panel). Olgun, nötr palet (Ibai referansı).
- Tur 5/6: E üzerinde `nano_banana_pro` 2k edit. medias = [E işi, Burak kare 1, Burak kare 2, Tuana kare 1, Tuana kare 2].
  Prompt özü: "Edit image 1. Keep the composition, poses, clothing, hands, both white texts "750 TL" and "50.000 TL"
  exactly unchanged. Change only the two faces. THE MAN = exactly the young man in the red plaid shirt in image 2
  (same man as image 3): youthful 27-year-old face, smooth young fair skin, light grey-blue eyes, thick black glasses,
  spiky hair. THE WOMAN = exactly the woman in the centre of image 4 (same as image 5). Plain white cup with no text."
  - a: aynı ifade (açık gülüş) → iş `92ca965c-cc2a-4255-be3d-52c82eed2b60`
  - b: baş daha dik, kapalı ağız özgüvenli gülüş → iş `c6d71f15-2d59-4079-9dee-e38ead467b59`
