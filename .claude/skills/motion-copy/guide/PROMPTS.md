# Picture prompts (ChatGPT, one chat, character first)
Do not upload frames of the reference. Send the first picture back as reference when a new chat is needed.

Character: `Original [ROLE] character for a 2D animated explainer: [SHAPE, COLOURS, FACE]. Flat vector illustration, no outlines, rich layered cel shading in 4-5 tones, soft rim glow. Front view, full body, centered, 16:9. Solid pure #00FF00 background, no shadow, no text. Original design, not resembling any existing character or channel.`
Head: `Using the exact same character, same colors and style, do not redesign: show ONLY the head, front view. Solid #00FF00 background.`
Same head, eyes closed: `Same head, identical position and size, eyes closed. Solid #00FF00 background.` (mouth shapes the same way)
Hand: `Same character: show ONLY the left hand, [POSE], fingers clearly separated. Solid #00FF00 background.`
Body: `Same character: show ONLY the body, without head or hands. Solid #00FF00 background.`
Object: `Same art style, 16:9. A single [OBJECT]. Solid #00FF00 background, no text.` (green or turquoise object: #FF00FF)
Place: `Same art style, 16:9 background: [PLACE AND LIGHT], empty center. No characters, no text.`

Separate fingers and a clear lip line matter: they are where the joints are cut.

# Parts sheet: one picture = one moving character (best way)
`Original character for a 2D cut-out animation rig: [WHO, AGE, CLOTHES, COLOURS, FACE]. Flat vector illustration, no outlines, layered cel shading in 4-5 tones. A PARTS SHEET, 16:9: the separate body parts laid out in two rows with wide empty gaps, nothing touching or overlapping. Row 1: head without neck, facing [front / three-quarter right], eyes open, mouth closed; the identical head with eyes closed; the identical head with mouth open. Row 2: torso without arms, head or legs; one upper arm; one forearm with hand; one thigh; one lower leg with shoe. Every limb is drawn straight and vertical with rounded ends that continue a little past the joint. Same scale for all parts. Solid pure #00FF00 background, no shadows, no text, no labels. Original design, not resembling any existing character or channel.`
Then `pics.py split SHEET.png pictures h_open,h_shut,h_talk,torso,uarm,farm,thigh,shin`. One arm and one leg are enough: the other side is the same picture, darker (`filter:"brightness(.8)"`) and behind (`z:-1`).
Colour green on the character? Use #FF00FF for the background.
Style line for all pictures of a film: write it once and repeat it word for word in every prompt.

# People sheet: the words that answer the judges
Drawn people stay at 33-42 of 100 (`history/EXAMS.md`). Order the ones who carry a film. First ONE sheet as a test: split it, put it on a rig, look at it in a scene, only then the others.
`Original character for a 2D cut-out animation rig: [WHO, AGE, CLOTHES, COLOURS]. Bold modern flat vector illustration built from a few large simple shapes: a wide, slightly squashed head as broad as the shoulders, big ears, hair as one heavy mass with a clear outline, large uneven eyes, small body. No outlines. Shadows are separate flat shapes with sharp edges in ANOTHER hue (violet on skin, deep blue on cloth), never a darker tint, no gradients, no thin highlight lines, no texture. A PARTS SHEET, 16:9, wide empty gaps, nothing touching. Row 1, the same head four times in three-quarter view to the right, same size: calm; laughing with squeezed eyes; shocked with stretched jaw and uneven eyes; angry with skewed clenched mouth. Row 2: torso without arms, head or legs; one whole arm hanging straight from shoulder to wrist without hand; four separate hands of the same character: relaxed, gripping a rod, pointing, open palm with grouped fingers and a clear thumb; one thigh; one lower leg with shoe. Every limb straight and vertical with rounded ends that continue past the joint. Solid pure #00FF00 background, no shadows on it, no text, no labels. Original design, not resembling any existing character, person or channel.`
