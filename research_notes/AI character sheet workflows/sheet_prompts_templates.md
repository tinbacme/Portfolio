# Prompt Templates & Techniques: Turning a Photo of a Real Person into an AI Character Sheet (as of late 2026)

> **Method caveat for the report writer:** In this session, WebFetch could not reach any host (DNS blocked for blog.designhero.tv, note.com, docs.midjourney.com, krea.ai, dev.to, x.com). Every finding below comes from WebSearch result titles/snippets, which the search tool sometimes paraphrases. Text in quotation marks marked **[verbatim]** appeared as literal prompt text in a result title or snippet. Text marked **[near-verbatim]** was presented as quoted prompt text inside a search summary, so the exact wording could not be checked against the page. Where a snippet could not be tied to one specific URL in the result set, this is flagged as **attribution uncertain**. Copy-paste templates that I assembled myself are kept in the "Inferences" subsections and labelled **[synthesized]**.

## Q1. Turnaround / model sheet prompts (front, 3/4, side, back; full body; neutral background; grid layouts)

### Takeaway
Across sources the working formula is: **sheet type first → identity lock tied to the reference image → explicit list of named views → neutral standing pose (often A/T-pose) → plain white/light-grey background with even lighting → layout/aspect ratio → "no text" (or explicit labels).** Naming every angle explicitly and stating "same design in every view" matter more than any one magic phrase.

