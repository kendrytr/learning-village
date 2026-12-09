# K5 Soft narration (optional companion to V0.16)

This is a manually triggered batch generator. It does not use credits unless you run it in GitHub Actions. The app can use generated audio from `audio/k5/manifest.json`, falls back to existing recordings/device speech, and never accesses the API key.

1. Install V0.16 `index.html` in the existing repository first.
2. Upload `narration-prompts.json`, `scripts/generate_k5.py`, and `.github/workflows/k5-narration.yml` at those exact paths in the main branch. Hidden `.github` must not be omitted when extracting/uploading. You can create each file in GitHub's Add file > Create new file if your device hides it.
3. In Settings > Secrets and variables > Actions > New repository secret, name your text-to-speech restricted key `ELEVENLABS_API_KEY`. Never send it in chat or include it in HTML.
4. In Actions > Generate K5 Soft narration > Run workflow, choose 20 clips for a test, or 0 for the full missing bank. API credit usage depends on your account/model. Existing files are cached by voice, model and text.
5. The workflow commits audio to main. GitHub Pages branch builds do not automatically run on commits made by GITHUB_TOKEN. If Pages still uses Deploy from a branch, make an ordinary manual commit after the audio run (e.g. update README) to trigger deployment. Alternatively choose Settings > Pages > Source > GitHub Actions and select `publish` on the generator workflow to deploy the app and audio directly. Do not change the Pages source if you prefer your existing publishing process.

Voice: K5 Soft, ID Je3Z8Ghzq25jdLnruaWg. Default API model: eleven_multilingual_v2 (different rendering model from original creative v4 recordings; compare a small batch before generating everything). Set repository Actions variable ELEVENLABS_MODEL_ID to another supported model if desired. Existing K5 recordings in the app take priority. Parent-led oral phonics checks remain parent-led. This pack covers available starter prompts, not a future full K–5 curriculum. Update the prompt JSON for new lessons (the app's developer-console `exportK5Prompts()` returns the current bank).

No live API requests or deployments were performed in this environment.
K5 Soft narration integrated.
