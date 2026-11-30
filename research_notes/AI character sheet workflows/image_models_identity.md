# AI image models for keeping a real person's likeness consistent (as of 2026-11-30)

> **Method note for the report writer:** WebFetch was blocked for every external host in this session (budgetpixel.com, toonystory.com, updates.midjourney.com, techstackups.com all failed DNS). Every finding below therefore comes from **web-search result summaries/snippets**, not full-page reads. Numbers quoted from snippets should be treated as "reported by" the linked page, and spot-checked before publication. Many 2026 comparison posts are vendor blogs (they sell access to the models they rank); this is flagged per item.
>
> **Big picture on versions (late 2026):** The landscape moved a lot after the models named in the brief. GPT Image 1/1.5 → GPT Image 2 → **2.5 (Sep 8 2026)** → **2.6 (Nov 4 2026)**. Gemini 2.5 Flash Image ("Nano Banana", 2025) → Nano Banana Pro (Gemini 3 Pro Image, Nov 2025) → **Nano Banana 2** (Gemini 3.1 Flash Image, preview Feb 26 2026, GA May 28 2026) → **Nano Banana 2.1 (Oct 6 2026)**. Midjourney V7 → **V8 (alpha Mar 17 2026) → V8.1 → V8.2 (default Jul 24 2026)** with a new **Edit Model** replacing Omni/Character Reference. Flux Kontext → **FLUX.2** (multi-reference). Seedream 4.x → **Seedream 5.0 Lite (Feb 2026) / 5.0 Pro (Jul 2026)**. Anything about GPT Image 1/1.5, Gemini 2.5 Flash Image, Flux Kontext, Seedream 4.x and Midjourney --cref is now **superseded**.

---

## 1. Midjourney: Omni Reference, Character Reference, V7/V8 status — how well does it handle a real person's face?

### Takeaway
Midjourney is the weakest of the major options for faithful *real-person* likeness. Omni Reference (`--oref`/`--ow`) still runs only on V7, even though V8.x has been the default since mid-2026. V8.2's new Edit Model (up to 4 reference images) officially replaces Omni Reference, Character Reference and Retexture, but no source tests it on real photos. Creators describe Midjourney faces as "approximate, not identical". It's best treated as a tool for stylized or aesthetic interpretation, not identity lock.

