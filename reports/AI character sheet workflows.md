# Lock your likeness in stills, then animate

The professional way to turn a photo of yourself into a reusable AI character in late 2026 is "lock the character in stills first, then animate." You build a canonical reference pack from 3–5 clean photos: a face anchor, a four-view turnaround, an expression grid and outfit sheets. That pack then feeds every downstream image and every reference-to-video call, and an LLM turns your script into self-contained, per-model shot prompts ([AI Video Bootcamp](https://aivideobootcamp.com/blog/ai-filmmaking-2026/); [ai-film-pipeline](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)). For the user's stack, the best-supported picks are these. **OpenAI GPT Image 2.6 (Sunburst for finals, Flare for iteration) is the identity layer.** It is the current top-ranked edit model family, takes up to 16 references, and ChatGPT now stores reusable reference pictures ([OpenAI](https://openai.com/index/introducing-images-2-6/); [LMArena](https://lmarena.ai/leaderboard/image-edit)). **Google Nano Banana 2.1 is the cheap, grid-friendly sheet and multi-character engine** at about $0.034 per 1K image ([TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/)). **Midjourney V8.2 is a style layer, not an identity layer**, and it has no official API. For video, **Kling 3.0 / 3.0 Omni is the cost-effective workhorse** (reusable "Elements" with a bound voice, $0.084–$0.168/s). **Seedance 2.5 handles hero sequences** (30-second multi-cut clips, up to 50 references). **Gemini Omni in Flow** suits Google-ecosystem users. **Sora is gone** ([Kling API](https://kling.ai/document-api/pricing/base/video.md); [ByteDance Seed](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5); [Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app)). An API-driven version of this pipeline costs roughly $1–3 for a full character pack and $15–60 per finished 30-second clip once retries are counted. The real constraints are model churn, policy refusals on real faces, and likeness law that is still unsettled. A caveat on evidence: most of the underlying research came from search snippets and vendor or affiliate blogs, not hands-on tests. Treat the rankings below as a starting shortlist to A/B on your own face, not a verdict.

## Most 2025 tutorials now name dead or superseded models

Model names changed fast enough in 2026 that a tutorial from a year ago will send you to the wrong tool. **OpenAI shipped GPT Image 2.5 on September 8 and GPT Image 2.6 on November 4, 2026.** Each comes in a fast "Flare" and a precise "Sunburst" variant ([OpenAI](https://openai.com/index/introducing-images-2-6/); [DataNorth](https://datanorth.ai/news/openai-launches-chatgpt-images-2-5)). **Google's Nano Banana 2.1 (October 6, 2026) halved Nano Banana 2's price**, and the Gemini 3.1 Flash Image model behind Nano Banana 2 is scheduled for shutdown ([TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/); [runtimewire](https://runtimewire.com/article/google-nano-banana-2-1-image-model)). Midjourney V8.2 became the default on July 24, 2026. Its new Edit Model officially replaces Omni Reference, Character Reference and Retexture, yet Omni Reference still runs only on V7 ([pixmind](https://www.pixmind.io/posts/midjourney-v8-2-release); [blakecrosley](https://blakecrosley.com/guides/midjourney)). On the video side, **OpenAI announced on March 24, 2026 that it was discontinuing Sora, sora.com and the Sora API**. At I/O on May 19, 2026, Google launched Gemini Omni where a "Veo 4" was expected ([Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app); [Cinevva](https://app.cinevva.com/news/2026-05-19-google-io-gemini-omni)).

| Category | Superseded (2025-era names to ignore) | Current as of Nov 30, 2026 |
|---|---|---|
| OpenAI image | GPT Image 1, 1.5, 2 | **GPT Image 2.5** (Sep 8) and **2.6 Flare / Sunburst** (Nov 4) ([OpenAI](https://openai.com/index/introducing-images-2-6/)) |
| Google image | Nano Banana (Gemini 2.5 Flash Image); Nano Banana 2 (being retired) | **Nano Banana 2.1** (Oct 6); Nano Banana Pro still referenced, current status unclear ([Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation)) |
| Midjourney | `--cref`/`--cw` (V6); V7 as default | **V8.2** default plus **Edit Model** (open to all Aug 27); `--oref` is still V7-only ([aiformortals](https://www.aiformortals.co/blog/midjourney-v8)) |
| Black Forest Labs | Flux Kontext | **FLUX.2** (API up to 8 refs; open [dev]/[klein]) ([BFL docs](https://docs.bfl.ml/flux_2/flux2_image_editing)) |
| ByteDance image | Seedream 4.x, SeedEdit | **Seedream 5.0 Lite** (Feb) / **5.0 Pro** (Jul) ([Replicate](https://replicate.com/bytedance/seedream-5-pro)) |
| OpenAI video | Sora 2, cameos | **Discontinued**; API reportedly removed Sep 24, 2026 ([NPR](https://npr.org/2026/03/25/g-s1-115055/openai-pulls-the-plug-on-sora-the-viral-ai-video-app-that-sparked-deepfake-concerns); [Pandromeda](https://pandromeda.com/ai/sora-2-explained-price-access-and-why-it-was-shut-down)) |
| Google video | Veo 3; Veo 3.1 (still sold on API) | **Gemini Omni Flash** (1.1/1.2 point releases) in Flow and the Gemini app ([Invideo](https://invideo.io/blog/gemini-omni-flash-guide/)) |
| Kling | 2.1 / 2.5 / 2.6, O1 | **Kling 3.0 / 3.0 Omni** (~Feb 2026) ([Vidmuse](https://vidmuse.ai/blog/kling-3-0-omni)) |
| Seedance | 1.x, 2.0 | **Seedance 2.5** (Jul 31; public API Aug 6) ([BytePlus](https://byteplus.com/blog/dreamina-seedance2-5)) |
| Platforms | Weavy, Freepik | **Figma Weave**, **Magnific** (Freepik rebrand) ([Figma](https://www.figma.com/blog/the-tldr-on-figma-weave/); [Magnific](https://www.magnific.com/ai/spaces)) |

The evidence is thin in specific places. For the image-model and prompt research, full-page fetches failed, so most model facts come from search-result summaries. **Reference-image caps conflict across sources for nearly every model.** Nano Banana 2 is reported at 14, 10 or 6 inputs. Seedream at 14, 6 or 4. Kling Elements at 2–4 images in one source and up to 7 in another ([swapbiswas](https://swapbiswas.com/blog/nano-banana-2-vs-pro/); [NodeTool](https://nodetool.ai/blog/consistent-ai-character); [flick.art](https://flick.art/blog/img2img-consistent-character)). No neutral, metric-based benchmark (for example, face-embedding similarity across shots) compares GPT Image 2.6, Nano Banana 2.1, Seedream 5.0 Pro and FLUX.2 on real user photos. Per-model numbers below should be checked against vendor docs before you hard-code them.

## One pipeline dominates: build a reference pack, then animate against it

Courses, studios and named creators describe the same shape. **Script, then LLM-generated shot list and per-shot prompts, then a character reference sheet, then keyframes using those references, then image-to-video with reference features, then voice, lip sync and music, then edit and upscale** ([AI Video Bootcamp](https://aivideobootcamp.com/blog/ai-video-visuals-character-consistency/); [Curious Refuge](https://curiousrefuge.com/blog/how-to-create-an-ai-film)). The field has moved away from long descriptive text-to-video prompts, the 2024–mid-2025 approach, toward reference-locked generation through Veo/Omni "Ingredients," Kling "Elements" and Runway "References." Figma puts the principle plainly: consistency comes from the workflow around each generation, not from prompting ([Figma](https://www.figma.com/resource-library/ai-character-consistency/)). The approval gate matters as much as the model. MindStudio advises approving character sheets and the shot list by hand before generating anything, **because errors repeat in every later shot** ([MindStudio](https://mindstudio.ai/blog/ai-one-person-short-film-production-workflow)).

The economics explain why the pack is worth the effort. PJ Ace's widely studied Kalshi NBA Finals ad took **roughly 300–400 generations for about 15 usable clips, around $2,000 in AI cost, from idea to on-air in 2–3 days** ([The Daring Creatives](https://www.thedaringcreatives.com/creator-stories/pj-ace-nba-finals-ad/); [The Creator Report](https://www.thecreatorreport.com/p/how-pj-ace-created-viral-ai-videos-built-a-7-figure-ai-ad-agency)). At a keep rate near 5%, iteration dominates the budget. Every drift the reference pack prevents is a regeneration you don't pay for. That same logic produces the common budget split: cheaper models (Kling, Seedance) for coverage and Veo-class models for one or two hero shots ([AI Video Bootcamp](https://aivideobootcamp.com/blog/ai-filmmaking-2026/)).

The table below is the recommended pipeline. It merges the sourced consensus with the most complete published template, the MIT-licensed `ai-film-pipeline` Claude skill set. That template runs Discovery → Worldbuilding → Character builds → World builds → Shot list → Generation → Music/Title → Post, and ends with a QC step that extracts frames at 1 fps and compares them to locked references ([ai-film-pipeline](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)).

| Step | What to do | Recommended tool | Locked output |
|---|---|---|---|
| 0. Consent and capture | 3–5 recent, unfiltered photos: neutral front portrait, three-quarter, profile, one full-body. Use 15–30 varied photos if you plan to train. | Phone camera, soft daylight | `refs/raw/` |
| 1. Identity text | Have the model describe your face in writing first, then edit it into a fixed "identity block" ([totallythebomb](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)) | ChatGPT or Claude | `character-bible-me.md` |
| 2. Face anchor | One clean studio portrait on mid-grey seamless, used as the "character anchor" for all later calls ([OpenAI Cookbook](https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide)) | GPT Image 2.6 Sunburst (alt: Nano Banana 2.1) | `anchor-front.png` |
| 3. Turnaround | Front, three-quarter, side, back; full body; 1x4 strip | GPT Image 2.6 or Nano Banana 2.1 / Pro | `turnaround-v1.png` |
| 4. Expressions | 3x3 grid generated **from the approved front view**, not the raw selfie | Nano Banana 2.1 (single-call grids) | `expressions-v1.png` |
| 5. Outfits | One sheet per wardrobe, one variable changed at a time | GPT Image 2.6 / Nano Banana 2.1 | `outfit-<name>.png` |
| 6. Optional style variant | Pixar, anime or clay version from the same pack; Midjourney for look development | GPT Image 2.6, FLUX.2, Midjourney V8.2 | `style-<name>/` |
| 7. Curate and freeze | Crop panels, inspect faces at full size, version the pack | Pillow/slicer, folder plus log | `refs/locked/v1/` |
| 8. Optional training | LoRA or Soul ID when you need 50+ images or heavy stylization | FLUX.2 LoRA (fal/Replicate), Higgsfield Soul ID | identity model |
| 9. Script and shots | LLM converts the script into a shot list and self-contained per-model prompts, 2–5 at a time | Claude / ChatGPT / Gemini | `shot-list.md`, `prompts/` |
| 10. Keyframes | One still per shot using the locked refs | GPT Image 2.6 / Nano Banana 2.1 | `keyframes/` |
| 11. Animate | Image-to-video from the keyframe plus identity refs; chain the last good frame into the next shot | Kling 3.0 Omni, Seedance 2.5, Gemini Omni / Veo 3.1 | `clips/` |
| 12. Audio | Voice, music, lip sync for close-ups | ElevenLabs, Suno, Kling Lip Sync, Hedra, HeyGen | `audio/` |
| 13. QC | Frame extraction compared to the refs; regenerate failures | ffmpeg plus review (or a QC agent) | `qc-reports/` |
| 14. Finish | Edit, upscale, grade; keep the generation log | NLE, Topaz Video | master plus log |

Three practitioner rules carry most of the consistency gains. First, **re-feed the original photos or the locked anchor on every call instead of editing an edit**. A September 2026 benchmark paper found identity degrades most under iterative edits, small faces and multi-subject scenes ([arXiv 2609.04151](https://arxiv.org/abs/2609.04151)), and OpenAI's own guide says to restate the preserve list on every iteration because repeated edits drift ([OpenAI Cookbook](https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide)). Second, **change one variable per pass**: pose, expression, camera, outfit or location, never several at once ([ud.hk](https://www.ud.hk/en/blogs/insight/article/2026-06-29-nano-banana-consistent-characters)). Third, **judge faces at full size, not as thumbnails**, because hair and clothing can hold while facial detail quietly shifts ([astorie.ai](https://astorie.ai/blog/nano-banana-character-2-1-consistency-test)). For video, the matching rule is to use the last good frame of one shot as the start frame of the next ([wmhub](https://wmhub.io/blog/how-to-maintain-character-consistency-in-ai-video)).

## GPT Image 2.6 carries the likeness, Nano Banana builds the sheets, Midjourney adds style

The recommended image stack splits identity, layout and aesthetics across three tools, because no single model wins all three. **For photoreal self-likeness, OpenAI is the safest default.** On LMArena's image-edit board (November 16, 2026 snapshot, about 32M votes), GPT-Image-2.5 Sunburst ranks #1 at 1,519, 35 points clear. GPT-Image-2.6 Sunburst sits third, and an OpenAI entry also tops the portraits edit sub-board ([LMArena](https://lmarena.ai/leaderboard/image-edit); [arena.ai portraits](https://arena.ai/leaderboard/image-edit/portraits)). GPT Image 2.5 reportedly accepts **up to 16 reference images** and is explicitly "better at preserving the subjects in reference photos" ([DataNorth](https://datanorth.ai/news/openai-launches-chatgpt-images-2-5)). Version 2.6 is about 50% faster and adds **stored, reusable reference pictures in ChatGPT**, which makes it the easiest no-code way to reuse "me" across sessions ([OpenAI](https://openai.com/index/introducing-images-2-6/)). In a vendor-run October 2026 face test, GPT Image 2.5 and Seedream 5.0 Pro stayed nearest the reference face, with Nano Banana 2.1 close behind ([BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai)). The known weaknesses: faces "subtly but clearly change" in multi-person edits ([OpenAI community](https://community.openai.com/t/critical-identity-preservation-failure-in-multi-person-image-upscaling-and-composition/1372983)), and ChatGPT tends to idealize faces unless the prompt carries a strong identity lock ([totallythebomb](https://totallythebomb.com/ai-character-sheet-chatgpt-prompt/)). Note that arena rankings measure general human preference for edits, not face-similarity metrics.

**Nano Banana 2.1 is the right engine for sheets, grids, multi-character scenes and volume.** Google documents it as keeping "character resemblance for up to 4 characters and object fidelity for up to 10 objects." Nano Banana Pro is documented at up to five characters. Google is the only vendor that publishes per-character limits ([Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation); [DeepMind](https://deepmind.google/models/gemini-image/pro/)). At about $0.034 per 1K image, with Batch roughly half, it is the frontier cost leader ([TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/)). Generating a 3x3 grid in one call cuts cost by about 89% versus nine calls ([Apiyi](https://help.apiyi.com/en/nano-banana-pro-grid-image-cost-optimization-9-images-1-call-en.html)). Creators summarize the zero-shot case bluntly: "If you only have one reference photo of your subject, use Google's Nano Banana" ([gregpreece](https://gregpreece.com/articles/higgsfield-ai-vs-nano-banana-i-tested-which-beats-identity-drift)). Google itself warns that the model "may not always get it right" and "can still struggle with small faces" ([DeepMind](https://deepmind.google/models/gemini-image/pro/)).

**Midjourney belongs at the aesthetic end of the pipeline.** Practitioners describe its faces as "approximate, not identical," and advise using V7 when "preserving a referenced person… is the controlling requirement" ([blakecrosley](https://blakecrosley.com/guides/midjourney)). Omni Reference (`--oref`, a single image, `--ow` 1–1000, default 100) still runs on V7 while Midjourney trains a V8-native version ([Midjourney Docs](https://docs.midjourney.com/hc/en-us/articles/36285124473997); [Midjourney update](https://updates.midjourney.com/v8-1-is-now-the-default-model)). The V8.2 Edit Model takes up to four reference images, but no source has tested it on real faces ([pixmind](https://www.pixmind.io/posts/midjourney-v8-2-release)). Sources also disagree on whether `--oref` works natively in V8.1. Use Midjourney for look development, style references and moodboards, then bring the chosen look back into GPT Image or Nano Banana with your identity references. One published workflow does exactly this: Midjourney for the look, Nano Banana for consistency ([ciguleva](https://ciguleva.substack.com/p/step-by-step-guide-consistent-characters)). **No official Midjourney API surfaced in the research**, so it cannot sit inside an automated tool.

| Job | First choice | Alternatives | Why |
|---|---|---|---|
| Photoreal "me" in new scenes and outfits | GPT Image 2.6 Sunburst (Flare to iterate) | Seedream 5.0 Pro (10 refs, Replicate); Nano Banana 2.1 | Top of edit and portrait arenas; 16 refs |
| Sheets, grids, 2K/4K, labels | Nano Banana 2.1 / Pro | GPT Image 2.6 | Single-call grids; cheap; legible text reported ([fal](https://fal.ai/learn/tools/nano-banana-pro-vs-nano-banana-2)) |
| You plus other real people | Nano Banana Pro (5) / 2.1 (4) | FLUX.2 (8 API refs) | Only documented per-character limits |
| Stylized (Pixar, anime, clay) | GPT Image 2.6 or FLUX.2 multi-ref | FLUX.2 LoRA on your face; Midjourney V8.2 for look | Heavy stylization is where zero-shot drifts most |
| Single headshot to many scenes | Ideogram Character | Runway Gen-4 References | One-photo face/hair mask; wardrobe can drift ([The Rundown](https://www.therundown.ai/tools/character)) |
| Open-weight or self-hosted | FLUX.2 [dev]/[klein] (+PuLID or LoRA) | Qwen-Image 2.1 (Apache 2.0, weaker face likeness) | Control, no per-call refusals ([AcademiaSD](https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio)) |

**Training still earns its keep in specific cases.** Zero-shot multi-reference models handle one-off scenes and short sheets from 1–5 photos. Trained identity wins when you need 50+ images, extreme costumes or styles, or a face that cannot drift across a long project. The arXiv benchmark found per-subject LoRA improves resemblance but varies by subject and can cost image quality ([arXiv 2609.04151](https://arxiv.org/abs/2609.04151)). A self-promotional vendor benchmark scored Flux LoRA identity fidelity at 0.81–0.85 against 0.69 for zero-shot Nano Banana ([FlyMy.AI](https://flymy.ai/blog/flux-lora-training-flymyai-vs-fal-ai-vs-nanobanana/)). In one head-to-head, Higgsfield Soul ID (20–80 photos, trained in about 3 minutes) held likeness better in an armor scene but "mapped my Soul ID face onto every single person in a crowded scene," so avoid it for multi-character shots ([gregpreece](https://gregpreece.com/articles/higgsfield-ai-vs-nano-banana-i-tested-which-beats-identity-drift); [Higgsfield](https://higgsfield.ai/blog/tools-for-consistent-ai-characters)). A sensible hybrid: generate the sheet zero-shot, curate the best 20–30 outputs alongside your real photos, and train a FLUX.2 LoRA on that set only once the project justifies it.

## Kling 3.0 is the video workhorse, Seedance 2.5 the hero engine, and Sora is gone

**Kling 3.0 / 3.0 Omni is the most-cited consistency leader and the value pick.** Its Elements are reusable character profiles built from 2–4 images, or in Omni from a 3–8 second reference video. You can bind a voice to an Element by uploading three or more seconds of audio, and the model generates native dialogue with lip sync in five languages, three or more characters per scene, and multi-shot output ([Vidmuse](https://vidmuse.ai/blog/kling-3-0); [Vidmuse Omni](https://vidmuse.ai/blog/kling-3-0-omni)). Official API pricing is **$0.084/s silent and $0.126/s with audio at 720p, $0.112/s and $0.168/s at 1080p** ([Kling API pricing](https://kling.ai/document-api/pricing/base/video.md)). Since Sora's cameo feature disappeared, an Element with a bound voice is the closest replacement for "put me in the video" at low cost. Hands-on comparisons note that Elements matter most "when shots come from separate calls" ([The Brand Hopper](https://thebrandhopper.com/learning-resources/best-ai-video-models-for-character-consistency/)). One vendor test mentions a "Kling 4.0" holding faces best in close-ups. No other source corroborates a 4.0 release, so treat that claim as unverified ([BudgetPixel](https://budgetpixel.com/learn/consistent-character-ai)).

**Seedance 2.5 is the strongest choice when a sequence must hold one face across many cuts.** Released July 31, 2026, it generates **30-second clips in one pass** (2.0 topped out at 15 s), with native audio, **up to 50 multimodal references** (image, video and audio together) and region-level editing ([ByteDance Seed](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5); [The Decoder](https://the-decoder.com/bytedances-seedance-2-5-generates-30-second-video-clips-with-built-in-audio/)). Keeping several cuts inside one generation sidesteps the cross-call drift that guides warn about with Seedance 2.0 ([AI Video Bootcamp](https://aivideobootcamp.com/blog/seedance-2-0-complete-guide-2026/)). Seedance 2.5 is statistically tied for #1 on Artificial Analysis image-to-video with Sand.ai's MAGI-2 ([Dataconomy](https://dataconomy.com/2026/11/26/sandais-magi-2-tops-video-ai-rankings-at-one-seventh-the/)). A September 2026 benchmark found it kept face and wardrobe most stable but was the most expensive model tested ([CreativeClaw](https://creativeclaw.co/benchmarks/character-consistency-models/)). Seedance 2.0 reference-to-video on fal costs $0.24–$0.30/s with up to 12 reference files ([fal](https://github.com/fal-ai/seedance-2.0-api)). No 2.5 per-second API price was found; access runs through BytePlus ModelArk.

**Google's line is now Gemini Omni, with Veo 3.1 kept for the API.** Veo 3.1 offers "Ingredients" (up to three reference images via `referenceImages`), first/last-frame interpolation and native audio in 4, 6 or 8 second clips. Gemini API pricing runs **$0.40/s standard at 720p/1080p, $0.10–$0.30/s Fast, and $0.05–$0.08/s Lite** ([Fuser](https://fuser.studio/articles/veo-3-1-prompt-guide); [Magic Hour](https://magichour.ai/blog/veo-3-pricing)). One fal-based source instead cites $0.20/s without audio and $0.40/s with it, and says Veo 3.1 leaves fal on November 17, 2026. Verify both before building on them ([markaicode](https://markaicode.com/pricing/fal-ai-pricing/)). Gemini Omni takes text, image, audio and video references and outputs up to about 10 seconds with synced audio. Inside Flow, extensions go to 40 seconds and a single-speaker voice reference keeps a character's voice across clips ([Android Authority](https://androidauthority.com/google-flow-gemini-omni-1-1-flash-video-update-3704288)). Forum users report a voice-continuity regression and identity drift in video-to-video, and Omni API pricing was not found ([Google AI forum](https://discuss.ai.google.dev/t/critical-regression-gemini-omni-1-1-flash-update-destroyed-conversational-voice-continuity-for-ugc-creators/182433)). Because Nano Banana is built into Flow, it is the smoothest all-Google path from sheet to clip ([Google](https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-updates-february-2026/)).

| Use case | First choice | Alternatives | Notes |
|---|---|---|---|
| Social shorts, recurring "me" content | Kling 3.0 (Element + bound voice) | Veo 3.1 Fast/Lite; Higgsfield (Soul ID across Kling/Seedance/Veo) | Cheapest native-audio option with identity reuse |
| Cinematic short film, multi-cut scenes | Seedance 2.5 | Kling 3.0 Omni; Wan 3.0 (hosted, 10 refs, 30 s) | Single-pass cuts reduce drift; most expensive |
| Google ecosystem / voice continuity | Gemini Omni in Flow | Veo 3.1 Ingredients via API | Omni API status unverified |
| Talking head / presenter | HeyGen Avatar V ($0.05/s API) or Hedra Character-3 | Kling Lip Sync on silent clips | Hedra rated ahead on lip sync ([ToolQuestor](https://toolquestor.com/vs/hedra-vs-heygen)) |
| Your real performance on a stylized you | Runway Act-Two (up to 30 s, single character) | Wan2.2-Animate-2 (open, Apache 2.0) | Performance carries the motion; the image carries identity ([Runway](https://help.runwayml.com/hc/en-us/articles/41748090660499-Creating-Multi-Character-Dialogues-with-Act-Two)) |

**Do not use Sora.** OpenAI announced its discontinuation on March 24, 2026, cameo likeness never reached the official API, and secondary sources report the API was removed on September 24, 2026 ([Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app); [Wentuo](https://blog.wentuo.ai/en/sora-2-character-consistency-cameo-api-guide-2026-en.html)). Arena leaders MAGI-2 and Wan 3.0 (Wan leads text-to-video at 1175 Elo) have little creator testimony on reference-based identity yet, so they are worth testing but not yet worth building on ([Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/text-to-video)). Coverage gaps: no 2026 data was retrieved on Hailuo, Vidu, Luma, Pika or Midjourney video, and sources conflict on whether Runway Gen-4.5 accepts References directly.

## Prompt templates: what creators actually type, and what to adapt

The wording for sheets has converged on a formula: **sheet type first, then an identity lock tied to the reference, then each view named explicitly, then a neutral pose, then a plain background with even lighting, then layout and aspect ratio, then "no text."** Naming every angle and stating "same design in every view" matters more than any single phrase. Labels below are strict. **[Sourced]** means the text appeared as prompt text in a cited result, verbatim or near-verbatim; most came through search snippets, so minor wording may differ from the original page. **[Synthesized]** means a template assembled for this report from the sourced patterns. These are untested, and you should iterate on them.

### Sourced prompts creators are using

The original viral Nano Banana instruction (August 2025, still widely copied) was simply to "create a character turnaround with front, side, and back views" with the original image left unchanged **[Sourced, near-verbatim]** ([fal.ai](https://blog.fal.ai/introducing-gemini-2-5-flash-image-edit-aka-nano-banana/)). The fuller generic sheet template circulating across prompt sites is shown below. `--ar` is Midjourney-only; set the ratio in the UI or API for ChatGPT and Gemini ([turnaroundsheet.com](https://turnaroundsheet.com/guides/character-reference-sheet-prompt); [wikiprompt](https://www.wikiprompt.org/character-turnaround-sheet-prompt); attribution among these uncertain).

```
[Sourced, near-verbatim, truncated in source]
character reference sheet of [your character], full-body front view, side profile view,
back view and three-quarter view, close-up portrait... neutral standing pose, same design
in every view, neutral background, clean panel layout, no text --ar 16:9
```

Kōda's structured Nano Banana Pro sheet prompt uses variable slots. The visible text ends at "Preserve the exact…"; the rest reportedly asks for the same face, proportions and colors across all panels ([Kōda on X](https://x.com/aimikoda/status/2037802258201547240)):

```
[Sourced, verbatim, truncated]
Character Sheet Prompt for Nano Banana Pro:
SUBJECT = Uploaded reference image
OUTFIT = Describe outfit
STYLE_TYPE = photorealistic studio photography.
DO: Create a clean, highly structured character sheet for SUBJECT. Render the entire
sheet strictly in STYLE_TYPE. Preserve the exact…
```

For expression sheets, the circulating template is "Expression sheet of [character], 2 rows of 3 head-and-shoulders portraits, all facing the camera: neutral, warm smile, laughing, surprised, angry, sad. Identical face shape, hairstyle and outfit collar in every portrait; only the expression changes." **[Sourced, near-verbatim]** ([lumiying](https://lumiying.com/resource/character-sheet-prompt); [promptslove](https://promptslove.com/blog/character-sheet-prompts/); attribution uncertain). For ChatGPT, the key constraint line is "Character reference sheet of the person in Image 1: same person, same face, same outfit, same lighting in every image" **[Sourced, near-verbatim]** ([Kapwing](https://www.kapwing.com/resources/how-to-create-a-character-reference-sheet-with-ai/); [flick.art](https://flick.art/blog/gpt-image-2-guide); attribution uncertain). For stylized conversions, the most-shared identity-lock phrase is "Use the uploaded image strictly only for facial and identity reference. Preserve facial structure, proportions, and likeness with high accuracy" **[Sourced, near-verbatim]** ([techpresso](https://academy.techpresso.co/prompts/chatgpt-prompts-pixar-style)). The viral TikTok Pixar prompt reads in full **[Sourced, verbatim]** ([TikTok @stan.nwaeze](https://www.tiktok.com/@stan.nwaeze/video/7513930945536331030?lang=en)):

```
Turn the uploaded image into a Pixar-style cartoon character. Keep the facial features,
hairstyle, skin tone, expression, clothing, and overall likeness exactly the same so the
person is clearly recognizable. Render it in the bright, polished 3D animation style
typical of Pixar movies, with soft lighting, the eyes should be the same as the one in
this photo, smooth skin textures, and a friendly, cinematic room settings, don't change
the scene in my room completely.
```

A widely copied Midjourney sheet prompt is **dated** and should not be used as written: "Character sheet: front, side, back, 3/4 views, T-poses, white bg --cref [url] --cw 75 --v 7 --ar 3:1" **[Sourced, verbatim]**. `--cref` is not supported from V7 on; swap in `--oref` ([Selfie Lab](https://selfielabstudio.com/blog/midjourney-v7-character-sheet-prompts-full-guide-20260223); [flick.art](https://flick.art/blog/img2img-consistent-character/midjourney)). OpenAI's official guidance shapes edit prompts more than any viral template. **Name the change, list what must stay fixed, repeat that list on every iteration, and keep a reusable "character anchor" image.** For pixel-exact regions, composite rather than re-prompt. For gpt-image-2 and later, omit `input_fidelity` because image inputs are always processed at high fidelity ([OpenAI Cookbook](https://developers.openai.com/cookbook/examples/multimodal/image-gen-1.5-prompting_guide); [OpenAI Cookbook models guide](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)). Google recommends building 360° views by prompting for angles iteratively and including earlier outputs in later prompts ([Gemini API docs](https://ai.google.dev/gemini-api/docs/image-generation)).

### Synthesized templates for the pipeline

The templates below assume you attach your locked photos (Image 1 = front anchor, Image 2 = three-quarter, Image 3 = full body). Paste the same identity block into every prompt. The reusable-block practice is sourced ([nanobananafree](https://nanobananafree.net/blog/nano-banana-character-consistency-prompts)); the block below is synthesized. Mid-grey seamless backgrounds follow the `ai-film-pipeline` convention for character builds ([ai-film-pipeline](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)). Other guides use white or light grey.

```
[Synthesized] IDENTITY BLOCK (fill once, paste everywhere)
IDENTITY LOCK: the real person in Image 1 (supporting angles: Images 2–3). Same person in
every output. Preserve exactly: face shape [oval, soft jaw], eyes [dark brown, slightly
hooded], nose [straight, medium], mouth [full lower lip], skin tone [light olive],
distinguishing marks [freckles across nose, small mole left cheek], hairline and hair
[black, shoulder-length, centre part]. Age [early 30s] — do not change age.
Do not idealize, slim, beautify or de-age. Body type [average build, 178 cm].
```

```
[Synthesized] TURNAROUND SHEET
Character turnaround sheet of the person in Image 1. {IDENTITY BLOCK}
Four full-body views in one horizontal row, evenly spaced, same scale, feet on the same
baseline: front view, three-quarter view, side profile view, back view.
Neutral standing A-pose, arms relaxed at sides, neutral expression.
Outfit: [navy bomber jacket, white tee, grey jeans, white sneakers] — identical in every view.
Style: [photoreal studio photography].
Plain mid-grey seamless background, even soft studio lighting, no shadows on background,
no text, no props. Aspect ratio 21:9.
```

```
[Synthesized] EXPRESSION SHEET (attach the approved front view as Image 1)
Expression sheet of the person in Image 1. {IDENTITY BLOCK}
3x3 grid, square 1:1, thin white gutters. Each cell: head-and-shoulders portrait, facing
camera, identical lighting and framing. Expressions left→right, top→bottom: neutral, warm
smile, laughing, surprised, angry, sad, thinking, smirk, worried.
Identical face shape, eye shape, nose, jawline, skin tone, hairstyle and outfit collar in
every cell — only the expression changes. Plain mid-grey background. No text.
```

```
[Synthesized] OUTFIT SHEET (one wardrobe per call)
Outfit sheet for the person in Image 1. {IDENTITY BLOCK}
Change ONLY the clothing to: [charcoal wool overcoat, black turtleneck, dark trousers,
brown leather boots]. Keep face, hair, body proportions and expression exactly the same.
Layout: full-body front view and back view side by side, plus three detail close-ups
(collar, shoes, accessory) in a row beneath. Plain mid-grey seamless, even studio
lighting, no text. Aspect ratio 16:9.
```

```
[Synthesized] CHARACTER BIBLE SHEET (labels raise garbled-text risk; or add labels later in Figma/Canva)
Professional character bible sheet for [NAME], the person in Image 1. {IDENTITY BLOCK}
Left: full-body front and back views. Centre: three head close-ups (front, 3/4, profile).
Right: four small expression thumbnails, a row of five palette swatches (skin, hair, eyes,
outfit primary, outfit accent) and outfit detail callouts.
Short uppercase sans-serif labels only: FRONT, BACK, EXPRESSIONS, PALETTE.
Same person in every panel. White background, 16:9.
```

```
[Synthesized] STYLE CONVERSION PREFIX (put before any sheet prompt)
Use the uploaded photos strictly as the identity reference. This is the same real person —
keep face shape, eye shape and colour, nose, mouth, jawline, skin tone, hairline,
hairstyle and distinguishing marks recognisably identical. Do not idealize or de-age.
Restyle as: [Pixar-style 3D: smooth rounded geometry, large glossy eyes, soft subsurface
skin shading, soft cinematic lighting] | [anime: clean line art, cel-shading, expressive
eyes] | [claymation: hand-sculpted plasticine, visible fingerprints, stop-motion lighting].
```

The Pixar and anime rendering phrases in that prefix are sourced near-verbatim from prompt collections ([techpresso](https://academy.techpresso.co/prompts/chatgpt-prompts-pixar-style)). The claymation wording is entirely synthesized, since no sourced claymation prompt was found.

```
[Synthesized] MIDJOURNEY — look development, then likeness pass
V8.2 look pass (no identity):
  cinematic character turnaround sheet, front, three-quarter, side profile and back,
  full body, neutral A-pose, [style keywords], plain mid-grey background, no text
  --ar 21:9 --sref [style ref/code]
V7 likeness pass (one reference image only; third-party advice: keep --ow below ~400):
  [same prompt] --v 7 --oref [URL of front anchor] --ow 150 --ar 21:9
Then bring the chosen look back into GPT Image / Nano Banana with your photos for identity.
```

```
[Synthesized] FIX-IT FOLLOW-UPS
Drift:   Regenerate panel [N] only. Match the face in Image 1 exactly — same eye shape,
         nose, jawline, skin tone. Keep everything else identical.
Outfit:  In every panel the outfit must be identical: [items, colours]. Fix panel [N] to
         match panel 1.
Age:     The person is [32] years old. Do not change age. Keep all other details.
```

The `--ow` caution comes from a third-party guide; `--oref` is officially single-image ([Midjourney Docs](https://docs.midjourney.com/hc/en-us/articles/36285124473997)). JSON-formatted "identity lock" prompts are a community convention. No official source says the models parse JSON specially, and no evidence shows JSON beats equivalent prose ([json-prompt-generator](https://json-prompt-generator.vercel.app/blog/nano-banana-pro-complete-guide)). Use JSON if it helps you keep fields byte-identical across calls.

### Video shot prompts

Google's Veo guidance is the most common backbone for video prompts: **open with camera, then subject, action, context and style; write dialogue in quotation marks after the speaker; label sound effects and ambient sound separately** ([Fuser](https://fuser.studio/articles/veo-3-1-prompt-guide)). Kling 3.0 guides add one rule: pair each character with their own dialogue line and reference Elements by tag ([Morphic](https://morphic.com/resources/how-to/kling-3.0-guide)). PJ Ace's rule, which still holds for any model without shared context, is to write each prompt "as if Veo 3 has no context of the shot before or after it" ([The Daring Creatives](https://www.thedaringcreatives.com/creator-stories/pj-ace-nba-finals-ad/)). The `ai-film-pipeline` Seedance skill writes prompts in ten labeled blocks, running "Scene & Mood → Frame Map → Subject Lock → … → Capture Realism → Camera Capture." It keeps single-shot prompts to 280–400 words, describes cameras by behavior rather than brand, and maps `@imageN` tags to upload order ([ai-film-pipeline](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/CLAUDE.md)).

```
[Synthesized] VEO 3.1 / GEMINI OMNI SHOT (attach anchor + outfit sheet as ingredients)
Medium close-up, 50mm, slow push-in. The man from the reference images — same face, short
curly black hair, navy overshirt from the outfit reference — turns from a rain-streaked
window toward camera and smiles. Small sunlit studio, late afternoon, warm practical lamps.
Natural film grain, warm grade, shallow depth of field.
He says: "Okay — let's build this."
SFX: chair creak. Ambient: distant traffic, soft rain. No subtitles, no on-screen text.
```

```
[Synthesized] KLING 3.0 OMNI SHOT (Element "@Me" built from anchor + 3/4 + full body, voice bound)
Start frame: keyframe_07.png.
@Me walks through a crowded night market toward camera, handheld tracking shot at chest
height, neon signage reflecting on wet pavement. @Me wears the charcoal overcoat outfit.
@Me stops at a noodle stall and says: "Two, please — extra chili."
Ambient: market chatter, sizzling woks. Keep @Me's face and outfit consistent throughout.
```

```
[Synthesized] SEEDANCE 2.5 MULTI-CUT (ref order: @image1 anchor, @image2 turnaround,
@image3 outfit, @image4 location plate)
SCENE & MOOD: quiet tension, blue-hour rooftop, light wind.
FRAME MAP: Cut 1 wide establishing, 0–8s; Cut 2 medium side profile, 8–18s;
           Cut 3 close-up, 18–30s.
SUBJECT LOCK: the man in @image1, exact face; build and full-body proportions from
              @image2; wardrobe exactly as @image3. Identical in every cut.
ACTION: Cut 1 he steps to the ledge; Cut 2 he checks his phone, exhales; Cut 3 he looks up,
        slight smile.
ENVIRONMENT: rooftop from @image4, city lights coming on.
AUDIO: wind, distant sirens; no dialogue.
CAPTURE REALISM: natural skin texture, subtle grain, no beauty filter.
CAMERA CAPTURE: Cut 1 slow crane down; Cut 2 locked-off; Cut 3 slow push-in.
```

```
[Synthesized] LLM SHOT-CONVERSION PROMPT (Claude/ChatGPT, run 2–5 shots at a time)
You are my 1st AD and prompt engineer. Using character-bible-me.md and shot-list.md,
convert shots [12–14] into [Kling 3.0 Omni] prompts. Each prompt must be fully
self-contained: restate the subject lock, wardrobe, location, lighting and tone as if the
model has no knowledge of other shots. Order: camera → subject → action → context →
style → dialogue in quotes after the speaker → labeled SFX/ambient. Reference the
character only as @Me. Keep the subject-lock sentence byte-identical across shots. Under
[400] words each. Flag any shot that needs a new reference image.
```

PJ Ace's own advice on batch size is inconsistent: his X thread says 2–3 prompts at a time and his newsletter says up to five, both because LLM prompt quality drops in larger batches ([PJ Ace on X](https://x.com/PJaccetturo/status/1943347391815651736); [newsletter](https://pjace.beehiiv.com/p/i-can-t-believe-disney-allowed-us-to-run-this-ai-ad-during-the-nba-finals-f77e73388ab4ca62)). When a shot fails, paste the prompt and the failure back into the LLM for revision rather than tweaking it by hand.

## An automated selfie-to-film tool costs about $1–3 per character and $15–60 per finished 30 seconds

Every identity-capable image model except Midjourney now has a pay-per-use API. The practical architecture runs as follows. A user uploads 3–5 photos. The tool records a consent attestation and verifies the uploader is the person shown. An LLM drafts the identity block. **Nano Banana 2.1 (Gemini API, Batch for sheets) or GPT Image 2.6 (OpenAI or Azure) generates the reference pack.** A human approves it. The canonical pack goes into **your own storage, independent of any provider**. Keyframes and video then go through an aggregator with an async queue and webhooks. A QC step compares extracted frames to the references, and every prompt, setting and approved take is logged. **OpenRouter's unified Image API** (30+ models) and **fal.ai** let one integration A/B GPT Image, Nano Banana, Seedream 5 and FLUX.2 on the user's own face. Going direct to OpenAI or Google usually gives better price, quotas and data terms in production ([OpenRouter](https://openrouter.ai/blog/announcements/image-api/); [fal](https://fal.ai/learn/tools/best-text-to-image-apis-2026)). Video routes include the official Kling API, BytePlus ModelArk for Seedance, Gemini API and Vertex for Veo, and fal, Krea, Novita and Atlas Cloud as aggregators. fal reportedly limits base tiers to two concurrent requests, which matters for queue design ([markaicode](https://markaicode.com/pricing/fal-ai-pricing/)). For an agentic build, the MIT-licensed `ai-film-pipeline` already ships Claude skills for sheet prompting, Seedance prompting, orchestration and ffmpeg-based QC, which makes it a sensible scaffold ([ai-film-pipeline](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)). Model churn is the main architectural risk. Sora's API vanished, Nano Banana 2's model is being retired, and Veo is reportedly leaving fal. A provider-abstraction layer is mandatory, not optional.

| Line item | Unit price (cited) | Rough cost |
|---|---|---|
| Nano Banana 2.1 image (1K) | ~$0.034; Batch ~half ([TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/)) | 20 calls for a full pack with retries ≈ $0.70 |
| GPT Image 2.5/2.6 image | ~$0.05 (arena listing; official price unconfirmed) ([LMArena](https://lmarena.ai/leaderboard/image-edit)) | 20 calls ≈ $1 |
| Nano Banana Pro on fal | ~$0.15 (one source lists $0.015, likely an error) ([markaicode](https://markaicode.com/pricing/fal-ai-pricing/)) | 20 calls ≈ $3 |
| Kling 3.0, 1080p with audio | $0.168/s ([Kling](https://kling.ai/document-api/pricing/base/video.md)) | 5 s ≈ $0.84; 30 s ≈ $5.04 |
| Seedance 2.0 ref-to-video (Standard) | $0.3024/s ([fal](https://github.com/fal-ai/seedance-2.0-api)) | 30 s ≈ $9.07 |
| Veo 3.1 Standard 1080p | $0.40/s ([Magic Hour](https://magichour.ai/blog/veo-3-pricing)) | 30 s ≈ $12.00 |
| Veo 3.1 Lite 720p | $0.05/s ([Magic Hour](https://magichour.ai/blog/veo-3-pricing)) | 30 s ≈ $1.50 |
| HeyGen Avatar V (talking head) | $0.05/s ([Magic Hour](https://magichour.ai/blog/heygen-pricing)) | 60 s ≈ $3.00 |

These are list prices for successful generations. The planning numbers come from applying realistic keep rates, which is an inference from the cited unit prices. At a 20–33% keep rate (three to five generations per usable clip), a finished 30 seconds costs roughly **$15–25 on Kling 3.0, $27–45 on Seedance 2.0, and $36–60 on Veo 3.1 Standard**, plus about $1–3 for keyframes. Teams at PJ Ace's roughly 5% keep rate on ambitious ad work should budget an order of magnitude more. Reference images also cost tokens; Nano Banana 2 charges about 1,120 tokens per input image ([modellix](https://www.modellix.ai/blog/nano-banana-2-price)). Send a cached set of 3–5 canonical references rather than the maximum allowed. Unpriced so far: Gemini Omni, Seedance 2.5, MAGI-2, Wan 3.0 and Runway APIs, plus official per-image prices for GPT Image 2.5/2.6.

## Consent, logging and policy refusals decide what you can publish

Generating images of **yourself** is broadly allowed and actively marketed. OpenAI promotes preserving "familiar faces" and stored reference pictures, and Higgsfield's Soul ID exists to train on your own face. Providers converge on a common rule: **no photoreal depictions of identifiable real people without consent, and refusal of named public figures** ([aipinmaker](https://aipinmaker.com/blog/ai-image-generator-content-policies-2026)). A secondary source reports that OpenAI's service terms (updated June 12, 2026) forbid reproducing anyone's likeness "without express consent and all necessary rights." A Medium claim that OpenAI ended photo-to-art transformations of real people conflicts with its own 2.5 and 2.6 launch messaging and looks outdated or narrow in scope ([Medium](https://codewithvamp.medium.com/no-more-photo-to-art-transformations-openais-image-rules-just-changed-8aa373c6d89a)). Primary policy pages from OpenAI, Google, Midjourney, BFL, ByteDance and Kling were not retrieved, so check current terms, especially commercial-use terms, before launch. Expect occasional false-positive refusals on photoreal edits of real faces, and keep a fallback model such as FLUX.2 or Seedream wired in.

US likeness law is still set state by state. **The NO FAKES Act of 2026 (S.4591) cleared Senate Judiciary unanimously in June 2026 but is not law.** It would create a licensable, non-assignable-during-life right over digital replicas of voice and likeness, with notice-and-takedown and platform liability ([govinfo](https://www.govinfo.gov/bulkdata/BILLSUM/119/s/BILLSUM-119s4591.xml); [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/06/senate-judiciary-committee-advances-legislation-to-protect-name)). A single unverified source reports that a unanimous-consent floor vote was blocked on September 30, 2026 ([Wikipedia](https://en.wikipedia.org/wiki/No_Fakes_Act)). Tennessee's ELVIS Act already covers likeness, and New York requires disclosure when ads show AI-generated synthetic people ([overs.studio](https://www.overs.studio/guides/ai-images-of-real-people)). YouTube's likeness detection, which requires ID and selfie-video verification, can flag a creator's own legitimate uploads. Google now surfaces SynthID/C2PA verification across Search, Chrome and Gemini, so AI provenance will be visible to audiences ([YouTube Help](https://support.google.com/youtube/answer/16440338); [Google](https://blog.google/intl/ro-ro/produse/youtube-noi-instrumente-pentru-protectia-creatorilor-si-transparenta-utilizarii-ai/)). Suno changed its download and usage terms on September 3, 2026, so check music rights before publishing ([Analytics Insight](https://www.analyticsinsight.net/artificial-intelligence/how-to-generate-a-suno-music-video-in-2026)).

For a tool, this points to four design requirements: an explicit "this is me / I hold the rights" attestation, liveness or ID verification modeled on YouTube's approach, blocking third-party faces and named public figures, and a complete generation log. Studios already treat that log as legal infrastructure. Promise's MUSE software records every prompt, setting and approved version for chain of title and insurance ([Variety](https://variety.com/vip/ai-entertainment-studios-production-promise-tcl-edglrd-asteria-1236245068)). The EU AI Act's labeling timeline and Denmark's likeness-copyright proposal were not researched. This section is orientation, not legal advice.

## Conclusion

The durable asset in this workflow is not any model. It is the locked reference pack plus its text identity block and generation log. Image and video models turned over completely within twelve months: Sora died, Veo gave way to Omni, Midjourney's character tools were replaced mid-version, and two Nano Banana generations shipped. A self-character pipeline that stores canonical references and prompts independently of providers can swap in whichever model leads next quarter, re-score it on the same face, and keep going. One built around a single platform's saved characters cannot. For the user, that means treating GPT Image 2.6, Nano Banana 2.1, Kling 3.0 and Seedance 2.5 as today's interchangeable engines behind an abstraction layer, and Midjourney as a manual look-development studio outside the automated loop.

The second implication is that consistency is now mostly a production-discipline problem, not a prompting problem. The tactics with the best evidence are procedural: re-feed originals rather than editing edits, change one variable per pass, approve the sheet before shooting, keep the subject-lock text byte-identical, chain last frames, and QC at full resolution. The biggest unknown is measurement. No neutral benchmark yet scores face fidelity across these models on real users. The first practical step is to run the synthesized templates above through two or three candidate models on your own photos and compare the results side by side at full size, before committing budget to video.
