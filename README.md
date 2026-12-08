# The Learning Village — foundation preview 0.1

Static, browser-local prototype, designed for GitHub Pages. Upload the files and the entire assets directory to the repository root. In Settings → Pages choose Deploy from a branch, main, / (root), Save. No server, API key, account or npm install is needed. For local testing run `python -m http.server 8000` in this folder and visit localhost:8000.

## What's included
- Illustrated morning schoolroom and a sequential sample school day; customizable illustrated avatar, separate local learner profiles, saved progress, parent resource links, and exploration unlocked after the sample day.
- `lessons.js` is data, `app.js` is the runtime, `style.css` is presentation. The sample day contains number selection, object picking, explanation, listening/initial-sound identification, an adult-confirmed paper activity and nature classification. Adding supported activity types uses lesson data instead of changes to the UI.
- Previously recorded Bella clips for selected math prompts. New explanations and other subjects use browser speech synthesis. Browser speech and emoji picture choices are temporary, not final phonics instruction. The opening melody is the existing 4-second version, with a parent toggle and manual preview.
- Local storage only, isolated from the prior Schoolhouse application. No personal data in this public repository. Not a secure parent gate or validated assessment.

## Next work, before scaling
Commission/generate cohesive orchard and library environments and matching interactive props, replace provisional icon and avatar art with consistent hand-painted art, verify narration cadence and phonemes with reviewed audio, build cumulative decoding/blending and other lesson templates, and complete the K–5 skill graph and first week. This is one sample day, not a complete kindergarten program. Exploration is a repeat-activity preview, not a fully navigable world. No automatic calendar rotation yet. No mastery claims based on lesson completion. Preserve child records locally and add export/import before production.

## Assets
Schoolroom and village are approved standalone concept illustrations, not cropped from UI mockups. Existing orchard and stream artwork and Bella MP3s are reused as prototype assets. External worksheets remain links rather than copied PDFs.
