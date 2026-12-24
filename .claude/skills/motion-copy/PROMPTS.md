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
