# The only light left on (upright short, 46 s, fiction)
Goal: a picture that stops the thumb, a question without a clean answer, so that people watch and comment (`guide/SCRIPT.md`, "What makes people watch AND comment"). Look: noir, upright, no subtitles (order of the user).
Order: strange rule 4 s, nobody says why 2 s, you break it 2.5 s, alone in numbers 5 s, warning 7 s, the danger and what it wants 8 s, a child is now in danger 8 s, two choices with their price 5 s, the question 3 s.
Voice, music and recordings are not stored here. `sec` of each line = measured on the recording.

## Publishing (only when the user says so)
- The file was over the size limit of the cloud drive connector. It went straight to the video site: start a resumable upload with the connected account (title, text, tags, privacy in the body, file size and type in the headers), then `curl -X PUT --data-binary @FILE` to the address that comes back. Never write that address into a file: whoever has it can upload.
- Afterwards read the video's status until it says `processed`, and give the user the link only then.