### Cited Findings
- **Version timeline:** V8.0 alpha opened Mar 17 2026. V8.1 followed on Apr 14 and became default Jun 10. V8.2 became default Jul 24 2026 — [Midjourney V8 timeline summaries: aiformortals](https://www.aiformortals.co/blog/midjourney-v8); [felloai V8 review](https://felloai.com/midjourney-v8-1-review/); [pixmind V8.2](https://www.pixmind.io/posts/midjourney-v8-2-release); [scriptbyai timeline](https://www.scriptbyai.com/midjourney-timeline/)
- **Omni Reference on V8:** Midjourney's Omni Reference doc says it is compatible with V7. On V8 the compatibility chart marks it "Uses V7", so you give up V8 rendering to use it — [Midjourney Docs: Omni Reference](https://docs.midjourney.com/hc/en-us/articles/36285124473997); [blakecrosley Midjourney 8.x guide](https://blakecrosley.com/guides/midjourney)
- A Midjourney update says V7 omni-reference is "available to use while we finish training the improved version for V8". No release date for a V8-native oref was found — [Midjourney update: V8.1 default](https://updates.midjourney.com/v8-1-is-now-the-default-model) (snippet only)
- Guidance from a V8.2-era guide: "Use V7 when preserving a referenced person, object, vehicle, or creature is the controlling requirement" — [blakecrosley guide](https://blakecrosley.com/guides/midjourney)
- **Edit Model (V8.2):** It replaces Omni Reference, Character Reference and Retexture, and reportedly generates from up to 4 reference images. It does instruction-based editing, multi-image reference, inpainting and outpainting, and opened to everyone Aug 27 2026 — [pixmind V8.2](https://www.pixmind.io/posts/midjourney-v8-2-release); [aiformortals](https://www.aiformortals.co/blog/midjourney-v8). The old `docs.midjourney.com/docs/character-reference` URL now resolves to a page titled "Edit Model" — [Midjourney Docs](https://docs.midjourney.com/docs/character-reference)
- **Real faces:** At launch, Omni-Reference was said to work with human and non-human subjects — [The Decoder](https://the-decoder.com/midjourney-expands-image-control-with-omni-reference-tool/). The older `--cref` (launched March 2024) was "best suited for characters created using Midjourney images" rather than photos of real people, which "could be distorted" — [PetaPixel, Mar 2024](https://petapixel.com/2024/03/12/you-can-now-recreate-the-same-character-across-different-ai-images-on-midjourney)
- A practitioner guide says Midjourney faces are "approximate, not identical". For a named real person, or anything compared side by side with a photograph, "expect visible variance and budget for editing" — [blakecrosley guide](https://blakecrosley.com/guides/midjourney)
- No 2026 independent benchmark found in this session put Midjourney near the top for identity fidelity. The 2026 comparison roundups surfaced name Nano Banana, GPT Image, FLUX.2, Seedream, Ideogram Character and Runway instead — [linocut multi-reference roundup](https://linocut.ai/blogs/multi-reference-ai-image-models/); [renderreport](https://renderreport.com/blog/best-ai-image-generators-character-consistency); [genimagepro](https://genimagepro.com/blog/best-ai-model-face-consistency)
- **Access:** I found no official public Midjourney API in the sources. Use is via midjourney.com and Discord — [aiformortals](https://www.aiformortals.co/blog/midjourney-v8) (pricing/access discussion)

### Inferences
- For a character sheet of *yourself*, Midjourney is a **style layer**, not an identity layer. A workable pattern is to generate the identity-faithful sheet in another model, then use Midjourney (`--sref`, moodboards/personalization, or the Edit Model) for a stylized pass. `--oref` on V7 can carry a rough likeness, but you lose V8 quality.
- The lack of an official API rules Midjourney out for automated pipelines.

### Gaps
- Real-face fidelity of the V8.2 Edit Model: no test or review found.
- Current details on personalization profiles, moodboards and `--sref` in V8.x (codes, limits): not covered by the sources retrieved.
- Midjourney's policy on uploading photos of real or private people: no source found.
- Current Midjourney subscription prices were not confirmed in this session.

---

## 2. OpenAI image models (GPT Image 1 → 1.5 → 2 → 2.5 → 2.6; ChatGPT Images)

### Takeaway
OpenAI's current models, **GPT Image 2.5 (Sep 8 2026)** and **GPT Image 2.6 (Nov 4 2026)**, each ship as a fast "Flare" and a precise "Sunburst" variant. They lead the public image-edit leaderboards in late 2026, including a portraits sub-board. They accept up to 16 reference images, and ChatGPT now supports stored, reusable reference pictures. One vendor test (October 2026) rated GPT Image 2.5 among the closest to a reference face. Multi-face scenes remain a known weak spot. API access is direct (OpenAI and Azure) and through OpenRouter and fal.

### Cited Findings
- **GPT Image 1.5 (superseded):** OpenAI said the API version had "all the same improvements as ChatGPT Images" and was stronger at image preservation and editing than GPT Image 1 — [OpenAI: new ChatGPT Images](https://openai.com/index/new-chatgpt-images-is-here/); [GPT-Image-1.5 model doc](https://developers.openai.com/api/docs/models/gpt-image-1.5.md). The API exposes `input_fidelity`; with high fidelity, "the first five input images" get higher-fidelity preservation, which is relevant for faces — [OpenAI cookbook 1.5 prompting guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide); [RunComfy API page](https://www.runcomfy.com/models/openai/gpt-image-1-5/api)
- 1.5 billing complaint: a developer reported being charged for `input_fidelity: "high"` without sending the parameter — [OpenAI community thread](https://community.openai.com/t/gpt-image-1-5-rolling-out-in-the-api-and-chatgpt/1369443?page=2)
- Older identity complaints (gpt-image-1 era): with the same prompt and photo, the API gave "faces distorted, identity retention poor" compared with ChatGPT — [OpenAI community](https://community.openai.com/t/difference-in-image-quality-between-chatgpt-and-api/1355388). Faces "subtly but clearly change" in multi-person group edits — [OpenAI community: identity preservation failure](https://community.openai.com/t/critical-identity-preservation-failure-in-multi-person-image-upscaling-and-composition/1372983)
- **GPT Image 2.5 / ChatGPT Images 2.5:** Released Sep 8 2026 as two API models (a fast default and a slower precise-editing one). It reportedly accepts **up to 16 reference images per edit**. It is "better at preserving the subjects in reference photos, so familiar faces and objects carry through into new settings" — [DataNorth](https://datanorth.ai/news/openai-launches-chatgpt-images-2-5); [Picsart model page](https://picsart.com/ai-models/gpt-image-2-5/); [ImagineArt overview](https://www.imagine.art/insights/gpt-image-2-5-overview); [OpenAI: introducing ChatGPT Images 2.5](https://openai.com/ja-JP/index/introducing-chatgpt-images-2-5/)
- Wikipedia's GPT Image article notes a weakness with **multiple faces** — [Wikipedia: GPT Image](https://en.wikipedia.org/wiki/GPT_Image)
- **GPT Image 2.6 / Images 2.6:** Released **Nov 4 2026** for ChatGPT, Codex and the API. It is about 50% faster, with two API models: **GPT-Image-2.6 Flare** (fast iteration, roughly 6s at low quality) and **GPT-Image-2.6 Sunburst** (detail, "more consistent edits"). New features include animated GIFs and **stored/reusable reference pictures** in ChatGPT. Per-token pricing reportedly matches 2.5. It is available on all ChatGPT tiers — [OpenAI: introducing Images 2.6](https://openai.com/index/introducing-images-2-6/); [aicatchup](https://aicatchup.com/news/openai-chatgpt-images-2-6); [BetaNews](https://betanews.com/article/chatgpt-images-gifs-faster-generation/); [nocode.mba tracker](https://www.nocode.mba/ai-release-tracker/releases/images-2-6)
- **Leaderboards:** The LMArena single-image edit board (snapshot Nov 16 2026, 64 models, about 32M votes) ranks **GPT-Image-2.5 Sunburst #1 (1,519)**, 35 points clear, listed at about $0.05/image. Next are GPT-Image-2.5 Flare (1,484), GPT-Image-2.6 Sunburst Medium (1,481), MAI-Image-2.7 (1,475) and GPT-Image-2 Medium (1,462) — [LMArena Image Edit](https://lmarena.ai/leaderboard/image-edit). The arena.ai **portraits** edit board has an OpenAI entry at #1 (1521±14, 2,445 votes), but the snippet did not name the model — [arena.ai portraits](https://arena.ai/leaderboard/image-edit/portraits). Artificial Analysis also puts GPT Image 2.5 Sunburst (max) #1 on editing, though another AA post says MAI-Image-2.6-Preview leads an overall board — [Artificial Analysis editing](https://artificialanalysis.ai/image/leaderboard/editing)
- A face-consistency test (BudgetPixel, October 2026) found **GPT Image 2.5 and Seedream 5.0 Pro** stayed nearest the reference face, with Nano Banana 2.1 and "FLUX 3" close behind. BudgetPixel sells access to these models, and the search tool couldn't verify "FLUX 3" — [BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai) (snippet only)
- **API access:** OpenAI API; Azure AI Foundry catalog (gpt-image-1.5 listed) — [Azure AI catalog](https://ai.azure.com/catalog/models/gpt-image-1.5); OpenRouter's unified Image API lists GPT Image 2.5 Sunburst among top models — [OpenRouter image models](https://openrouter.ai/collections/image-models); fal.ai pay-per-use (lists GPT Image 2) — [fal.ai best text-to-image APIs 2026](https://fal.ai/learn/tools/best-text-to-image-apis-2026)

### Inferences
- For **photoreal self-likeness by editing a real photo** ("put me in X outfit/scene"), GPT Image 2.5/2.6 Sunburst is the safest default in late 2026. It tops the human-preference edit and portrait boards, takes many references, and is first-party API accessible.
- Use Sunburst for final sheet panels and Flare for fast iteration. Expect drift with several faces in one frame.
- ChatGPT's stored reference pictures (2.6) make it the easiest no-code way to keep reusing "me" across sessions.

### Gaps
- Official per-image API prices for 2.5/2.6 Flare and Sunburst were not confirmed (only the arena's ~$0.05 figure). Whether `input_fidelity` still exists in 2.5/2.6 was not confirmed.
- OpenAI's real-person policy is unclear (see section 7). Reports conflict.
- No independent face-similarity metric (e.g., ArcFace cosine) found for GPT Image 2.5/2.6.

---

## 3. Google Gemini image models (Nano Banana → Nano Banana Pro → Nano Banana 2 → 2.1)

### Takeaway
Google's line offers the most explicit, documented **multi-character** limits and the cheapest frontier pricing. **Nano Banana Pro** (Gemini 3 Pro Image, Nov 2025) keeps resemblance for up to 5 characters. **Nano Banana 2.1** (Oct 6 2026, the current default, half the price of NB2) is documented for up to 4 characters plus up to 10 high-fidelity object images. Google itself says consistency "may not always get it right", and small faces are a weak point. Many creators treat it as the go-to zero-shot tool from one photo.

### Cited Findings
- **Nano Banana Pro** (gemini-3-pro-image-preview) was covered as "the best available image generation model" on Nov 20 2025 — [Simon Willison, 2025-11-20](https://simonwillison.net/2025/Nov/20/nano-banana-pro/). Google's model page cites "consistency and resemblance of up to five characters and the fidelity of up to fourteen objects". Firebase docs list "up to 6 images of objects with high-fidelity and up to 5 images of characters" — [DeepMind: Gemini 3 Pro Image](https://deepmind.google/models/gemini-image/pro/); [Firebase AI Logic docs](https://firebase.google.com/docs/ai-logic/generate-images-gemini)
- Google's caveats: "The model excels at character consistency, but it may not always get it right." It "can still struggle with small faces." Blending multiple images or making major lighting changes "may sometimes produce unnatural results" — [DeepMind: Gemini 3 Pro Image](https://deepmind.google/models/gemini-image/pro/)
- A developer forum thread reports NB Pro ignoring both the prompt and the reference images, plus unreliable delivery — [Google AI dev forum](https://discuss.ai.google.dev/t/nano-banan-pro-ignoring-prompt-and-reference-images/112781.md)
- **Nano Banana 2** (Gemini 3.1 Flash Image): preview Feb 26 2026, GA May 28 2026. Standard API prices were about $0.045 (512px), $0.067 (1K), $0.101 (2K) and $0.151 (4K), with Batch about half — [infro.io](https://infro.io/blog/nano-banana-pro-and-nano-banana-2-api-pricing-cost-per-image); [Bloomberg, Feb 26 2026](https://www.bloomberg.com/news/articles/2026-02-26/google-unveils-faster-version-of-viral-ai-image-tool-nano-banana). Reference limits are reported inconsistently: 14 per request in one source, 10 object refs in another (with Pro handling character refs), and 6 in a third — [swapbiswas](https://swapbiswas.com/blog/nano-banana-2-vs-pro/); [Runway dev: NB2 API](https://dev.runwayml.com/learn/nano-banana-2-api); [mcplato](https://mcplato.com/en/blog/nano-banana-2-masterclass/E01-from-lora-to-zero-training/). Each input image reportedly costs about 1,120 tokens — [modellix](https://www.modellix.ai/blog/nano-banana-2-price)
- **Nano Banana 2.1:** Released **Oct 6 2026** in the Gemini app, Search AI Mode, Google Ads and the developer tools. It claims better "subject consistency" and mask-based editing, at **$30/M image tokens vs $60 for NB2** (about $0.034 per 1K image) — [TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/); [Decrypt](https://decrypt.co/380257/google-launches-nano-banana-2-1); [tech-insider](https://tech-insider.org/nano-banana-2-1-launches-halves-image-price-2026/). Gemini 3.1 Flash Image is scheduled for shutdown (earliest Oct 29) with NB 2.1 as the replacement — [runtimewire](https://runtimewire.com/article/google-nano-banana-2-1-image-model). *Conflict:* one source calls 2.1 an update to Gemini 3.1 Flash Image, another says it is built on "Gemini 3.6 Flash" — [letsdatascience](https://letsdatascience.com/news/google-rolls-out-nano-banana-21-image-model-c6ac3b89)
- NB 2.1 limits: Gemini API docs say it keeps "character resemblance for up to 4 characters and object fidelity for up to 10 objects". Firebase lists 10 high-fidelity object images and 4 character images. Some older snippets say 14 objects — [Gemini API image-generation docs](https://ai.google.dev/gemini-api/docs/image-generation); [Firebase AI Logic](https://firebase.google.com/docs/ai-logic/generate-images-gemini)
- **Creator sentiment:** "If you only have one reference photo of your subject, use Google's Nano Banana" — [gregpreece test](https://gregpreece.com/articles/higgsfield-ai-vs-nano-banana-i-tested-which-beats-identity-drift). In that head-to-head, Nano Banana won on skin texture and close-up detail but drifted more than Higgsfield Soul ID in heavy costume scenes such as armor — same source. Several 2026 roundups name NB2 the best all-rounder, and one says it handles up to 5 characters per image — [linocut](https://linocut.ai/blogs/multi-reference-ai-image-models/); [mage.space](https://blog.mage.space/article/best-ai-image-generators-consistent-characters-2026/392f47f0-6619-4021-9b07-ba3ed8c86ba8)
- A vendor LoRA benchmark (FlyMy.AI, self-promotional) scored identity fidelity at FlyMy LoRA 0.85, fal.ai Flux LoRA 0.81 and Nano Banana 0.69 — [FlyMy.AI](https://flymy.ai/blog/flux-lora-training-flymyai-vs-fal-ai-vs-nanobanana/)
- **API access:** Google AI Studio / Gemini API, Vertex, Firebase AI Logic, OpenRouter (NB2 and NB2.1 among top listed), fal.ai (NB2 and NB Pro) — [Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation); [OpenRouter image models](https://openrouter.ai/collections/image-models); [fal.ai guide](https://fal.ai/learn/tools/best-text-to-image-apis-2026)

### Inferences
- For **multi-character scenes** (you plus friends or family as characters), Nano Banana Pro (5 characters) or NB 2.1 (4) is the only option with documented per-character limits. Each person's photos still need to be clean, well-lit faces.
- For **API automation at volume**, NB 2.1 is the cost leader among frontier models (about $0.034 at 1K, Batch about half).
- Zero-shot models regenerate identity from references on every call, so drift accumulates over long iterative edit chains. Re-feed the original photos each call instead of editing an edit.

### Gaps
- Exact current per-request input-image cap for NB 2.1 (10 vs 14) and whether the "character images" slot is separate from object slots in the API.
- Whether Nano Banana Pro is still served or has a newer "Pro" successor as of Nov 2026: not established.
- Google's policy on photoreal edits of uploaded real people (beyond refusing named public figures): not confirmed from primary docs.

---

## 4. Other options: FLUX.2 (BFL), Seedream 5.x / SeedEdit (ByteDance), Ideogram Character, Qwen-Image-Edit, Runway References, Higgsfield Soul ID, Krea, Leonardo, Freepik

### Takeaway
**FLUX.2** (successor to Flux Kontext) is the strongest open-weight option, with up to 10 references. **Seedream 5.0 Pro** (Jul 2026, up to 10 references) is a top face-fidelity contender in at least one test. **Ideogram Character** is the specialist for single-photo face locking, though identity comes mainly from face and hair. **Runway References** is favored for cinematic scene changes. **Qwen-Image-Edit** (Apache 2.0) is the most permissive license but reportedly drifts most on faces. **Higgsfield Soul ID** is a trained identity (20–80 photos) that holds likeness best in heavy-costume scenes. I found no 2026 data for Krea, Leonardo or Freepik.

### Cited Findings
- **FLUX.2 (BFL):** BFL's launch post says "Reference up to 10 images simultaneously with the best character / product / style consistency available today" — [BFL blog: FLUX.2](https://bfl.ai/blog/flux-2); [The Decoder](https://the-decoder.com/black-forest-labs-launches-flux-2-with-a-new-multi-reference-feature/). BFL docs give up to **8 via API** (Max/Pro/Flex) and up to 10 in the Playground — [BFL docs: FLUX.2 image editing](https://docs.bfl.ml/flux_2/flux2_image_editing); [The Rundown](https://www.therundown.ai/tools/flux-2). [dev] is a 32B open-weight model with about 6 references; [klein] supports up to 4 — [pixverse tech review](https://pixverse.blog/en/blog/flux-2-tech-review/); [note.com klein workflow](https://note.com/phroniloglab/n/n945a10d9e796?hl=en). Weights are on Hugging Face. API access is via BFL and launch partners — [The Decoder](https://the-decoder.com/black-forest-labs-launches-flux-2-with-a-new-multi-reference-feature/). A November 2026 guide rates FLUX.2 best for multi-reference character consistency — [renderreport](https://renderreport.com/blog/best-ai-image-generators-character-consistency). A FLUX.2 character-sheet workflow guide exists — [selfielabstudio](https://selfielabstudio.com/blog/flux2-multi-reference-build-seamless-character-sheets-20260218)
- "FLUX 3": one review says FLUX 3 is a separate BFL **video** family — [pixverse](https://pixverse.blog/en/blog/flux-2-tech-review/). A LoRA trainer README lists "FLUX.3 Image Klein" — [AcademiaSD LoRAlab](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio). BudgetPixel names "FLUX 3" among the closest face matches — [BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai). **Conflicting and unverified; no official BFL FLUX 3 image announcement was found.**
- **Seedream 5.0:** The Lite version reportedly launched Feb 2026 with up to 14 references (other listings say 10) — [scholarviz](https://scholarviz.com/blog/seedream-5-0-lite-complete-model-guide). **Seedream 5.0 Pro** is the flagship, with up to 10 reference images for character consistency, and is on Replicate — [Replicate: bytedance/seedream-5-pro](https://replicate.com/bytedance/seedream-5-pro). A ByteDance Seed blog post introducing 5.0 Pro is dated July 2026, as cited in [arXiv 2609.04151](https://arxiv.org/pdf/2609.04151). Vendor pages say the Lite Edit variant keeps "eyes, jawline, proportions, and skin tone" through style changes better than Seedream 4.5 Edit (marketing claim) — [WaveSpeedAI](https://wavespeed.ai/blog/posts/introducing-bytedance-seedream-v5-0-lite-edit-on-wavespeedai/); [eachlabs](https://www.eachlabs.ai/blog/bytedance-seedream-v5-lite-edit-explained). OpenRouter lists Seedream 5.0 Flash — [OpenRouter](https://openrouter.ai/collections/image-models). BudgetPixel ranks Seedream 5.0 Pro with GPT Image 2.5 as nearest the reference face — [BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai)
- **Ideogram Character:** Works from **one reference image**, with an auto-detected face and hair mask you can edit — [selfielabstudio](https://selfielabstudio.com/blog/ideogram-character-single-image-consistency-mastery-20260214); [fal.ai blog: Introducing Ideogram Character](https://blog.fal.ai/introducing-ideogram-character/). Identity comes "primarily" from face and hair, so body, wardrobe and accessories can drift — [The Rundown review](https://www.therundown.ai/tools/character). ShotKit found faces "largely faithful" from one studio photo and suggests keeping extra references — [ShotKit review](https://shotkit.com/ideogram-character-review/). A November 2026 guide names it best for single-reference face locking — [renderreport](https://renderreport.com/blog/best-ai-image-generators-character-consistency). It is on fal.ai — [fal.ai/ideogram](https://fal.ai/ideogram). The "90%+ consistency" claims are unverified
- **Runway Gen-4 References:** Carries characters into new environments and lighting "often from a single reference, with optional additional references", and is recommended for cinematic continuity — [genimagepro](https://genimagepro.com/blog/best-ai-model-face-consistency); [renderreport](https://renderreport.com/blog/best-ai-image-generators-character-consistency). Runway's developer site also hosts a Nano Banana 2 API — [dev.runwayml.com](https://dev.runwayml.com/learn/nano-banana-2-api). Note: ImagineArt's "Runway Reference" tool is a different, ChatGPT-based workflow — [ImagineArt help](https://help.imagine.art/creative-suite/image-tools/edit-image/runway-reference)
- **Qwen-Image-Edit / Qwen-Image 2.1:** Qwen-Image-2.1 is the best open model on LMArena's edit board, at about 90% of the frontier score (Nov 2026) — [LMArena](https://lmarena.ai/leaderboard/image-edit). A LoRA-trainer README says Qwen "drifts most from the face: expect a lower minimum likeness" and is Apache 2.0 — [AcademiaSD LoRAlab](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio) (author's own tool doc)
- **Open-source face adapters:** For local use, one guide recommends Flux with PuLID for face accuracy and SD with IP-Adapter — [BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai) (snippet)
- **Higgsfield Soul ID:** A trained identity using at least 20 and up to 80 photos, trained in about 3 minutes — [Higgsfield blog](https://higgsfield.ai/blog/tools-for-consistent-ai-characters); [syntx Soul 2.0 review](https://syntx.ai/blog/higgsfield-soul-review). In a head-to-head it held likeness better than Nano Banana in an armor scene, but it "mapped my Soul ID face onto every single person in a crowded scene" — [gregpreece](https://gregpreece.com/articles/higgsfield-ai-vs-nano-banana-i-tested-which-beats-identity-drift). There is also a comparison at [Aliteq](https://aliteq.com/higgsfield-soul-vs-nano-banana-2026)
- **Kling 4.0 (video):** Held the face best in a close-up video test — [BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai) (out of scope but useful if the sheet feeds video)
- **Microsoft MAI-Image-2.7** ranks #4 on the LMArena edit board — [LMArena](https://lmarena.ai/leaderboard/image-edit). No face-specific data was found

### Inferences
- **Flux Kontext is superseded by FLUX.2.** FLUX.2 [dev]/[klein] is the base for self-hosted or LoRA pipelines and the best open option for multi-reference character sheets.
- Seedream 5.0 Pro is an under-discussed but credible photoreal identity option with API access (Replicate).
- Ideogram Character suits a "one good headshot → many scenes" workflow, but you need outfit references to keep body and wardrobe consistent across a sheet.
- Higgsfield Soul ID's "face pasted on everyone" behavior makes it a poor fit for multi-character scenes, despite strong single-subject fidelity.

### Gaps
- **Krea, Leonardo (Character Reference / trained elements), Freepik character tools:** no 2026 sources were surfaced in the searches run. They need separate research.
- Runway Gen-4 Image / References current limits, price and API status: not confirmed.
- SeedEdit as a separate product in 2026: not found (likely folded into Seedream "Edit" variants; unverified).
- No primary ByteDance announcement page retrieved. Seedream 5.0 dates and limits come from third parties.

---

## 5. LoRA fine-tuning on your face vs zero-shot reference: is training still worth it in 2026?

### Takeaway
Zero-shot multi-reference models (GPT Image 2.5/2.6, Nano Banana 2.1/Pro, FLUX.2, Seedream 5) are now good enough for one-off scenes and short sheets from 1–5 photos. **Training still wins** when the same face must hold across many images, extreme costumes or styles, or long iterative edit chains. A September 2026 benchmark paper confirms identity degrades in in-context models under iterative edits, small faces and multiple subjects, while per-subject LoRA improves resemblance but varies across subjects and can cost image quality.

### Cited Findings
- arXiv 2609.04151 (Sep 2026), "Persistent Identity Preservation in Generative Image Models", reports that image quality and instruction-following don't imply identity fidelity. It finds "identity degradation becomes more pronounced under iterative edits, small subject scales, severe image degradation, and multi-subject composition" — [arXiv abstract](https://arxiv.org/abs/2609.04151); [HTML](https://arxiv.org/html/2609.04151v1)
- Per the authors' company blog (Phota, self-reported): in-context models keep visual quality but drift in identity, while LoRA improves resemblance at the cost of quality. Their "persistent identity" approach improved identity preservation by "up to 49%". Across about 1,000 pairwise judgments it beat in-context and LoRA baselines — [Phota Labs blog](https://www.photalabs.com/blog/identity-preservation-benchmark)
- Higgsfield's view: locking one specific person across a long series needs a trained identity (SD/Flux LoRA or Soul ID). For editing or propagating a look, reference tools like Nano Banana Pro fit better — [Higgsfield blog](https://higgsfield.ai/blog/tools-for-consistent-ai-characters); [Higgsfield: why your face keeps changing](https://higgsfield.ai/blog/Why-Does-Your-AI-Characters-Face-Keep-Changing)
- The opposite view: Segmind's "LoRA training for consistent character is dead" (about 15 months old, so it predates current models). It lists 5–50 images for LoRA vs 1–5 for Nano Banana — [Segmind blog](https://blog.segmind.com/lora-training-for-consistent-character-is-dead-2/)
- Photo counts: Soul ID uses 20–80 photos — [Higgsfield](https://higgsfield.ai/blog/tools-for-consistent-ai-characters). Generic LoRA uses 5–50 — [Segmind](https://blog.segmind.com/lora-training-for-consistent-character-is-dead-2/)
- A vendor benchmark of identity fidelity: FlyMy Flux LoRA 0.85, fal.ai Flux LoRA 0.81, Nano Banana zero-shot 0.69. It is self-promotional, but directionally favors LoRA — [FlyMy.AI](https://flymy.ai/blog/flux-lora-training-flymyai-vs-fal-ai-vs-nanobanana/)
- Head-to-head: Soul ID (trained) held identity better in an armor scene, while Nano Banana won on skin texture — [gregpreece](https://gregpreece.com/articles/higgsfield-ai-vs-nano-banana-i-tested-which-beats-identity-drift)
- Current open LoRA targets include Qwen-Image 2.1, FLUX.2 Klein 9B, Krea 2, Z-Image and more, trainable on 4–8 GB VRAM. The same README notes Qwen has the lowest face likeness of its set — [AcademiaSD LoRAlab](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio)
- Another 2026 paper targets "holistic identity" (body and hair, not just face) — [arXiv 2607.25622](https://arxiv.org/html/2607.25622)

### Inferences
- **Decision rule:** Zero-shot is enough when you have 1–5 good photos, need fewer than about 20 images, the style stays near photoreal or moderately stylized, and there is one subject per frame. Train (Flux.2 LoRA on fal/Replicate, Soul ID, Astria-type services) when you need 50+ images, heavy stylization (anime, armor, fantasy makeup), a **self-hosted or open-weight pipeline**, or a face that must not drift across a long project.
- **Photo set for training** (synthesized from the counts above; best practice, not from a single source): 15–30 varied, sharp photos covering front, three-quarter and profile angles; varied lighting and expressions; a few full-body shots; no sunglasses or heavy filters; only you in frame. The same set doubles as the reference pool for zero-shot calls.
- Hybrid workflow: generate the character sheet zero-shot with a top model, curate the best 20–30 outputs plus real photos, then train a LoRA on that set for long-run consistency.

### Gaps
- Current pricing and photo guidance for fal.ai / Replicate Flux.2 LoRA trainers and Astria: not retrieved (WebFetch blocked; search did not surface it).
- No independent (non-vendor) 2026 ArcFace-style benchmark comparing LoRA vs GPT Image 2.5/NB 2.1 found.

---

## 6. API accessibility for building an automated tool

### Takeaway
Every top identity-capable model except Midjourney has a pay-per-use API by late 2026. OpenAI (direct or Azure), Google (AI Studio, Vertex, Firebase), BFL (direct) and ByteDance (via Replicate and others) are all covered. Aggregators like **OpenRouter** (unified Image API, 30+ models) and **fal.ai** let one integration reach most of them.

### Cited Findings
- **OpenRouter:** It launched a unified Image API (`POST /api/v1/images`) covering 30+ models. Listed models include Nano Banana 2, Nano Banana 2.1, GPT Image 2.5 Sunburst and Seedream 5.0 Flash (rankings are by usage, not quality) — [OpenRouter: Unified Image API](https://openrouter.ai/blog/announcements/image-api/); [OpenRouter image models](https://openrouter.ai/collections/image-models); [OpenRouter docs: list image models](https://openrouter.ai/docs/api/api-reference/images/list-image-generation-models.md)
- **fal.ai:** Pay-per-use with no fixed costs. GPT Image 2, Nano Banana 2 and Nano Banana Pro are listed as the top text-to-image APIs (June 2026), and Ideogram Character is hosted — [fal.ai 2026 API guide](https://fal.ai/learn/tools/best-text-to-image-apis-2026); [fal.ai/ideogram](https://fal.ai/ideogram)
- **Replicate:** Hosts Seedream 5.0 Pro — [Replicate](https://replicate.com/bytedance/seedream-5-pro)
- **Azure AI Foundry:** Lists gpt-image-1.5 — [Azure AI catalog](https://ai.azure.com/catalog/models/gpt-image-1.5)
- **Google:** Gemini API, AI Studio, Vertex and Firebase AI Logic. NB 2.1 is about $0.034 per 1K image, with Batch about half — [Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation); [TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/)
- **BFL:** Direct FLUX.2 API (8 references) plus open weights — [BFL docs](https://docs.bfl.ml/flux_2/flux2_image_editing)
- **Midjourney:** No official API found in these sources.

### Inferences
- For a prototype, OpenRouter or fal gives model-swappability, so you can A/B GPT Image 2.6 Sunburst vs NB 2.1 vs Seedream 5 Pro on the user's own face. For production, go direct to OpenAI or Google for price, quotas and data terms.
- Reference-image token costs add up (NB2 is about 1,120 tokens per input image), so cache a small canonical reference set (3–5 photos) rather than sending 14.

### Gaps
- Whether GPT Image 2.6 and Nano Banana 2.1 are on fal/Replicate yet; current official per-image prices for GPT Image 2.5/2.6.

---

## 7. Likeness and safety policies: who restricts uploading real faces or public figures?

### Takeaway
The common rule across providers is no photoreal depictions of identifiable real people without consent, and refusal of named public figures. Editing **your own photo** is generally allowed and is actively marketed: OpenAI touts "familiar faces" and stored reference pictures, and Google ships multi-character consistency. Primary policy pages were not retrieved in this session, and one blog claim that OpenAI blocks photo-to-art transformations conflicts with OpenAI's own feature announcements.

### Cited Findings
- A guide reports OpenAI Service Terms (updated Jun 12 2026) forbid using image features to reproduce anyone's likeness "without express consent and all necessary rights" — [aipinmaker policy comparison](https://aipinmaker.com/blog/ai-image-generator-content-policies-2026) (secondary)
- A Medium post claims OpenAI ended "direct photo-to-art transformations" of real people — [Medium](https://codewithvamp.medium.com/no-more-photo-to-art-transformations-openais-image-rules-just-changed-8aa373c6d89a). **This conflicts with** OpenAI's GPT Image 2.5 and 2.6 launches, which promote preserving "familiar faces" from reference photos and add reusable reference pictures — [DataNorth](https://datanorth.ai/news/openai-launches-chatgpt-images-2-5); [OpenAI Images 2.6](https://openai.com/index/introducing-images-2-6/). The claim is likely outdated or narrow (possibly about third parties or public figures). Unverified.
- Gemini and GPT Image "decline most prompts naming real public figures outright". Grok historically allowed more latitude and has tightened through 2025–26 — [aipinmaker](https://aipinmaker.com/blog/ai-image-generator-content-policies-2026)
- Legal context: NO FAKES Act of 2026 (S. 4591) introduced May 20 2026 and cleared Senate Judiciary in June 2026, not law. Tennessee's ELVIS Act covers likeness. New York requires disclosure in AI-generated ads showing synthetic people — [aipinmaker](https://aipinmaker.com/blog/ai-image-generator-content-policies-2026); [overs.studio guide](https://www.overs.studio/guides/ai-images-of-real-people)
- Higgsfield's Soul ID is built for training on your own face (20–80 photos) — [Higgsfield](https://higgsfield.ai/blog/tools-for-consistent-ai-characters)

### Inferences
- A self-likeness tool should build in a consent attestation ("this is me / I have rights") and block named public figures. That matches provider terms and the direction of the law.
- Expect occasional false-positive refusals on photoreal edits of real faces from OpenAI and Google. Keep a fallback model, such as FLUX.2 or Seedream, in the pipeline.

### Gaps
- Primary policy text from OpenAI usage policies, Google Gemini API prohibited-use policy, Midjourney ToS and BFL/ByteDance terms was not retrieved (WebFetch blocked). Needs verification before publication.

---

## 8. Ranked recommendation by use case (synthesis, as of 2026-11-30)

### Takeaway
No single model wins everything. **GPT Image 2.5/2.6 Sunburst** leads for photoreal self-likeness edits. **Nano Banana Pro / 2.1** leads multi-character scenes and cost. **FLUX.2 (plus optional LoRA)** leads open and stylized pipelines. Midjourney serves aesthetics, not identity. Test with your own face: the 2026 roundups disagree and many are vendor-written.

### Cited Findings
- Roundups disagree on the winner. NB2 is named best all-rounder, FLUX.2 best multi-reference, Ideogram Character best single-reference and Runway best cinematic — [linocut](https://linocut.ai/blogs/multi-reference-ai-image-models/); [renderreport](https://renderreport.com/blog/best-ai-image-generators-character-consistency); [ropewalk](https://ropewalk.ai/blog/best-ai-tools-for-character-consistency-2026); [thedaringcreatives](https://www.thedaringcreatives.com/ai-image-consistency/)
- Human-preference edit and portrait boards favor OpenAI GPT Image 2.5/2.6 (Nov 2026) — [LMArena](https://lmarena.ai/leaderboard/image-edit); [arena.ai portraits](https://arena.ai/leaderboard/image-edit/portraits)

### Inferences (ranked)
**A. Photoreal self-likeness (you, from 1–5 photos, new scenes and outfits)**
1. GPT Image 2.5 / 2.6 **Sunburst**: top of edit and portrait arenas, up to 16 references, stored references in ChatGPT.
2. Seedream 5.0 Pro: rated nearest the reference face in a vendor test, up to 10 references, on Replicate.
3. Nano Banana 2.1 / Pro: excellent skin and texture detail and cheap, but more drift reported in heavy transformations.
4. Trained identity (Flux.2 LoRA or Higgsfield Soul ID) when you need 50+ consistent images.

**B. Stylized / cartoon / anime version of yourself (character sheet)**
1. FLUX.2 multi-reference, or a **Flux.2 LoRA trained on your face** plus a style LoRA or style prompt. Training is most worthwhile here because heavy stylization is where zero-shot identity drifts most.
2. GPT Image 2.6 / Nano Banana Pro for zero-shot stylization from photos. Feed the original photos every call and include a front, side and three-quarter turnaround request.
3. Midjourney V8.2 (Edit Model, `--sref`, personalization) for aesthetics, or V7 `--oref` for rough likeness. Expect approximate faces.
4. Ideogram Character for quick single-photo stylized variants (watch wardrobe and body drift).

**C. Multi-character scenes (you plus other real people)**
1. Nano Banana Pro (documented up to 5 characters) or Nano Banana 2.1 (up to 4).
2. GPT Image 2.5/2.6 (many references, but a known multi-face weakness).
3. FLUX.2 (8–10 references).
4. Avoid Higgsfield Soul ID here: it pastes your face onto everyone.
   - Note: every model degrades with more subjects and smaller faces (arXiv 2609.04151). Composite in passes, or inpaint each face, for best fidelity.

**D. API automation (building a tool)**
1. Google Gemini API, Nano Banana 2.1: cheapest frontier model (about $0.034/1K, Batch about half), documented multi-character limits, Vertex for enterprise.
2. OpenAI API, GPT Image 2.6 Flare (iteration) and Sunburst (finals): highest quality, also on Azure.
3. OpenRouter Image API or fal.ai as an abstraction layer for A/B testing and fallback (Seedream 5, FLUX.2, Ideogram Character).
4. FLUX.2 [dev]/[klein] self-hosted, or a LoRA via fal/Replicate, when you need control, no per-call refusals, or on-prem.
   - Not Midjourney (no official API).

### Gaps
- No independent, face-similarity-metric benchmark of GPT Image 2.6 vs NB 2.1 vs Seedream 5.0 Pro vs FLUX.2 on *real user photos* was found. The rankings above combine arena preference data, vendor tests and creator anecdotes.
- Krea, Leonardo and Freepik were not assessed (no sources surfaced).