### Cited Findings
- **Earliest widely shared Nano Banana pattern (Aug 2025, dated but still copied):** "create a character turnaround with front, side, and back views", with the original image left unchanged. **[near-verbatim]** — [fal.ai blog: Introducing Gemini 2.5 Flash Image Edit aka "nano-banana"](https://blog.fal.ai/introducing-gemini-2-5-flash-image-edit-aka-nano-banana/)
- **Recommended prompt order:** lead with "character turnaround sheet", then identity and wardrobe with placement words, then "front view, side view, back view", then a neutral standing pose and a plain white or soft grey ground. **[near-verbatim]** — attribution uncertain among [designhero AI Character Sheet Prompts](https://blog.designhero.tv/ai-character-sheet-prompts/), [promptmake.net](https://promptmake.net/blog/character-design-ai-prompts), [lumiying.com](https://lumiying.com/resource/character-sheet-prompt)
- **Full template (generic, with Midjourney flag):** "character reference sheet of [your character], full-body front view, side profile view, back view and three-quarter view, close-up portrait... neutral standing pose, same design in every view, neutral background, clean panel layout, no text --ar 16:9" **[near-verbatim, truncated at "..." in source snippet]**. `--ar` is Midjourney-only; drop it for ChatGPT/Gemini and set the aspect ratio in the UI or API instead. — attribution uncertain among [wikiprompt.org](https://www.wikiprompt.org/character-turnaround-sheet-prompt), [lomote.ai](https://www.lomote.ai/news/ai-character-sheet-prompts), [turnaroundsheet.com](https://turnaroundsheet.com/guides/character-reference-sheet-prompt)
- **Background/lighting phrases:** "plain white background, even studio lighting, no shadows on the background" and, from another guide, "a plain light-gray background with no text". **[near-verbatim]** — same result set as above (e.g. [flick.art turnaround sheets](https://flick.art/blog/character-turnaround-sheets), [picxstudio](https://picxstudio.com/prompts/character-sheet-ai-prompts))
- **Image-to-image tools: keep the text short and let the image carry identity.** One guide's example: "same character as reference, front view, neutral pose", rather than re-describing the character. **[near-verbatim]** — [turnaroundsheet.com](https://turnaroundsheet.com/guides/character-reference-sheet-prompt) / [promptmake.net](https://promptmake.net/blog/character-design-ai-prompts) (attribution uncertain)
- **Nano Banana guides:** ask for "front view", "side view" and "back view" explicitly, optionally add a three-quarter view, state that the "character's design and art style should stay the same as the original image", and use a "clean neutral background with full body visible and consistent lighting across panels". **[near-verbatim]** — [designhero: 8 Ultimate Character Sheet Prompts for Nano Banana](https://blog.designhero.tv/character-sheet/), [invideo FAQ](https://invideo.io/faq/how-do-you-create-a-character-reference-sheet-using-nano/), [nanobananafree.net](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts)
- **Model choice:** Nano Banana Pro reportedly follows character-sheet prompts more closely than the standard model, though some testers find its output looks "stock-photo-clean". — [designhero: 8 Ultimate Character Sheet Prompts](https://blog.designhero.tv/character-sheet/)
- **Kōda's structured Nano Banana Pro sheet prompt (X, ~2026). [verbatim, truncated in the source title]:**
  ```
  Character Sheet Prompt for Nano Banana Pro:
  SUBJECT = Uploaded reference image
  OUTFIT = Describe outfit
  STYLE_TYPE = photorealistic studio photography.
  DO: Create a clean, highly structured character sheet for SUBJECT. Render the entire sheet strictly in STYLE_TYPE. Preserve the exact…
  ```
  The search summary says the rest asks to keep the same face, proportions and colors across all panels. — [Kōda (@aimikoda) on X](https://x.com/aimikoda/status/2037802258201547240)
- **Japanese single-image collections** (Nano Banana Pro / Nano Banana 2) include a "HIRORO Lab Style" prompt for a 3-view turnaround plus 6 expressions from one image (title only retrieved). — [HIRORO on note.com](https://note.com/hiroroworks/n/n8f37a41e19aa?hl=en); [AI監督2077 on note.com](https://note.com/ai_manga2077/n/n304f6e260f0c?hl=en)
- **Anime layout:** four full-body views plus six expressions in a 3x2 grid, and a separate 3x3 multi-angle scene grid. — [Medium / Technology Hits: Anime art in Nano Banana Pro](https://medium.com/technology-hits/how-to-create-anime-art-in-nano-banana-pro-with-real-prompts-ffb440699081)
- **Midjourney:** start the prompt with a phrase like "character reference sheet" (works in V6 and later) and adjust the aspect ratio. — [prompt-faqs Notion: Create Character Reference Sheets with Midjourney (verified 3/12/2026)](https://prompt-faqs.notion.site/Create-Character-Reference-Sheets-with-Midjourney-Video-299024c0a17e812f9aa9f2a6ae27ca3c)
- **Midjourney example (DATED, uses `--cref`):** "Character sheet: front, side, back, 3/4 views, T-poses, white bg --cref [url] --cw 75 --v 7 --ar 3:1" **[verbatim from snippet]**. Other sources say `--cref` is not supported in V7 and that `--oref` replaces it, so in V7/V8 swap in `--oref [url] --ow …`. — [Selfie Lab Studio: Midjourney V7 Character Sheet Prompts (Feb 2026)](https://selfielabstudio.com/blog/midjourney-v7-character-sheet-prompts-full-guide-20260223); [flick.art Midjourney consistency](https://flick.art/blog/img2img-consistent-character/midjourney)
- **Seedream text block:** "[STYLE] + [CHARACTER] + character turnaround sheet, front view, three-quarter view, and side view shown side by side" **[near-verbatim]**. A storyboard guide adds "full-body and medium-closeup views, front and 3/4 view, character turnaround sheet, on plain gray background", then reuses the exact prompt and seed from a favorite frame. — [NodeTool](https://nodetool.ai/blog/consistent-ai-character) / [10b.ai Seedream 4.5 storyboards](https://10b.ai/blog/seedream-4-5-storyboard) (attribution uncertain); generate the sheet (front, side, back on one image) before any scene — [arteza.ai Seedream v4.5](https://arteza.ai/blog/seedream-v4-5-consistent-characters)
- **Google official:** the Gemini docs describe building 360-degree character views by prompting for different angles iteratively, and recommend including previously generated images in later prompts. — [Gemini API image generation docs](https://ai.google.dev/gemini-api/docs/image-generation)

### Inferences
- The core wording has stabilised: "character turnaround / reference sheet" + "front, three-quarter, side profile, back" + "full body" + "neutral A-pose/standing pose" + "plain white/light grey background, even studio lighting" + "same design in every view".
- **[synthesized] Copy-paste turnaround template, for ChatGPT / GPT Image or Nano Banana with the photo attached:**
  ```
  Character turnaround sheet of the person in the uploaded photo.
  Same person, same face, same hairstyle, same outfit in every view — preserve facial features exactly; do not idealize, de-age or change proportions.
  Four full-body views in a single horizontal row, evenly spaced, same scale, feet on the same baseline:
  front view, three-quarter view, side profile view, back view.
  Neutral standing A-pose, relaxed arms, neutral expression.
  Outfit: [describe outfit].  Style: [photoreal studio photography | Pixar-style 3D | anime cel-shaded | …].
  Plain light-grey background, even soft studio lighting, no shadows on background, no text, no props.
  Aspect ratio 16:9 (or 21:9 for 4+ views).
  ```
- Grids: a 1x4 horizontal strip (16:9 or 21:9) suits turnarounds, 2x3 / 3x2 suits expressions, and 3x3 (1:1) suits mixed angle and expression grids. These are the layouts the sources mention.

### Gaps
- Could not fetch the full text of the designhero, note.com (HIRORO, AI監督2077), Kōda or Medium prompts. Only fragments were retrieved.
- No independent test compares "A-pose" with "T-pose" wording for photo-based sheets.

## Q2. Expression, pose, outfit/wardrobe, face-detail and "character bible" sheets

### Takeaway
Expression sheets are normally a **grid of head-and-shoulders portraits**: same face, hair and collar, only the expression changes, with the expressions listed by name. Common practice is to generate them **from the front view of the approved turnaround**, not from the raw selfie. Pose and outfit sheets follow the same rule: change one variable and lock everything else. Character bible sheets add a palette and labels, which raises the risk of garbled text.

### Cited Findings
- **Expression sheet template [near-verbatim]:** "Expression sheet of [character], 2 rows of 3 head-and-shoulders portraits, all facing the camera: neutral, warm smile, laughing, surprised, angry, sad. Identical face shape, hairstyle and outfit collar in every portrait; only the expression changes." — attribution uncertain among [lumiying.com](https://lumiying.com/resource/character-sheet-prompt), [turnaroundsheet.com](https://turnaroundsheet.com/guides/character-reference-sheet-prompt), [promptslove.com](https://promptslove.com/blog/character-sheet-prompts/), [marketprompter.com](https://marketprompter.com/blog/ai-character-prompts)
- **Workflow:** take the front view from your turnaround as the new source image, then prompt for multiple facial expressions in a grid. **[near-verbatim]** — same result set (e.g. [flick.art](https://flick.art/blog/character-turnaround-sheets))
- **Krea's 3x3 expression grid** pairs nine named expressions with "avoid changing the character's age, hairstyle, outfit, face, or art style" (paraphrased by the search tool). — [Krea: 30+ Best Nano Banana Prompts (2026)](https://www.krea.ai/blog/30-best-nano-banana-prompts-to-copy-paste-in-2026)
- **Automatio "Identity Lock: 3x3 Photo-Realistic Expression Grid"** is a JSON prompt with face-lock fields, a `critical_instruction` field requiring identical facial structure across panels, and negative constraints such as not morphing the nose shape. — [automatio.ai](https://automatio.ai/prompts/nano-banana/identity-lock-3x3-photo-realistic-expression-grid); a similar 3x3 identity-locked grid is at [artprompt.org](https://artprompt.org/image/hyper-realistic-3x3-identity-locked-portrait-grid-tIr2PhpQOixxPzOlf4f_s)
- **PicxStudio character sheet templates** use section labels such as "FACIAL EXPRESSIONS" plus an identity-preservation line. — [picxstudio.com](https://picxstudio.com/prompts/character-sheet-ai-prompts)
- **Outfit swaps (Flux Kontext-style wording):** keep his face, hair, and expression exactly the same when changing clothing. **[near-verbatim]** — [eachlabs Flux Kontext prompts](https://www.eachlabs.ai/blog/flux-kontext-prompts) / [fuser.studio](https://fuser.studio/articles/flux-kontext-editing-guide) (attribution uncertain)
- **Viral "caricature character sheet" trend (ChatGPT):** guides on making a caricature character sheet that "actually looks like you". — [totallythebomb.com](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)
- **Character-bible / reusable identity block:** sources recommend a block covering age, hair, eyes, face shape, distinctive features, body type and outfit, pasted into every prompt. — [nanobananafree.net](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts); [media.io](https://www.media.io/creative-tips/nano-banana-json-prompts.html)
- **Labels and layout:** one prompt pattern asks the model to inherit the layout and labels of a reference image so that labels stay consistent across sheets. — search summary of [nanobananafree.net](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts) / [ud.hk](https://www.ud.hk/en/blogs/insight/article/2026-06-29-nano-banana-consistent-characters) (attribution uncertain)
- **Platform features:** OpenArt Characters can be built from a reference image, a text prompt or builder presets, and one roundup mentions 9-angle "Multi-View" sheets. — [fast.io roundup](https://fast.io/resources/best-ai-character-generators-2026/); [techjournal.org](https://techjournal.org/best-ai-tools-consistent-characters)

### Inferences
- **[synthesized] Expression sheet, using the front view from the turnaround as the reference:**
  ```
  Expression sheet of the character in the reference image. 3x3 grid, square 1:1, thin white gutters.
  Each cell: head-and-shoulders portrait, facing camera, identical lighting and framing.
  Expressions (left→right, top→bottom): neutral, warm smile, laughing, surprised, angry, sad, thinking, smirk, worried.
  Identical face shape, eye shape, nose, jawline, skin tone, hairstyle and outfit collar in every cell — only the expression changes. Do not change age.
  Plain light-grey background. No text.
  ```
- **[synthesized] Character bible sheet:** "Professional character bible sheet for [NAME] based on the uploaded photo. Left: full-body front view and back view. Center: 3 head close-ups (front, 3/4, profile). Right: 4 small expression thumbnails, a row of 5 colour-palette swatches (skin, hair, eyes, outfit primary, outfit accent) and outfit detail callouts (shoes, accessory). Short clean labels in a sans-serif font: 'FRONT', 'BACK', 'EXPRESSIONS', 'PALETTE'. Same person in every panel. White background, 16:9." Keep labels to one or two words. See Q7 on the risk of garbled text.
- Face close-up detail sheet: the same structure as the expression sheet, but with a 2x2 grid of front, 3/4, profile and an eye/hair detail macro, with "high detail skin texture, same pores, same moles/freckles" for photoreal styles.

### Gaps
- No full verbatim pose-sheet or wardrobe-sheet prompts were retrieved. The Krea and Automatio prompt texts could not be fetched.

## Q3. Converting a selfie into a stylized character while preserving identity

### Takeaway
The common pattern: **(a) declare the photo the face/identity reference only, (b) list the exact traits to keep (face shape, eyes, hairstyle, skin tone, distinguishing marks), (c) describe the target style in rendering terms** (e.g. "smooth rounded geometry, large glossy eyes, soft subsurface skin shading"), and **(d) add an anti-idealization guard**.

### Cited Findings
- **Pixar 3D, ChatGPT (viral TikTok prompt) [verbatim]:** "Turn the uploaded image into a Pixar-style cartoon character. Keep the facial features, hairstyle, skin tone, expression, clothing, and overall likeness exactly the same so the person is clearly recognizable. Render it in the bright, polished 3D animation style typical of Pixar movies, with soft lighting, the eyes should be the same as the one in this photo, smooth skin textures, and a friendly, cinematic room settings, don't change the scene in my room completely." — [TikTok @stan.nwaeze](https://www.tiktok.com/@stan.nwaeze/video/7513930945536331030?lang=en)
- **Pixar/DreamWorks 3D portrait (Threads) [verbatim opening]:** "Create a high-fidelity, 3D-rendered character portrait in the style of modern feature-film animation (such as Pixar or DreamWorks). Use the uploaded image only for facial reference to preserve identity while maintaining a polished, cinematic animated aesthetic." — [Threads @aitrend_1](https://www.threads.com/@aitrend_1/post/DWwKBsKmsKx/d-pixar-style-character-prompt-create-a-high-fidelity-d-rendered-character)
- **Identity-lock phrasing [near-verbatim]:** "Use the uploaded image strictly only for facial and identity reference. Preserve facial structure, proportions, and likeness with high accuracy." — attribution uncertain among [techpresso Pixar prompts](https://academy.techpresso.co/prompts/chatgpt-prompts-pixar-style), [buldix identity-lock stickers](https://www.buldix.com/prompts/pixar-style-avatar-stickers-with-identity-lock-11487), [Threads @aitrend_1](https://www.threads.com/@aitrend_1/post/DWwKBsKmsKx/d-pixar-style-character-prompt-create-a-high-fidelity-d-rendered-character)
- **Style-description phrasing [near-verbatim]:** "keep my features and hairstyle recognizable but stylize them with smooth rounded geometry, large glossy eyes, soft subsurface skin shading" — likely [techpresso: 30 ChatGPT Pixar Style Prompts](https://academy.techpresso.co/prompts/chatgpt-prompts-pixar-style) (attribution uncertain)
- **Anime:** "clean anime line art, smooth cel-shading, expressive eyes" while preserving hair colour and facial features. **[near-verbatim]** — [techpresso selfie prompts](https://academy.techpresso.co/prompts/chatgpt-prompts-selfies) / [promptslove](https://promptslove.com/blog/chatgpt-prompts-for-pictures-of-yourself/) (attribution uncertain)
- **Gemini / Nano Banana:** a "Pixar-Style Avatar Stickers with Identity Lock" prompt is labelled for Nano Banana 2. Gemini-focused guides say a clear, well-lit selfie gives the most recognisable cartoon results. — [buldix.com](https://www.buldix.com/prompts/pixar-style-avatar-stickers-with-identity-lock-11487); [webnotee: 7 Gemini Prompts for Pixar-style](https://webnotee.com/7-gemini-prompts-to-turn-photos-into-pixar-style-characters/)
- **Comic style:** a Nano Banana prompt turns a photo into a multi-panel comic book page. — [Threads @pixivu](https://www.threads.com/@pixivu/post/DWb1XJvCJdR/nano-banana-prompt-turn-your-photo-into-an-multi-panel-comic-book-style-prompt)
- **ChatGPT idealizes faces without a strong identity lock.** Fixes: avoid heavily filtered input photos ("if the input has a smoothed Snapchat face, the output will too"), upload several real photos, and have the model describe the face in writing before generating. — [totallythebomb.com](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)
- **Let the reference establish who the character is, and use the prompt to say what the character is doing.** — [Kapwing](https://www.kapwing.com/resources/how-to-create-a-character-reference-sheet-with-ai/) / [Selfie Lab ChatGPT tutorial (Feb 2026)](https://selfielabstudio.com/blog/chatgpt-image-gen-character-sheet-mastery-tutorial-20260220) (attribution uncertain)
- **"Same person" constraint for ChatGPT [near-verbatim]:** "Character reference sheet of the person in Image 1: same person, same face, same outfit, same lighting in every image." — attribution uncertain among [flick.art GPT Image 2.0 guide](https://flick.art/blog/gpt-image-2-guide), [Selfie Lab](https://selfielabstudio.com/blog/chatgpt-image-gen-character-sheet-mastery-tutorial-20260220), [Kapwing](https://www.kapwing.com/resources/how-to-create-a-character-reference-sheet-with-ai/)
- **Flux Kontext wording:** add "while maintaining the same facial features and hairstyle"; use narrow verbs ("change", "replace") rather than "transform"; one edit per pass. With multiple images, "exact unmodified facial features from reference one" reportedly beats "character from reference one" (one author's anecdote). — [eachlabs](https://www.eachlabs.ai/blog/flux-kontext-prompts); [fuser.studio](https://fuser.studio/articles/flux-kontext-editing-guide); [apatero Flux Kontext multi-image guide (2025)](https://apatero.com/blog/flux-kontext-multi-image-editing-complete-comfyui-guide-2025)
- **Flux Kontext limit:** a Substack test found that Kontext dev struggles to replicate facial expressions. — [hightechcreative Substack: keeping things in kontext](https://hightechcreative.substack.com/p/keeping-things-in-kontext)
- **Official OpenAI cookbook (gpt-image-1.5):** name the change, then list what must stay fixed, and repeat the preserve list on every iteration because repeated edits drift. It recommends a reusable "character anchor" image, and its examples tell the model not to redesign the character. For gpt-image-2, omit `input_fidelity`, since image inputs are always processed at high fidelity. For pixel-exact regions, composite the edit into the original instead of relying on prompting. — [OpenAI Cookbook: gpt-image-1.5 prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide); [OpenAI Cookbook: Image prompting (models guide)](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)
- **Gemini/Nano Banana phrase:** "featuring the same character shown in the reference image". Also ask the model to keep the person's facial features exactly the same as Image 1. — [Imagine with Rashid](https://imaginewithrashid.com/how-to-create-consistent-characters-using-gemini-nano-banana-pro/); [nanobananatool.com](https://nanobananatool.com/blog/nano-banana-2-character-consistency)

### Inferences
- **[synthesized] Universal style-conversion block** (prefix any sheet prompt):
  ```
  Use the uploaded photo strictly as the identity reference. This is the same real person — keep face shape, eye shape and colour, nose, mouth, jawline, skin tone, hairline and hairstyle, and distinguishing marks (moles, freckles, glasses) recognisably identical. Do not idealize, slim, de-age or beautify.
  Restyle as: [Pixar-style 3D: smooth rounded geometry, large glossy eyes, soft subsurface skin shading, soft cinematic lighting]
            | [anime: clean line art, cel-shading, expressive eyes]
            | [claymation: hand-sculpted plasticine look, visible fingerprints, stop-motion lighting]
            | [cinematic photoreal: 35mm film still, natural skin texture].
  ```
- For claymation and photoreal styles, no specific creator prompts were found. The wording above is mine.

### Gaps
- No sourced claymation prompt.
- No systematic test of which preservation phrases actually improve likeness. All the evidence is anecdotal.

## Q4. One big sheet vs individual panels; aspect ratios/resolution; splitting and reusing panels

### Takeaway
Creators do both. Single-call grids (3x3, 2x3, 1x4) are cheap, and panels within one image tend to match each other. Per-angle generation iterates "one view per pass" and gives cleaner, higher-resolution panels. The common hybrid: generate a sheet, crop panels with a simple slicer, pick the best front view as the "anchor", then feed the sheet or its panels back as references.

### Cited Findings
- **3x3 grid cost technique:** generating 9 images in one Nano Banana Pro call cuts cost by about 89%. Slice the grid into 3 rows × 3 columns = 9 images with a Python split-image package or Pillow. — [Apiyi.com blog](https://help.apiyi.com/en/nano-banana-pro-grid-image-cost-optimization-9-images-1-call-en.html)
- **Splitting tools:** an open-source browser tool crops a regular PNG/JPEG grid locally into panels. It does not upscale, remove captions or detect irregular grids. — [GitHub sweesama/nano-banana PR #13](https://github.com/sweesama/nano-banana/pull/13)
- **Uneven cells:** content-aware slicing beat uniform slicing. In a uniform slice, two player-character poses (idle + walk) merged into one frame. Exact proportions also drift between separate generation calls. — [roboticape: Game Sprites with Nano Banana Pro (Mar 7, 2026)](https://roboticape.com/2026/03/07/generating-game-sprites-with-gemini-image-generation-nano-banana-pro-lessons-learned/)
- **Resolution:** Nano Banana 2 generates up to 2K natively, with upscaling to 4K. It offers 11 aspect ratios (21:9 to 9:16). — [imagine.art Nano Banana 2](https://www.imagine.art/features/nano-banana-2); [fal.ai: Nano Banana Pro vs 2](https://fal.ai/learn/tools/nano-banana-pro-vs-nano-banana-2)
- **Cost-staged workflow:** test a simple pose at 1K, move to 2K once identity is stable, and use 4K only for the approved final. On fal, 2K costs $0.12 per image (1.5x) and 4K costs $0.16 (2x). — [fal.ai learn](https://fal.ai/learn/tools/nano-banana-pro-vs-nano-banana-2); [astorie.ai NB 2.1 consistency test](https://astorie.ai/blog/nano-banana-character-2-1-consistency-test) (attribution uncertain)
- **Iterative per-angle (Google official):** build 360° views by prompting for angles iteratively, and include earlier outputs in later prompts. — [Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation)
- **Midjourney sheet-first workflow:** generate a clean turnaround, then use its clearest front-facing frame as the single `--oref` anchor, because Omni Reference accepts only one image. — [flick.art Midjourney](https://flick.art/blog/img2img-consistent-character/midjourney); [Midjourney Docs: Omni Reference](https://docs.midjourney.com/hc/en-us/articles/36285124473997)
- **Midjourney → Nano Banana hybrid:** a step-by-step guide uses Midjourney for the look and Nano Banana for consistent characters and screens. — [ciguleva Substack](https://ciguleva.substack.com/p/step-by-step-guide-consistent-characters)
- **Seedream:** generate the sheet before any scene, and reuse the exact prompt plus seed. — [arteza.ai](https://arteza.ai/blog/seedream-v4-5-consistent-characters); [10b.ai](https://10b.ai/blog/seedream-4-5-storyboard)
- **Don't judge consistency on thumbnails.** Small previews hide face drift. — [astorie.ai](https://astorie.ai/blog/nano-banana-character-2-1-consistency-test)

### Inferences
- Each panel in a 3x3 grid at 2K is only about 680 px square. That is fine as a reference input but weak as a final asset. Generate at 4K, or regenerate hero panels individually.
- Aspect-ratio heuristics used across sources: 16:9 or 21:9 for a horizontal turnaround strip, 1:1 for 3x3 grids, 3:2 for 2x3 expression sheets, and 3:1 in Midjourney for wide turnarounds (per Selfie Lab's `--ar 3:1`).

### Gaps
- No source quantifies whether identity is more consistent within one sheet than across separate panels. Creators assert it, but no one has tested it.

## Q5. JSON / structured prompting and "character DNA" descriptions

### Takeaway
JSON prompts for Nano Banana are a community convention, not an official API format. Google's docs do not define field names like `identity_lock`. In practice they make the identity block explicit and reusable. The more robust and widespread practice is a **plain-text "identity lock / character bible" block** pasted verbatim into every prompt, paired with the same reference images.

### Cited Findings
- **`identity_lock` field:** one JSON guide places `identity_lock: true`, `face_identity` and `face_accuracy` (100%) under a `reference` block. This is a third-party convention. — [json-prompt-generator.vercel.app](https://json-prompt-generator.vercel.app/blog/nano-banana-pro-complete-guide)
- **Plain-text "IDENTITY LOCK" line:** one template opens with an IDENTITY LOCK line listing facial structure, eye shape, skin tone, hair and distinguishing features. — [nanobananafree.net: 15 Character Consistency Templates](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts)
- **JSON 3x3 grid with `critical_instruction`** requiring identical facial structure, plus negatives such as "do not morph nose shape". — [automatio.ai](https://automatio.ai/prompts/nano-banana/identity-lock-3x3-photo-realistic-expression-grid)
- **Video workflow:** a JSON prompt paired with a reference image locks face, hair and eye colour (Jan 2026). — [lilys.ai note: Consistent Characters with JSON prompts (Nano Banana Pro)](https://lilys.ai/en/notes/nano-banana-pro-20260106/ai-consistent-characters-json-prompts)
- **Reusable identity block** (age, hair, eyes, face shape, distinctive features, body type, outfit). — [media.io: Nano Banana JSON Prompts](https://www.media.io/creative-tips/nano-banana-json-prompts.html); [nanobananafree.net](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts)
- **Keep the same character description block in every prompt.** Drift usually happens when the prompt doesn't state what to keep. — [lorphic.com](https://lorphic.com/nano-banana-prompt-guide/); [promptifex.com 2026 guide](https://www.promptifex.com/blog/gemini-nano-banana-image-prompts)
- **Have the model write the face description first,** then generate from it. — [totallythebomb.com](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)
- **No source** in this search used the field names `character_dna` or `face_lock`. — (negative result from the search across the sources above)

### Inferences
- **[synthesized] Character DNA block plus JSON wrapper**, for pairing with reference images in Nano Banana, GPT Image, or Veo/Kling prompts:
  ```json
  {
    "task": "character_reference_sheet",
    "reference_images": ["img1: front selfie", "img2: 3/4 selfie", "img3: full-body"],
    "identity": {
      "source": "img1",
      "instruction": "same real person; preserve facial features exactly; do not idealize or de-age",
      "age": "early 30s", "face_shape": "oval, soft jaw", "eyes": "dark brown, slightly hooded",
      "nose": "straight, medium", "hair": "black, shoulder-length, centre part",
      "skin": "light olive, freckles across nose", "marks": "small mole left cheek"
    },
    "outfit": "navy bomber jacket, white tee, grey jeans, white sneakers",
    "style": "Pixar-style 3D, soft subsurface shading",
    "layout": {"grid": "1x4", "views": ["front", "three-quarter", "side profile", "back"], "aspect_ratio": "16:9"},
    "background": "plain light grey, even studio lighting",
    "constraints": ["same outfit every panel", "five fingers per hand", "no text", "no props"]
  }
  ```
  The value comes from fixing the field order and contents and reusing them every time. The model does not parse JSON specially, and no official source claims it does.

### Gaps
- No official Google or OpenAI guidance endorsing JSON prompts for image generation was found.
- No evidence was found on whether JSON beats equivalent prose.

## Q6. Input photo best practices

### Takeaway
For prompt-based models (GPT Image, Nano Banana, Flux Kontext, Seedream, Midjourney `--oref`), use **1–3 clear, recent, unfiltered photos**: a sharp, evenly lit front portrait, plus optionally a 3/4 or side view and a full-body shot. Trained-identity tools (Higgsfield Soul ID) want **20–80** varied photos. The search found no sourced guidance on sunglasses specifically.

### Cited Findings
- **One image can work, but a small reference set gives the model more evidence,** e.g. a clear front portrait plus a side view. — [invideo FAQ](https://invideo.io/faq/how-do-you-create-a-character-reference-sheet-using-nano/) / [designhero](https://blog.designhero.tv/character-sheet/) (attribution uncertain)
- **Avoid heavily filtered or beauty-smoothed photos,** and upload several real photos. — [totallythebomb.com](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)
- **A clear, well-lit selfie gives the most recognisable cartoon results** (Gemini). — [webnotee](https://webnotee.com/7-gemini-prompts-to-turn-photos-into-pixar-style-characters/)
- **Higgsfield Soul ID:** 20–80 photos, at least 20 clear and varied images. Use recent photos (last few months). Add smiling, serious and side-view photos if the output is stuck on one expression, and 2–3 full-length photos if body shape comes out wrong. Works best on close and mid shots. Only train on yourself or on people who have consented. — [Higgsfield: Turn your photo into a consistent AI persona](https://higgsfield.ai/blog/how-to-turn-photo-into-consistent-ai-persona-creator); [Higgsfield: Why does your AI character's face keep changing?](https://higgsfield.ai/blog/Why-Does-Your-AI-Characters-Face-Keep-Changing); [higgsfieldsai.com Soul ID guide (third-party)](https://higgsfieldsai.com/higgsfield-soul-id-guide/)
- **Midjourney `--oref` accepts only one image,** so pick the single best front-facing image. — [Midjourney Docs: Omni Reference](https://docs.midjourney.com/hc/en-us/articles/36285124473997)
- **Reference image caps differ, and sources conflict for Seedream:** up to 14, up to 6, or up to 4 references depending on the source. — [NodeTool](https://nodetool.ai/blog/consistent-ai-character); [Selfie Lab Seedream 4.5 multi-ref](https://selfielabstudio.com/blog/seedream-45-multi-ref-consistency-tips-for-characters-20260311); [sider.ai](https://sider.ai/blog/ai-tools/how-to-use-seedream-4-0-for-consistent-characters-a-step-by-step-playbook) — **conflict unresolved**
- **Prompts alone are much weaker than references.** Always include a reference image. Nano Banana Pro, Seedream 4.5 Edit, FLUX Kontext Multi and Ideogram Character are the usual choices for stills. — [NodeTool](https://nodetool.ai/blog/consistent-ai-character)

### Inferences
- A reasonable minimum input set: a front portrait with neutral expression, eyes visible and no glasses or sunglasses (unless they are part of the character); a 3/4 view; a full-body shot in the target outfit; all in soft, even daylight and unfiltered. The lighting, eyewear and neutral-expression points are standard practice and consistent with the sources, but not explicitly sourced here.

### Gaps
- No sourced statements on sunglasses, hats, harsh shadows or wide-angle selfie distortion. Search found nothing.

## Q7. Common failure modes and fixes

### Takeaway
The main failure is **identity drift**: the face changes, gets idealized or loses age, especially in profile and 3/4 views and across iterative edits. Other failures are **outfit/prop inconsistency between panels**, **expression rendering failures** (Flux Kontext), and **proportion drift across separate calls**. Fixes: explicit preserve lists repeated every turn, one change per pass, feeding the best output back as a reference, explicit age statements, and checking faces at full size.

### Cited Findings
- **Repeated edits drift.** Restate the preserve list on every iteration, and composite pixel-critical regions instead of re-prompting. — [OpenAI Cookbook gpt-image-1.5](https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide); [OpenAI Cookbook image prompting](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)
- **Fix small differences with one-change follow-ups** in the same chat. Expect "the same character with small differences", not identical copies. — [Kapwing](https://www.kapwing.com/resources/how-to-create-a-character-reference-sheet-with-ai/) / [Selfie Lab](https://selfielabstudio.com/blog/chatgpt-image-gen-character-sheet-mastery-tutorial-20260220) (attribution uncertain)
- **If the face drifts, upload the original generation as a reference** for the new prompt. Change only one of pose, expression, camera, outfit or location per run. — [ud.hk (Jun 29, 2026)](https://www.ud.hk/en/blogs/insight/article/2026-06-29-nano-banana-consistent-characters); [nanobananafree.net](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts) (attribution uncertain)
- **Age drift:** state an exact age range and add "do not change age". — same result set as above
- **Profile/3/4 drift (Seedream 4.0):** raise appearance lock and add "consistent facial proportions" to the prompt. — [Selfie Lab: Seedream 4.0 Top Prompts (Feb 2026)](https://selfielabstudio.com/blog/seedream-40-top-prompts-for-consistent-characters-20260218)
- **Hair and clothing can hold while facial detail, pose and framing shift,** so check the face separately. — [astorie.ai NB 2.1 Character Consistency Test](https://astorie.ai/blog/nano-banana-character-2-1-consistency-test)
- **Proportion drift across separate calls** and grid-slicing merge errors. — [roboticape (Mar 2026)](https://roboticape.com/2026/03/07/generating-game-sprites-with-gemini-image-generation-nano-banana-pro-lessons-learned/)
- **Flux Kontext dev struggles with facial expressions.** — [hightechcreative Substack](https://hightechcreative.substack.com/p/keeping-things-in-kontext)
- **ChatGPT idealizes faces** without a strong identity lock. — [totallythebomb.com](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)
- **Extra fingers:** the only item found was the prompt phrase "anatomically correct hands and legs", with no evidence that it works reliably. — search summary (source among [heymramit Medium: 10 Pro Nano Banana Tips](https://heymramit.medium.com/10-pro-nano-banana-tips-for-high-quality-asset-production-93c25b7385b2) and related results; attribution uncertain)
- **Labels/text:** one reviewer found both Nano Banana Pro and Nano Banana 2 render legible, accurate typography. This is a single opinion, not a test. Google's docs recommend the Gemini 3 Pro / 3.1 Flash Image tier for text accuracy. — [fal.ai NB Pro vs NB 2](https://fal.ai/learn/tools/nano-banana-pro-vs-nano-banana-2); [Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation)
- **Midjourney Omni Reference:** `--oref` takes one image. `--ow` ranges 1–1000, default 100; a third-party guide advises staying below about 400 or results get unpredictable. `--oref` outputs are not compatible with Vary Region, Pan or Zoom Out. Status in V8: a V8.1 guide lists `--oref`/`--ow` as supported, while one source claims the V8.2 Edit Model replaces Omni Reference and Character Reference. Neither claim could be verified officially. — [Midjourney Docs: Omni Reference](https://docs.midjourney.com/hc/en-us/articles/36285124473997); [Midjourney update: Omni Reference](https://updates.midjourney.com/omni-reference-oref/); [evolink: Midjourney V8.1 prompt guide](https://evolink.ai/en/api-manual/image-series/midjourney/midjourney-v8-1-prompt-guide); [blakecrosley Midjourney 8.1 guide](https://blakecrosley.com/en/guides/midjourney); [seedance2.so: Midjourney V8 character consistency](https://seedance2.so/blog/midjourney-v8-character-consistency) — **conflict unresolved**
- **DATED technique flag:** `--cref` / `--cw` (Midjourney V6 character reference) is reported as not supported in V7+, where `--oref` replaces it. Prompts that still use `--cref --v 7` (e.g. Selfie Lab's) are suspect. — [flick.art](https://flick.art/blog/img2img-consistent-character/midjourney); [Selfie Lab](https://selfielabstudio.com/blog/midjourney-v7-character-sheet-prompts-full-guide-20260223)

### Inferences
- **[synthesized] Fix-it follow-up prompts:**
  - Drift: "Regenerate panel [N] only. Match the face in Image 1 exactly — same eye shape, nose, jawline, skin tone. Keep everything else identical."
  - Outfit mismatch: "In every panel the outfit must be identical: [list items, colours]. Fix panel [N] to match panel 1."
  - Garbled labels: generate the sheet with "no text", then add labels in an editor (Figma/Canva). Alternatively, keep labels to short uppercase words and use the Pro or "thinking" tiers.
  - Hands: keep arms relaxed at the sides in turnarounds (fewer visible fingers), or crop hands out of expression grids.
- **Model notes as of late 2026, synthesized from the sources above:** GPT Image (gpt-image-1.5/2) is strongest at following long instructions and multi-turn edits in ChatGPT. Nano Banana Pro / 2 is strongest for single-call grids, text, and 2K/4K output. Midjourney (`--oref`) is strongest for the look, but takes only one reference. Flux Kontext is good at single-change edits and weak on expressions. Seedream 4.x takes multiple references and many images per call, with conflicting reports on the reference cap.

### Gaps
- No systematic, sourced fixes for extra fingers or garbled text specific to 2026 models.
- No official 2026 Midjourney doc confirming `--oref` status in V8.x was retrievable.
- The search tool reported that Wikipedia lists GPT Image 2.5/2.6 releases after gpt-image-2; no prompting guidance for those versions was checked.
