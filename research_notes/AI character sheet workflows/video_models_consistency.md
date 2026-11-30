# AI Video Models for Consistent Character (Real-Person Likeness) Across Shots — state as of 2026-11-30

> Research method note: 19 web searches/fetches. Several primary/independent domains could NOT be fetched from this sandbox (artificialanalysis.ai, wikipedia.org, melius.com, teamday.ai, creativeclaw.co all failed DNS under the session network allowlist), so many findings rely on search-result summaries of those pages plus secondary blogs. Vendor/affiliate blogs dominate this space; treat specific numbers (reference-image caps, prices) as approximate and verify on vendor pages before publishing. Superseded versions are flagged inline.

## 1. Landscape and leaderboard: which models lead overall and on character consistency (late 2026)?

### Takeaway
The late-2026 front-runners for holding a character's identity across shots are ByteDance Seedance 2.x/2.5 and Kling 3.0 (with its Elements/Omni reference system); Google has replaced Veo with the Gemini Omni family (Veo 3.1 still sold), OpenAI Sora has been discontinued, and on the Artificial Analysis arena Sand.ai's MAGI-2 and Seedance 2.5 lead image-to-video while Alibaba's (closed-weight) Wan 3.0 leads text-to-video.

### Cited Findings
- Artificial Analysis Video Arena v2.1: as of 2026-11-25, Sand.ai MAGI-2 ranked #1 on image-to-video, statistically tied with Dreamina Seedance 2.5; press reported MAGI-2 at 1,165 Elo (with audio), the AA page showed MAGI-2 1163 vs Seedance 2.5 1158 — [Dataconomy](https://dataconomy.com/2026/11/26/sandais-magi-2-tops-video-ai-rankings-at-one-seventh-the/); [Crypto Briefing](https://cryptobriefing.com/sand-ai-magi-2-image-to-video-price/); [AA I2V leaderboard](https://artificialanalysis.ai/video/leaderboard/image-to-video)
- MAGI-2 reported as topping the board "at one-seventh the cost" of rivals — [Dataconomy](https://dataconomy.com/2026/11/26/sandais-magi-2-tops-video-ai-rankings-at-one-seventh-the/)
- Wan 3.0 leads AA-Video-T2V v2.1 at Elo 1175; Wan 3.0 also leads AA video-editing v1.1 (1197±10), followed by Gemini Omni Flash 1.2 (1166). AA rescaled scores in its v2.1 boards (since ~Sept 2026) so older Elo numbers are not comparable — [AA T2V](https://artificialanalysis.ai/video/leaderboard/text-to-video); [AA Video Editing](https://artificialanalysis.ai/video/leaderboard/video-editing)
- LMArena (separate platform) reportedly puts Google Gemini Omni 1.2 Flash first on its text-to-video board — [llm-stats / blind-vote leaderboard](https://llm-stats.com/leaderboards/best-ai-for-video-creation); [Newsference](https://newsference.com/c/aa-ai-video-model-leaderboard)
- Comparison blogs most often name Kling 3.0 as consistency leader (facial identity, clothing detail, scene continuity; Elements locks appearance across separate calls); Seedance 2.0/2.5 is the other frequent top pick — a Sept 2026 benchmark found Seedance 2.5 kept face and wardrobe most stable but was the most expensive tested — [The Brand Hopper hands-on of 8 models](https://thebrandhopper.com/learning-resources/best-ai-video-models-for-character-consistency/); [CreativeClaw benchmark](https://creativeclaw.co/benchmarks/character-consistency-models/); [Kavel](https://www.kavel.ai/blog/best-ai-video-generators-consistent-characters-2026); [Seeddance.io](https://www.seeddance.io/blog/best-ai-video-generators-character-consistency-2026)
- Veo 3.1 generally ranks behind Kling/Seedance on identity precision in these comparisons (one places it 3rd overall, closely followed by Seedance 2.0); Sora 2 was rated strongest for multi-character (5+) scenes but lower on overall consistency — [Longstories](https://longstories.ai/blog/best-ai-video-generators-for-consistent-characters); [Melius](https://www.melius.com/blog/best-ai-video-generators-consistent-characters); [Pixo](https://pixo.video/blog/ai-character-consistency)
- Runway Gen-4 is named by some sources as the leader for live-action-style characters; others place it lower — [Melius](https://www.melius.com/blog/best-ai-video-generators-consistent-characters); [Neural4D](https://blog.neural4d.com/comparisons/best-ai-video-generator-for-consistent-characters/)

### Inferences
- "Best at consistency" (subjective identity retention) and "best on arena" (general preference) are different axes; arena leaders (MAGI-2, Wan 3.0) have little creator-sourced evidence yet on reference-based identity, while Kling 3.0 and Seedance 2.x have the most creator testimony.
- Consistency rankings are mostly vendor/affiliate content (several published by tools that resell those models); no neutral, methodology-published face-identity benchmark (e.g., ArcFace similarity across shots) was found.

### Gaps
- Could not fetch AA pages directly to get full top-20 list, prices or snapshot dates; could not fetch the CreativeClaw benchmark methodology.
- No information found on MAGI-2's reference/character features, clip length or API routes.

## 2. Google Veo 3 / 3.1 and the Gemini Omni successor (Flow, Ingredients, first/last frame, audio)

### Takeaway
Veo 3.1 (Oct 2025) introduced "Ingredients to Video" (≈3 reference images of a person/character/product), first+last-frame interpolation and native audio in 4/6/8 s clips; at I/O on 2026-05-19 Google launched Gemini Omni (instead of a "Veo 4"), which takes text/image/audio/video references, outputs up to ~10 s with synced audio, and is now in Flow and the Gemini app — Veo 3.1 remains available on the API.

### Cited Findings
- Veo 3.1 released October 2025 — [Max-Productive](https://max-productive.ai/blog/google-veo-3-1-release/)
- Veo 3.1-specific controls: first–last frame interpolation and up to 3 "ingredient" reference images (not on Lite); one source says up to 4 — 3 is the more commonly reported number — [BuildFastWithAI](https://www.buildfastwithai.com/blogs/google-veo-3-1-ai-video-generator); [Vidirect](https://vidirect.org/models/veo-3-1)
- API parameter: `referenceImages`, up to three images of a person, character or product — [Fuser Veo 3.1 prompt guide](https://fuser.studio/articles/veo-3-1-prompt-guide)
- Clip lengths 4, 6 or 8 s; Gemini API pricing (most sources agree): Veo 3.1 $0.40/s at 720p & 1080p, $0.60/s at 4K; Veo 3.1 Fast $0.10/$0.12/$0.30; Veo 3.1 Lite $0.05 (720p)/$0.08 (1080p) — i.e. 8 s clip ≈ $0.40 (Lite 720p) to $4.80 (Standard 4K). No free tier on Gemini API; billed only on successful generation. An outlier source cites $0.50/s video-only and $0.75/s with audio (likely older Vertex launch pricing) — [Magic Hour](https://magichour.ai/blog/veo-3-pricing); [CloudZero](https://www.cloudzero.com/blog/veo-3-pricing/); [BenchLM](https://benchlm.ai/media-pricing/veo); [Layer3Labs](https://www.layer3labs.io/guides/veo-3-pricing)
- Gemini Omni announced at Google I/O 2026-05-19, framed as replacing Veo 4; first release "Gemini Omni Flash" — [Cinevva](https://app.cinevva.com/news/2026-05-19-google-io-gemini-omni); [OpusClip](https://www.opus.pro/blog/gemini-omni-released-multimodal-ai-video-model-explained)
- Omni inputs: text, images, audio and video; outputs video up to 10 s with synchronized audio; in Flow, 4–10 s outputs with character, avatar and audio references; Flow available to Google AI Plus/Pro/Ultra subscribers; rolled out to adult Google AI subscribers via the Gemini app and Flow — [Invideo Omni Flash guide](https://invideo.io/blog/gemini-omni-flash-guide/); [Scalevise](https://scalevise.com/resources/google-gemini-omni-flow-vids-video-creation/); [Roo guide](https://roo.beehiiv.com/p/gemini-omni-complete-guide-2026)
- Omni reference limits reported as up to 5 reference images or 1 reference video; Veo's 3-reference ceiling does not apply to Omni; one guide claims character and scene hold across 3–4 successive refinements. Sources conflict: some describe an Omni 1.1 Flash with a 3 s reference-video cap and voice references only, others refer to Omni 1.2 Flash as current — [Agentpedia](https://agentpedia.codes/blog/gemini-omni-complete-guide); [APIPass](https://apipass.dev/blogs/what-is-gemini-omni); [AI Business Weekly](https://aibusinessweekly.net/p/google-gemini-video)
- Veo not fully retired: Veo 3.1 still on Google Cloud pricing; Veo 3.1 Fast retains its own reference limits in Flow — [AI Business Weekly](https://aibusinessweekly.net/p/google-gemini-video); [Flow features reference (GitHub)](https://github.com/agbelemi/google-flow-scripting-skill/blob/main/reference/FLOW-FEATURES.md)
- Gemini Omni Flash 1.2 is #2 on AA video-editing board (1166) — [AA Video Editing](https://artificialanalysis.ai/video/leaderboard/video-editing)

### Inferences
- Superseded: Veo 3 (May 2025) → Veo 3.1 (Oct 2025) → Gemini Omni Flash (May 2026, 1.1/1.2 point updates). For a real person's likeness, Omni's audio/voice reference and video reference are the main upgrade over Veo 3.1 Ingredients (image-only, 3 refs, 8 s).
- Google's public-figure/real-person safety filters historically block some photoreal person references; expect occasional refusals on photos of real people (not verified for Omni in this research).

### Gaps
- Did not verify Omni API pricing or whether Omni is on the Gemini API/Vertex (vs. Flow/app only).
- Could not confirm Flow "Scenebuilder" current behavior under Omni (extend/jump-to with character carryover) from a primary source.

## 3. OpenAI Sora 2 cameos / characters

### Takeaway
Sora 2 (launched 2025-09-30 with app "cameos" for inserting yourself) is dead: OpenAI announced on 2026-03-24 that it is discontinuing the Sora app, sora.com and the Sora API; cameo/character likeness never reached the official API. Do not recommend Sora for new workflows.

### Cited Findings
- Sora 2 launched as an app with native sound and self-insertion "cameos"; API was "coming soon" at launch — [VentureBeat](https://venturebeat.com/ai/openai-debuts-sora-2-ai-video-generator-app-with-sound-and-self-insertion)
- OpenAI later added reusable characters and video stitching to Sora before shutdown — [Cloudspress](https://www.cloudspress.com/openai-added-reusable-characters-and-video-stitching-to-sora-but-the-app-is-now-discontinued/)
- 2026-03-24: OpenAI announced discontinuing Sora in the consumer app and API; iOS app, API and sora.com to shut; reasons not detailed (focus/compute); Sora team continues "world simulation research to advance robotics"; Disney work wound down — [Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app); [NPR](https://npr.org/2026/03/25/g-s1-115055/openai-pulls-the-plug-on-sora-the-viral-ai-video-app-that-sparked-deepfake-concerns); [CBS News](https://www.cbsnews.com/news/sora-ai-openai-discontinues); [Neowin](https://www.neowin.net/news/openai-to-shut-down-sora-app-and-apis-as-it-shifts-focus-to-coding-ai/)
- Secondary sources report the app/sora.com closed 2026-04-26 and the API was removed 2026-09-24 (calls return errors e.g. 410) — [Pandromeda](https://pandromeda.com/ai/sora-2-explained-price-access-and-why-it-was-shut-down); not confirmed from an OpenAI primary page
- Official API never supported Cameo character embedding — [Wentuo analysis](https://blog.wentuo.ai/en/sora-2-character-consistency-cameo-api-guide-2026-en.html); reseller claims of "cameo via API" (GrsAi) are unverified — [Medium/GrsAi](https://medium.com/@GrsAi.com/sora-2-api-integration-tutorial-just-0-08-6da6f52b39df)

### Inferences
- Cameo was the most frictionless "put myself in the video" feature of 2025 (consent-verified face+voice capture), and its loss pushes self-as-character workflows to Kling Elements (with voice binding), Seedance multimodal reference, Gemini Omni avatar/voice references, Higgsfield Soul ID, or avatar tools (HeyGen/Hedra).

### Gaps
- Exact shutdown dates come from secondary sources only.

## 4. Kling (2.x, O1, 3.0 / 3.0 Omni): Elements, start-end frames, lip sync, API

### Takeaway
Kling 3.0 (≈Feb 2026; Kuaishou) is the most frequently cited consistency leader: "Elements" are reusable character profiles from 2–4 images (or, in 3.0 Omni, a 3–8 s reference video) that can carry a bound voice, plus native audio with multilingual lip-sync and 3+ characters per scene; official API ≈$0.084–$0.168/s.

### Cited Findings
- Kling 3.0 released ~February 2026 as Kuaishou's 2026 flagship — [Jointellos](https://www.jointellos.com/blog/kling-3-ai-video-model-ecommerce-product-content-2026); [Videoconia](https://videoconia.com/blogs/kling-3-release)
- Elements = reusable character profiles from 2–4 reference images or a short reference video; video-based "Elements 3.0" (3–8 s clip) is Omni-only, standard 3.0 doesn't accept video reference — [Vidmuse 3.0 Omni review](https://vidmuse.ai/blog/kling-3-0-omni); [Morphic guide](https://morphic.com/resources/how-to/kling-3.0-guide); [AIVidPipeline element binding](https://aividpipeline.com/blog/kling-3-0-motion-control-guide-2026)
- Voice binding: when building an Element from stills you can upload ≥3 s of audio to extract a voice — [Vidmuse](https://vidmuse.ai/blog/kling-3-0)
- Native speech with lip-sync in five languages (zh, en, ja, ko, es); dialogue assigned per character in the prompt; 3+ characters per scene; multi-shot generation — [Vidmuse](https://vidmuse.ai/blog/kling-3-0); [Invideo](https://invideo.io/ai-models/kling-3/); [Atlas Cloud production guide](https://www.atlascloud.ai/blog/tips/advanced-kling-3-cinematic-video-tutorial)
- Official Kling API: Kling 3.0 720p $0.084/s silent, $0.126/s with native audio; 1080p $0.112/s and $0.168/s; 3.0 Omni (reference inputs) same unit rates, video input adds ~0.1 unit/s (unit = $0.14) — [Kling API pricing doc](https://kling.ai/document-api/pricing/base/video.md); [Atlas Cloud](https://www.atlascloud.ai/blog/tips/kling-ai-api-pricing)
- fal: Kling 3.0 Pro ≈$0.112/s silent, $0.168/s with audio; per-second serverless billing; T2V, I2V and motion-control endpoints; other aggregators list different rates (e.g., $0.224/$0.280) — [fal learn](https://fal.ai/learn/tools/how-to-use-kling-3-0-pro); [fal Kling 3](https://fal.ai/kling-3); [Picasso IA](https://blog.picassoia.com/cheapest-kling-3-0-api-pricing-compared); [Poyo](https://poyo.ai/models/kling-3-api)
- Kling also offers O1/O3 and Motion Control variants (cost analysis thread) — [HF forum](https://discuss.huggingface.co/t/kling-video-generation-cost-analysis-pricing-tiers-model-tradeoffs-and-production-cost-modeling-for-kling-3-0-o3-o1-and-motion-control/175107)

### Inferences
- Superseded: Kling 2.1/2.5 Turbo (2025) and O1 (late-2025 unified multimodal model) — 3.0/3.0 Omni is current; an "O3" variant is referenced but not detailed.
- Elements + bound voice is the closest replacement for Sora cameos for self-as-character in multi-shot work at low API cost.

### Gaps
- Max clip length for 3.0 not confirmed in fetched sources (commonly cited ~10–15 s; unverified). Start/end-frame support in 3.0 not directly confirmed in sources fetched.

## 5. ByteDance Seedance 2.0 / 2.5

### Takeaway
Seedance 2.0 (up to ~15 s, ≤12 mixed image/video/audio references) and Seedance 2.5 (2026-07-31; 30 s single-pass, native audio, up to 50 multimodal references, region editing) are top-tier for identity and arena preference; most expensive option in at least one benchmark.

### Cited Findings
- Seedance 2.0 on fal: Reference-to-Video endpoint described as the omni-modal option for character consistency; accepts reference images, videos and audio combined, max 12 files; Standard $0.3024/s, Fast $0.2419/s; video inputs 0.6× multiplier — [fal GitHub README](https://github.com/fal-ai/seedance-2.0-api)
- Other providers quote resolution-tiered prices (≈$0.30/s 720p, $0.68/s 1080p; ~$1.56/s 4K on fal per one table) — [Linkmodel](https://www.linkmodel.ai/blog/seedance-2-0-api-pricing-access); [BeatAPI](https://beatapi.io/blog/seedance-2-0-api-pricing); [iCreat](https://icreat.ai/blog/seedance-2-api-providers)
- Seedance 2.0 can include multiple cut shots holding character/scene consistency within a single ~15 s generation; but consistency across separate multi-shot generations "can be challenging" — [Atlas Cloud](https://www.atlascloud.ai/blog/ai-updates/seedance-2-0-api-complete-guide-to-multimodal-video-generation-2026); [AI Video Bootcamp](https://aivideobootcamp.com/blog/seedance-2-0-complete-guide-2026/)
- Seedance 2.5: ByteDance blog dated 2026-07-31; launched on Jimeng and Doubao; 30 s clip in one generation (2.0 max 15 s), multi-turn extension; images/video/audio refs together for character, product, environment, style, rhythm; up to 50 multimodal reference inputs; region-level editing; optimized skin/eye detail — [ByteDance Seed blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5); [The Decoder](https://the-decoder.com/bytedances-seedance-2-5-generates-30-second-video-clips-with-built-in-audio/); [TechNode](https://technode.com/2026/07/31/bytedance-launches-seedance-2-5-video-generation-model/); [Atlas Cloud what's new](https://www.atlascloud.ai/blog/guides/seedance-2.5-whatsnew)
- API: BytePlus ModelArk; public API access opened (BytePlus post dated 2026-08-06) — [BytePlus](https://byteplus.com/blog/dreamina-seedance2-5); [The Decoder](https://the-decoder.com/bytedances-seedance-2-5-generates-30-second-video-clips-with-built-in-audio/)
- Seedance 2.5 statistically tied for #1 on AA image-to-video (Nov 2026) — [Dataconomy](https://dataconomy.com/2026/11/26/sandais-magi-2-tops-video-ai-rankings-at-one-seventh-the/)

### Inferences
- 30 s single-pass with in-clip cuts is the strongest native answer to "many shots, same person" because consistency is maintained inside one generation rather than across calls.

### Gaps
- Seedance 2.5 per-second API price not found; real-person photo restrictions on Seedance (ByteDance has had face-upload restrictions) not verified.

## 6. Runway Gen-4 / Gen-4.5 / Aleph / Act-Two

### Takeaway
Runway's identity tools are Gen-4 References (@-tagged reference images, Gen-4 Image) feeding Gen-4.5 image-to-video, plus Act-Two performance transfer (drive a character image with your own recorded performance, up to 30 s); no new 2026 Runway model confirmed in results; sources conflict on whether Gen-4.5 takes references directly.

### Cited Findings
- Gen-4.5 keeps character appearance via the @ reference system carried from Gen-4 — [Invideo Gen-4.5 guide](https://invideo.io/blog/runway-gen-4-5-complete-guide/); contradicted by Melius: Gen-4.5 doesn't take References directly; clips 2–10 s at 720p; workflow = consistent stills in Gen-4 Image → animate with Gen-4.5 I2V — [Melius](https://www.melius.com/blog/best-ai-video-generators-consistent-characters)
- Act-Two (released July 2025) transfers a recorded performance (movement, expressions, audio) onto a character image or video, up to 30 s; single-character inputs only (multi-character needs workaround) — [Runway help](https://help.runwayml.com/hc/en-us/articles/41748090660499-Creating-Multi-Character-Dialogues-with-Act-Two); [Wikipedia: Runway](https://en.wikipedia.org/wiki/Runway_(company))
- Features can drift over longer clips; consistency harder with several characters; Gen-4.5 lacks native multi-shot storyboarding — [Melius](https://www.melius.com/blog/best-ai-video-generators-consistent-characters); [AIUnpacking review](https://aiunpacking.com/review/runway/)

### Inferences
- Act-Two is uniquely useful for "self as presenter in a stylized body": you record yourself, it preserves your actual performance/voice, while the character image supplies identity — sidesteps likeness drift in motion.

### Gaps
- Runway API pricing, Aleph (video-to-video editing, mid-2025) current status, and any 2026 Runway release were not verified.

## 7. Others: Higgsfield, Wan, avatars (HeyGen/Hedra), Hailuo, Vidu, Luma, Pika, LTX, Midjourney

### Takeaway
Higgsfield is an aggregator whose Soul ID (trained identity from photos) propagates into Seedance 2.0, Veo 3.1 and Kling 3.0 inside its platform; Wan 3.0 is a hosted closed-weight model (10 reference images) while open Wan2.2-Animate-2 (Apache 2.0, Aug 2026) is the open route for character animation/replacement; HeyGen Avatar V and Hedra Character-3 dominate talking-head avatars.

### Cited Findings
- Higgsfield Soul ID: trained identity from reference photos (sources say 5+ or 20+); identity applies across image and video generation on Higgsfield incl. Seedance 2.0, Veo 3.1, Kling 3.0; Soul ID trained in Soul 2.0 is model-specific (retrain for Soul Cinema); covers face, not guaranteed clothing/body/location; trained Soul IDs surface as Character elements — [Higgsfield blog](https://higgsfield.ai/blog/keep-ai-character-consistent); [Higgsfield tools](https://higgsfield.ai/blog/tools-for-consistent-ai-characters); [Reel-Stack](https://reel-stack.com/news/higgsfield-soul-id-fixes-character-consistency-in-ai-video-2026-06-09); [Media.io](https://www.media.io/video-tips/soul-id-character-consistency.html); [TechHub review](https://techhub-ai.com/higgsfield-ai-review/)
- Higgsfield Popcorn is pitched for persona consistency (storyboard/keyframe stills) — [Higgsfield Popcorn](https://higgsfield.ai/blog/how-to-keep-ai-persona-consistent-higgsfield-popcorn) (vendor content)
- Wan 3.0: not open weights as of 2026-10-27; served via Alibaba Cloud Model Studio; hosted pages list character consistency with up to 10 reference images; 30-second shots in one generation — [NemoVideo](https://www.nemovideo.com/blog/ai-video-models/wan-3-0-open-source); [Atlas Cloud](https://www.atlascloud.ai/blog/tips/is-wan-3.0-open-source); [Magnific](https://www.magnific.com/blog/wan-3-0-generations/); [OpenArt](https://openart.ai/ai-model/wan-3/); one source claiming Apache 2.0 for 3.0 conflicts and looks unreliable — [Flowith](https://flowith.io/blog/wan-2-6-3-0-faq-model-architecture-hardware-commercial-license-fine-tuning)
- Wan-Animate (Sept 2025 paper): unified character animation and replacement, with a Relighting LoRA; Wan2.2-Animate-2-14B shipped on Hugging Face 2026-08-07, Apache 2.0, base + distilled checkpoints — [arXiv 2509.14055](https://arxiv.org/abs/2509.14055v1); [NemoVideo](https://www.nemovideo.com/blog/ai-video-models/wan-3-0-open-source)
- HeyGen Avatar V (launched April 2026): 175+ language lip-sync; API $0.05/s ($3/min); ~20 credits/min; $29 Creator plan; free plan exists — [PromptsRush](https://promptsrush.com/blog/heygen-pricing-avatar-v-vs-avatar-3); [Magic Hour](https://magichour.ai/blog/heygen-pricing); [Arcade](https://www.arcade.software/post/heygen-pricing)
- Hedra Character-3: start frame + audio → lip-synced character animation up to 1080p; 6 credits/s (~$2.88/min lowest plan); reviewer rates lip-sync 9/10; HeyGen Avatar IV more natural motion, Hedra ahead on lip-sync — [ToolQuestor](https://toolquestor.com/vs/hedra-vs-heygen); [AIPriceCompare](https://aipricecompare.org/compare/hedra-vs-heygen.html); [LemonSlice](https://lemonslice.com/i/hedra-ai-alternatives)

### Inferences
- An open-weight custom pipeline for a real person = character LoRA on an open Wan 2.x base + Wan-Animate-2 for performance transfer, run in ComfyUI or on fal/Replicate; gives full control and no likeness-upload policy friction (but consent/ethics obligations remain).

### Gaps
- No sources retrieved on MiniMax Hailuo (02/2.3 or later), Vidu (Q2/Q3 reference-to-video), Luma Ray3, Pika, LTX Studio, Midjourney video or Captions in a 2026 context — not covered within the tool budget. (From prior knowledge, unverified for late 2026: Vidu pioneered multi-image "reference-to-video"; Luma Ray3 added HDR/reasoning; Midjourney V1 video is image-to-video only with no reference identity lock.)

## 8. Image-to-video vs reference-to-video; keyframe workflow

### Takeaway
Creators converge on a hybrid: build a locked character sheet / consistent keyframe stills first (image model + identity reference), then animate each shot with image-to-video (highest per-shot fidelity) and use reference-to-video (Kling Elements, Seedance refs, Veo Ingredients/Omni) when the shot's composition must be generated freely or across many separate calls.

### Cited Findings
- Kling Elements stands out "when shots come from separate calls" — [The Brand Hopper](https://thebrandhopper.com/learning-resources/best-ai-video-models-for-character-consistency/)
- Runway workflow: consistent stills in Gen-4 Image → animate via Gen-4.5 I2V — [Melius](https://www.melius.com/blog/best-ai-video-generators-consistent-characters)
- Text-only workarounds: repeat a verbatim subject block, or an identical JSON character object at the top of every shot prompt; reference images are the most reliable method — [Fuser](https://fuser.studio/articles/veo-3-1-prompt-guide); [Tenten](https://developer.tenten.co/veo-331-pro-json-prompting-step-by-step)
- Soul ID guards face but not clothing/body/location — supply wardrobe/location references separately — [Higgsfield](https://higgsfield.ai/blog/keep-ai-character-consistent)
- Guides on keeping the same face across scenes — [Genra](https://genra.ai/blog/ai-video-character-consistency-guide); [Pixo](https://pixo.video/blog/ai-character-consistency)

### Inferences
- I2V locks the first frame (identity exact at t=0) but drifts as the head turns; reference-to-video re-conditions on identity throughout and allows new angles, so combining a keyframe start frame + identity references (where a model allows both, e.g. Kling Omni, Seedance) is the strongest setup.
- Single-generation multi-shot (Seedance 2.5 30 s, Wan 3.0 30 s, Kling 3.0 multi-shot) reduces cross-call drift for short sequences.

### Gaps
- No controlled identity-similarity data comparing I2V vs R2V on the same model.

## 9. Prompt structures for consistent-character video shots

### Takeaway
Google's Veo formula — camera → subject → action → context → style, with dialogue in quotes after the speaker and labeled SFX/ambient audio — is the common backbone; JSON prompts (character continuity block + per-scene shot/action/audio objects) are a community convention, not an official schema.

### Cited Findings
- Google's Veo 3.1 guidance: open with camera, then subject, action, context, style; write audio into the prompt; dialogue in quotation marks after the speaker; label sound effects and ambient sound separately — [Fuser](https://fuser.studio/articles/veo-3-1-prompt-guide); [Opten](https://opten.space/en/models/veo-3.1)
- Community JSON layout: top-level version, output settings, global style, a continuity block for characters, scenes[] each with shot object (e.g. low-angle tracking, dolly-in), action string, audio object (SFX: footsteps, splashing, neon hum; dialogue field) — [Tenten](https://developer.tenten.co/veo-331-pro-json-prompting-step-by-step); [JSON-Prompt-Gen guide](https://solvingtools.github.io/JSON-Prompt-Gen/src/blog/veo-json-prompt-guide/); [Archit Jain](https://www.architjn.com/blog/json-prompting-veo3-hacks-tricks)
- Write three layers explicitly (dialogue, sound, camera); multi-character example: medium two-shot, locked camera, separate dialogue line per speaker; ~2000 characters practical limit — [Prompt Architects](https://prompt-architects.com/blog/21-veo3-prompt-structure); [CWK Prompt Academy](https://www.creativeworksofknowledge.com/en/cwk-quests/prompt-academy/guides/veo-31/)
- Kling 3.0: pair each character with their dialogue line in the prompt; Elements referenced by tag — [Vidmuse](https://vidmuse.ai/blog/kling-3-0); [Morphic](https://morphic.com/resources/how-to/kling-3.0-guide)
- Prompt libraries: [Hooked 900+ Veo 3 prompts](https://www.hooked.so/prompts/veo-3); [UlazAI examples](https://ulazai.com/veo3-prompt-examples/)

### Inferences
- Illustrative template synthesized from the above (not from a single source):
  - Text: `[Shot: medium close-up, 50mm, slow push-in] [Subject: @Alex — (identity from reference; same navy overshirt, short curly hair)] [Action: turns from window toward camera, smiles] [Context: small sunlit studio, late afternoon] [Style: natural film grain, warm grade] Alex says: "Okay — let's build this." SFX: chair creak. Ambient: distant traffic. No subtitles.`
  - JSON: `{"characters":{"alex":{"ref":"ref_1","wardrobe":"navy overshirt","voice":"warm, mid-pitch"}},"shot":{"framing":"MCU","lens":"50mm","move":"slow dolly-in"},"action":"...","audio":{"dialogue":[{"speaker":"alex","line":"..."}],"sfx":["..."],"ambient":"..."},"style":"..."}`
- Keep the character block byte-identical across shots; vary only shot/action/audio.

### Gaps
- Official JSON support: none documented by Google; models parse JSON as text.

## 10. API routes and pricing summary; recommendations by use case

### Takeaway
Per-second API prices span ~$0.05 (Veo 3.1 Lite) to ~$0.30+ (Seedance 2.0 Standard ref-to-video) and $0.40–0.60 (Veo 3.1 Standard); Kling 3.0 is the value pick (~$0.08–0.17/s); fal.ai, BytePlus, Gemini API/Vertex, Kling API and aggregators (Atlas Cloud, Krea, Novita, Higgsfield) are the main routes; Sora API no longer exists.

### Cited Findings
- Veo 3.1 Gemini API: $0.05–$0.60/s by tier/res — [Magic Hour](https://magichour.ai/blog/veo-3-pricing)
- Kling 3.0 official: $0.084–$0.168/s; fal similar — [Kling API docs](https://kling.ai/document-api/pricing/base/video.md); [fal](https://fal.ai/learn/tools/how-to-use-kling-3-0-pro)
- Seedance 2.0 fal ref-to-video: $0.24–$0.30/s — [fal GitHub](https://github.com/fal-ai/seedance-2.0-api)
- HeyGen Avatar V API $0.05/s — [Magic Hour HeyGen](https://magichour.ai/blog/heygen-pricing)
- Kling 3.0 also on Krea and Novita APIs — [Krea docs](https://docs.krea.ai/api-reference/video/kling-30.md); [Novita](https://blogs.novita.ai/kling-v3-0-on-novita/)
- Sora API removed — [Neowin](https://www.neowin.net/news/openai-to-shut-down-sora-app-and-apis-as-it-shifts-focus-to-coding-ai/)

### Inferences (recommendations by use case)
- **Talking head / self as presenter:** HeyGen Avatar V (digital twin from your footage, 175+ languages, $0.05/s API) or Hedra Character-3 (photo + your audio, best-rated lip-sync); for presenter-in-scene with movement, Kling 3.0 Element with bound voice, or Runway Act-Two driving a stylized/your character with your real performance.
- **Cinematic short film:** Seedance 2.5 (30 s multi-cut single pass, 50 refs, region editing) or Kling 3.0 Omni (Elements + video ref, multi-character dialogue, cheaper); keyframe-first workflow (consistent stills → I2V) for hero shots; Gemini Omni in Flow for Google-ecosystem users wanting audio/voice references.
- **Stylized animation:** Generate a stylized character sheet, then Kling Elements or Seedance refs; Runway Gen-4 References + Act-Two for performance-driven stylized characters; open route Wan2.2-Animate-2 + character LoRA for full control.
- **Social shorts:** Kling 3.0 (cost/quality, native audio lip-sync), Higgsfield (Soul ID across Kling/Seedance/Veo in one subscription, presets), Veo 3.1 Fast/Lite for cheap audio-native 8 s clips.

### Gaps
- Pricing for Gemini Omni API, Seedance 2.5 API, MAGI-2, Wan 3.0, Runway, Hailuo, Vidu, Luma not retrieved.
- Real-person likeness policies per platform (consent verification, public-figure blocks) not systematically checked.
