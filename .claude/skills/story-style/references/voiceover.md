# Voiceover (ElevenLabs)

Carried over from the s3 skill, researched there 2026-12-19. Check the current docs if this is months old.

- Dialect comes from the chosen voice; no Arabic dialect setting was found. Pick a native voice, and let the user judge the accent: a transcript cannot show it.
- Pauses: v3/v4 ignore `<break>`; use "..." and punctuation. Tags such as `[excited]` were not reliable.
- Starting settings: stability about 50, similarity about 75.
- Write numbers in words; respell what is misread.
- Script length = the style's measured words per second x seconds. The single Iraqi voice measured so far (an ad) ran about 2 words/s with pauses. Measure the real story voice and replace this number.
- Generate one short paragraph first. After the user accepts the voice, do the rest and save the voice id in the style file.

Docs: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
