# The Learning Village • V0.2 foundation preview

## Deploy
Upload only `index.html` to the root of `kendrytr/learning-village` on the `main` branch. Commit the replacement. All artwork, recorded narration and the opening jingle used by the page are embedded; no separate assets folder is required for this release. Old V0.1 files can stay in place because this page does not load them. No API key is needed.

## Scope
One sequential sample school day (orchard arithmetic, introductory phonics and word building, off-screen handwriting, and nature discovery); nine illustrated destinations after the daily completion gate, including five additional introductory activities (cottage, market, railway, music, studio). Multiple local learner profiles, six selectable illustrated portrait presets, parent progress summary, resource links, music setting and local progress export. Existing V0.1 local storage key is retained. A nickname is sufficient; personal data is never included in the deployment files.

## Limits
This is not the finished visual experience or the full curriculum. Portraits are temporary selections extracted from the approved character artwork; independent watercolor hair, skin, clothes and accessories require a proper layered illustration set. The nine environment images were produced as a clean scene atlas; some are relatively low resolution. Some picture-choice symbols still use emoji. The exploration gallery is not yet a navigable map. Several scenes have portrait framing; others are responsive landscape art. Bella's existing arithmetic audio is included, but new narration uses browser speech synthesis when available, and phonics sounds need reviewed recordings. Existing audio cadence and jingle are not newly recorded. The opening tune is triggered by the child's tap on arrival to respect browser audio policies. Lesson completion is not validated mastery; there is only one assigned sample day, and local storage is not cross-device sync. The export button saves a JSON copy; importing a backup is not implemented. Parent area is not a security boundary.

## Source and build
The editable source keeps `app.js`, `lessons.js`, `style.css` and `assets/` separate. Run `python build.py` in the source folder to rebuild the bundled `index.html`. Deploy just the generated index. Future lesson data can use the supported activity types without changing the engine; a proper multi-day scheduling system is still needed.

## Test notes
Local Chromium rendered the bundled HTML with a simulated localStorage implementation because direct file and server navigation were blocked by the test environment. Tested the full sample-day sequence, incorrect answer, apple picking, word building, all nine exploration destinations and five extra activities, separate learner profiles, image decoding and number-choice visibility at 320×568, 390×844, 768×1024, 844×390 and 1280×800. One Bella clip's metadata decoded successfully. Live deployment, physical devices, actual browser persistence across reloads and end-to-end audio quality have not been verified.
