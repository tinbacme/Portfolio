# End-to-End AI Character Story / Film / Music-Video Workflows (as of late Nov 2026)

Research notes. Scope: stage-by-stage pipelines creators use to make AI stories, short films, music videos and social content with a consistent character (often themselves), with tools, LLM usage, asset management, platforms, developer/API route, and legal/ethical issues.

Method caveat: 16 searches/fetches. Two fetches (curiousrefuge.com, thedaringcreatives.com) were blocked by the session's network allowlist, so those primary pages were seen only via search snippets. Much of the platform material is vendor marketing (Higgsfield, LTX, Krea, Figma, Freepik/Magnific); flagged as such below. Some items are from 2025 and are flagged as possibly outdated.

---

## 1. The canonical stage-by-stage pipeline and what named creators/studios say they do

### Takeaway
Across creators, courses and studios in 2026 the consensus pipeline is "lock the character in stills first, then animate": script → LLM-generated shot list and per-shot prompts → character reference sheet (front/side/back/3/4 + close-up) generated in an image model (Nano Banana Pro is the default) → keyframes/storyboard using those references → image-to-video with reference features (Veo 3.1 Ingredients, Kling Elements, Runway References, Seedance) → lip sync/voice/music → NLE edit and upscale (Topaz). Named-creator breakdowns (PJ Ace) are the best-documented; detailed workflow interviews with 2026 Runway AIF winners were not found.

### Cited Findings

**Generic consensus pipeline (2026 guides)**
- Common 2026 pattern: build a reference sheet in Nano Banana Pro (full body, face, three-quarter view, in the film's lighting), or upload 3–5 images of the character from different angles; then use video-model reference features — Veo 3's "Ingredients", Runway's "References", Kling's "Elements" — to lock appearance. — [AI Video Bootcamp: character consistency](https://aivideobootcamp.com/blog/ai-video-visuals-character-consistency/); [AI Video Bootcamp: AI Filmmaking in 2026](https://aivideobootcamp.com/blog/ai-filmmaking-2026/); [Higgsfield: tools for consistent characters (vendor)](https://higgsfield.ai/blog/tools-for-consistent-ai-characters)
- Budget-split practice: generate most shots in Seedance and Kling, reserve Veo for one or two "hero" moments (cost-driven). — [AI Video Bootcamp: AI Filmmaking in 2026](https://aivideobootcamp.com/blog/ai-filmmaking-2026/)
- Drift control tip: use the last good frame of a shot as the input/start frame for the next shot. — [wmhub: character consistency workflow](https://wmhub.io/blog/how-to-maintain-character-consistency-in-ai-video); [flyaigh 2026 guide](https://www.flyaigh.com/blog/guide-character-consistency-2026)
- Reference-count limits conflict across sources: Nano Banana Pro described as keeping up to 5 characters in one image vs. accepting up to 8 reference images; Kling 3.0 Omni reportedly lets you attach up to seven character references to one Element. — [Higgsfield (vendor)](https://higgsfield.ai/blog/tools-for-consistent-ai-characters); [flick.art: 5 methods compared](https://flick.art/blog/img2img-consistent-character) (conflicting numbers; verify against Google/Kling docs)
- Example consumer-creator chain: Nano Banana Pro character → Kling 2.6 cinematic shots. — [Masonry canvas workflow](https://masonry.so/ai-canvas/social-media/consistent-ai-character-nanobanana-pro-and-kling-2-6-cinematic-workflow/21OFM23U1FAw)

**Curious Refuge (course/school)**
- Their "pro workflow" blog presents a character sheet with front, side and back views plus a close-up for emotional beats as the main consistency fix, using models like Midjourney or Nano Banana; "Build a Shot List and Storyboard" is a later step. (Page fetch blocked; seen via search snippet only.) — [Curious Refuge: How to Create a Professional AI Film](https://curiousrefuge.com/blog/how-to-create-an-ai-film)

**PJ Ace (Genre.ai; ads for Kalshi, Qatar Airways, NBA Finals spot) — best-documented named workflow (mostly 2025)**
- Kalshi NBA Finals ad (June 2025): wrote script → asked ChatGPT/Gemini to convert every shot into a detailed Veo 3 prompt → generated in Google Flow → if a shot failed, pasted the prompt back into the LLM for revision and retried. — [PJ Ace X thread](https://x.com/PJaccetturo/status/1943347391815651736); [PJ Ace newsletter](https://pjace.beehiiv.com/p/i-can-t-believe-disney-allowed-us-to-run-this-ai-ad-during-the-nba-finals-f77e73388ab4ca62)
- Batch size: requested only 2–3 prompts at a time (X thread) vs. up to 5 (newsletter / other summary) because LLM prompt quality drops with larger batches — sources conflict. — [X thread](https://x.com/PJaccetturo/status/1943347391815651736); [newsletter](https://pjace.beehiiv.com/p/i-can-t-believe-disney-allowed-us-to-run-this-ai-ad-during-the-nba-finals-f77e73388ab4ca62)
- Prompt rule: each prompt fully re-describes setting, character and tone "as if Veo 3 has no context of the shot before or after it." — [The Daring Creatives (blocked; snippet)](https://www.thedaringcreatives.com/creator-stories/pj-ace-nba-finals-ad/)
- Cost/volume: ~$2,000 in AI production cost, idea to on-air in 2–3 days; ~300–400 generations for ~15 usable clips (≈4–5% keep rate). — [The Daring Creatives (snippet)](https://www.thedaringcreatives.com/creator-stories/pj-ace-nba-finals-ad/); [The Creator Report](https://www.thecreatorreport.com/p/how-pj-ace-created-viral-ai-videos-built-a-7-figure-ai-ad-agency)
- Later evolution (Qatar Airways etc.): adds Figma for shot layout and Nano Banana for compositing characters into base shots, then Veo 3.1 for animation. — [The CBO: From Prompt to Primetime](https://www.thecbo.world/post/from-prompt-to-primetime-pj-ace-s-ai-breakout)
- Kalshi follow-up ad with a director made "in ONE WEEK (prompt included)". — [PJ Ace X thread](https://x.com/PJaccetturo/status/1943347391815651736)

**Promise studio / Dave Clark**
- Promise (co-founded by George Strompolos, Jamie Byrne, Dave Clark as CCO; backed by Peter Chernin's North Road and a16z) built proprietary software MUSE to integrate genAI into each production stage. — [PR Newswire launch](https://prnewswire.com/news-releases/promise-advanced-imagination-inc-unveils-new-studio-built-for-the-generative-ai-era-to-produce-films-series-and-develop-innovative-new-formats-backed-by-investments-from-the-north-road-company-and-andreessen-horowitz-promise-302309374.html); [Tubefilter](https://www.tubefilter.com/2024/11/19/promise-generative-ai-hollywood-studio-george-strompolos-jamie-byrne/)
- MUSE reportedly logs every prompt, setting and approved version ("Copyright Guardian") to support ownership, insurance and chain of title. — [Variety: AI entertainment studios](https://variety.com/vip/ai-entertainment-studios-production-promise-tcl-edglrd-asteria-1236245068)
- Google AI products integrated into MUSE (May 2025, Google AI Futures Fund investment). — [Tubefilter May 2025](https://www.tubefilter.com/2025/05/20/promise-generative-ai-startup-strategic-investment-partnership-google/amp/)
- Clark: animated feature (reported as NinjaPunk) combining genAI, traditional VFX and 3D; advises indies to use AI in previs and post rather than AI-only films; frames value as time savings. — [No Film School interview](https://nofilmschool.com/dave-clark-interview-adobe-max)

**Runway AI Film Festival 2026**
- Grand Prix ($50k): "A Face Only A Mother Could Love" (Robert Gaudette); Gold: THE WELL (Dorian & Daniel); Silver: Where Knights Fall (Mathery); also Best of Design NESSUNO (Ricardo Villavicencio), Best of New Media SYNAPTICON (Albert Barqué-Duran). Rules: must include generative video; linear narrative 3–15 min. Runway says "the vast majority" of entrants likely used its tools. Panels included Ron Howard. — [AIF 2026 Gallery](https://aif.runway.com/); [Fast Company](https://www.fastcompany.com/91565229/runway-ai-film-festival); [letsdatascience](https://letsdatascience.com/news/runway-showcases-ai-generated-shorts-to-packed-audience-3825c8ad)

**Google Flow examples**
- Google's showcase of artist-built Flow tools includes "Character Arc" (same character across ages/life stages without losing core look). — [Google blog: 5 new Flow tools designed by visual artists](https://blog.google/innovation-and-ai/models-and-research/google-labs/new-google-flow-tools/)

### Inferences
- Keep rates of ~5% (PJ Ace) mean budgets are dominated by iteration; cost-tiering (cheap models for coverage, Veo for hero shots) is now a standard production decision.
- The industry has moved from "text-to-video with descriptive prompts" (2024–mid-2025) to "reference-locked image-to-video" (late 2025–2026); 2025 PJ Ace text-prompt-only methods are partially outdated by Ingredients/Elements features.

### Gaps
- No workflow-level interviews found for 2026 Runway AIF winners; no current (2026) Dave Clark/Promise pipeline detail beyond MUSE descriptions; MUSE public availability unconfirmed.
- No direct sources found for Flow TV specific episodes/creators.
- PJ Ace's verbatim prompt text was not retrievable (X/newsletter partially paywalled/blocked).

---

## 2. All-in-one and node-based platforms: what each offers for character consistency and storyboarding

### Takeaway
Two families: (a) node/canvas tools (Figma Weave ex-Weavy, Freepik/Magnific Spaces, Krea Nodes, ComfyUI) where a character reference node is wired into every downstream generation and the graph is reusable; (b) story-first all-in-ones (Google Flow, LTX Studio, OpenArt Story, Higgsfield Popcorn/Soul ID) that bundle script → storyboard → shots with "assigned" characters. Consistency comes from either trained identity (Higgsfield Soul ID), reference injection (Ingredients/Elements/reference nodes), or project-level character assignment.

### Cited Findings

**Google Flow (Google Labs)**
- Veo 3.1 Ingredients to Video (Jan 2026 update) improves identity consistency across setting changes and background/object reuse; adds vertical video and higher-fidelity upscaling. — [Google blog: Veo 3.1 Ingredients](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/); [YourStory](https://yourstory.com/ai-story/google-veo-3-1-ingredients-to-video-update)
- Nano Banana is built into Flow's core, so images can be generated and used directly as ingredients and frames for Veo. — [Google blog: Flow updates Feb 2026](https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-updates-february-2026/)
- Gemini Omni Flash / Omni 1.1 Flash in Flow: conversational editing, stronger character consistency; 1.1 allows up to 3 s of a separate video as reference; extensions in 10-s increments up to 40 s total; single-speaker voice reference to keep a character's voice across clips (Omni Flash ingredient generations only). — [Android Authority](https://androidauthority.com/google-flow-gemini-omni-1-1-flash-video-update-3704288); [SiliconANGLE May 19 2026](https://siliconangle.com/?p=759457)
- User report: Omni 1.1 update regressed voice continuity for UGC creators (single forum post, anecdotal); another thread reports identity drift in video-to-video. — [Google AI forum: voice regression](https://discuss.ai.google.dev/t/critical-regression-gemini-omni-1-1-flash-update-destroyed-conversational-voice-continuity-for-ugc-creators/182433); [Google AI forum: identity drift](https://discuss.ai.google.dev/t/major-identity-drift-and-character-consistency-failure-in-video-to-video-generation/173742)
- Scenebuilder: add a liked clip and create next shots with Gemini assisting consistency; FAQ says Scenebuilder resets when leaving a project (saved state "coming soon" — may be outdated). — [Flow FAQ](https://labs.google/fx/tools/flow/faq)

**Figma Weave (formerly Weavy; acquired by Figma)**
- Figma's guidance: consistency comes from the workflow around each generation, not prompting; character reference nodes feed every storyboard frame; swapping in a new script carries character and lighting references through; a turnaround workflow generates front/side/back/3/4 from the same reference; animation starts from approved keyframes then short shots. (Vendor pages.) — [Figma: AI character consistency](https://www.figma.com/resource-library/ai-character-consistency/); [Figma: AI storyboard generator (Weave)](https://www.figma.com/solutions/ai-storyboard-generator-weave/); [Figma: AI character sheet generator](https://www.figma.com/solutions/ai-character-sheet-generator/); [Figma: how to make animated videos](https://www.figma.com/resource-library/how-to-make-animated-videos/)
- Weavy help center has a sample consistent-character workflow. — [Weavy help](https://help.weavy.ai/en/articles/12344493-how-can-i-create-a-consistent-character-on-figma-weave)
- Case study: an AI music video used two dedicated Weave workflows, one per main character, across dozens of shots. — [Contra community case study](https://contra.com/community/opwu4Kn0-ai-music-video-production-figma-weave)
- Figma positions Weave as making the creative process repeatable and connected to Figma design files. — [Figma blog: TL;DR on Figma Weave](https://www.figma.com/blog/the-tldr-on-figma-weave/); [Connecting Figma and Weave](https://www.figma.com/blog/connecting-figma-and-weave/)

**Freepik Spaces (Freepik now rebranded as Magnific)**
- Launched Nov 2025: node-based infinite canvas to build/share AI workflows; built-in Magnific upscaling; templates; free tier limited (one review: 3 Spaces). Freepik now appears under the Magnific brand. — [Freepik blog: Introducing Spaces](https://www.freepik.com/blog/introducing-spaces); [Magnific Spaces](https://www.magnific.com/ai/spaces); [TechRadar](https://www.techradar.com/pro/software-services/the-5-key-takeaways-creative-teams-need-to-know-about-freepik-spaces); [Business Wire Nov 2025](https://www.businesswire.com/news/home/20251104023735/en)

**Krea Nodes**
- Node builder chaining 50+ image/video/audio/3D models; workflows can be turned into shareable apps; requires paid Basic plan (~$9/mo or $5/mo yearly); model availability rotates quarterly. (Krea-authored comparison.) — [Krea docs: Nodes](https://docs.krea.ai/user-guide/features/nodes.md); [Krea: Freepik Spaces vs Krea Nodes](https://www.krea.ai/index/freepik-spaces-vs-krea-nodes)

**Higgsfield (Popcorn, Soul ID)**
- Popcorn: AI storyboarding that builds visually consistent scenes from text + reference images; generates new shots of a reference character from different camera angles/lighting. — [Higgsfield Popcorn](https://higgsfield.ai/storyboard-generator); [Higgsfield: keep AI persona consistent with Popcorn](https://higgsfield.ai/blog/how-to-keep-ai-persona-consistent-higgsfield-popcorn)
- Soul ID: trained identity model from ~20+ reference photos, reusable across projects/models on the platform; more time/material than lighter methods; one identity per model. — [Higgsfield: best AI video consistent characters](https://higgsfield.ai/blog/best-ai-video-consistent-characters); [Higgsfield tools guide](https://higgsfield.ai/blog/tools-for-consistent-ai-characters)

**LTX Studio**
- Storyboard-first: define shots in a storyboard, generate each, arrange on a timeline; Brand Kit for visual consistency; LTX criticizes Higgsfield as preset-based without pre-production planning (competitor marketing). — [LTX Studio vs Higgsfield](https://ltx.studio/alternatives/higgsfield); [Higgsfield all-in-one guide](https://higgsfield.ai/blog/how-to-generate-ai-video-all-in-one-platforms); [Luma review of LTX Studio](https://lumalabs.ai/news/ltx-studio-review)

**OpenArt Story**
- Keeps script, storyboard, characters, voices and editable segments in one narrative workflow; consistency via character assignment and voice assignment across scenes. (Vendor.) — [OpenArt blog](https://openart.ai/blog/best-ai-video-generators-for-storytelling/)

**Kling 3.0 / others**
- Kling Video 3.0: text/image-to-video, native audio, multi-shot generation, element references, 3–15 s clips. — [Elser.ai stack guide](https://www.elser.ai/blog/best-ai-music-video-creation-stack-2026)

### Inferences
- Node tools win when a creator produces recurring content with the same character (template the graph once, swap script); story-first tools win for one-off narratives by non-technical users.
- Freepik→Magnific rebrand and Weavy→Figma Weave mean many 2025 tutorials use outdated names.

### Gaps
- No independent head-to-head benchmarks of consistency across these platforms; nearly all claims are vendor-authored.
- ComfyUI-specific 2026 workflows (e.g., current identity adapters, LoRA training practice), Invideo, Hedra Studio and Runway Workflows details not retrieved in this pass.

---

## 3. How LLMs are used (scripts, shot lists, character bibles, prompt conversion) and published templates

### Takeaway
LLMs act as the "writers' room + 1st AD + prompt engineer": they expand concept → script → shot list, author a text character bible, and convert each shot into a self-contained, model-specific prompt (re-stating character, setting, tone each time). The most complete published template found is the open-source Claude skill set "ai-film-pipeline" (MIT), with bible/shot-list/generation-log templates and a QC step.

### Cited Findings
- PJ Ace: LLM converts script shots into Veo prompts in small batches; failed shots go back to the LLM for revision. — [PJ Ace X thread](https://x.com/PJaccetturo/status/1943347391815651736)
- Shot list treated as "production contract"; deviating mid-production is how films lose coherence; keep script, shot list and character notes in Claude Projects for persistent context; store character data in one location all stages read from; approve character sheets and shot list by hand before generating because errors repeat in every later shot. — [MindStudio: one-person short film workflow](https://mindstudio.ai/blog/ai-one-person-short-film-production-workflow); [MindStudio: Claude Code + MCP film workflow](https://www.mindstudio.ai/blog/ai-film-production-workflow-claude-code-mcp); [HackerNoon: AI filmmaking checklist](https://hackernoon.com/the-ai-filmmaking-checklist-that-saved-me-weeks-of-regeneration)
- Sub-$200 short with Claude + Seedance described. — [MindStudio: short film under $200](https://www.mindstudio.ai/blog/how-to-make-ai-short-film-under-200-claude-seedance)
- ChatGPT "production bible" approach from a chosen concept. — [DEV: ChatGPT idea to short film](https://dev.to/wplacetool/how-i-use-chatgpt-to-go-from-a-dumb-idea-to-a-full-ai-generated-short-film-no-hollywood-budget-4mno)
- **Open-source template — Gregory-Esman/ai-film-pipeline (Claude skills, MIT):** guided phases Discovery → Worldbuilding → Character builds → World builds → Shot list → Generation → Music/Title → Post. Skills: `banana-pro-director` (image prompts: face locks, outfits on mid-gray seamless, 6-panel character sheets, scene plates, outfit swaps), `cinema-worldbuilder` (Seedance video prompts in ten labeled blocks from "Scene & Mood → Frame Map → Subject Lock → … → Capture Realism → Camera Capture"; "density discipline (280–400 words single-shot — shorter prompts render better)"; cameras described by behavior not brand), `ai-film-director` (orchestrator), `video-qa` (ffmpeg extracts frames at 1 fps and compares to locked references). Generation happens outside Claude on Seedance 2.0 hosts (ArtCraft, Higgsfield, fal.ai, BytePlus ModelArk); images via Nano Banana Pro/GPT image/Soul Cinema; music Suno; upscaling Topaz Video. Templates: character/environment/prop bibles, shot list, generation log, Suno music prompt, title-card prompt. — [ai-film-pipeline README](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md); [CLAUDE.md](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/CLAUDE.md)
- Third-party prompt generators exist (custom GPTs for Nano Banana Pro; Promptify for Veo/Nano Banana). — [Medium: automating Nano Banana Pro](https://medium.com/@ziadilotfi/how-i-automated-nano-banana-pro-to-10x-my-content-output-e27573e9b0a4); [Promptify](https://www.promptify.pro/)
- No Film School: simple AI prompts for indie pre-production. — [No Film School](https://nofilmschool.com/6-simple-ai-prompts)

### Inferences
- The emerging best practice is "agentic" filmmaking: an LLM with file access (Claude Code/Projects/Cowork) owns the bible + shot list + generation log, and a QC agent checks frames against references — effectively a production-office pattern.
- Prompt style is model-specific (e.g., Seedance `@imageN` tags, Veo full re-description), so LLM conversion from a model-agnostic shot list to per-model prompts is a key step.

### Gaps
- No official system prompts from Google/OpenAI/Anthropic for filmmaking found; Curious Refuge prompt templates not accessible.

---

## 4. Asset management: character bibles, reference folders, naming, seeds, canonical sets, versioning

### Takeaway
Practitioners maintain a single "source of truth": a locked canonical reference pack (face lock + multi-view sheet on neutral background + outfits), a text bible per character/environment/prop, a shot list, and a generation log recording every prompt/setting/approved take. Seeds matter less with reference-based models; references and logs are the versioning unit.

### Cited Findings
- ai-film-pipeline project layout: `projects/<name>/` with bibles, shot list, generation log, `references/{characters,environments,props,titles}/`, `clips/`, `audio/`, `prompts/`, `qc-reports/`; lowercase-hyphen project names (e.g., `bmw-m5-spot`); `character-bible-*.md`, `environment-bible-*.md`; Seedance `@imageN` tags mapped to numbered upload order; 6-panel reference sheets; mid-gray seamless (not white) background for character builds. — [ai-film-pipeline README](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)
- Character sheet standard: front, side, back, plus emotional close-up. — [Curious Refuge (snippet)](https://curiousrefuge.com/blog/how-to-create-an-ai-film)
- Reference sheet in the film's lighting; 3–5 angle images uploaded. — [AI Video Bootcamp](https://aivideobootcamp.com/blog/ai-video-visuals-character-consistency/)
- Studio-grade logging: Promise MUSE records every prompt, setting and approved version for chain of title. — [Variety](https://variety.com/vip/ai-entertainment-studios-production-promise-tcl-edglrd-asteria-1236245068)
- Per-character dedicated workflows (Weave) as asset-management pattern. — [Contra case study](https://contra.com/community/opwu4Kn0-ai-music-video-production-figma-weave)
- Higgsfield Soul ID as persistent reusable identity asset across projects. — [Higgsfield](https://higgsfield.ai/blog/best-ai-video-consistent-characters)
- Kling Elements / Veo Ingredients as platform-side saved references. — [AI Video Bootcamp](https://aivideobootcamp.com/blog/ai-filmmaking-2026/)

### Inferences
- A generation log doubles as legal documentation (chain of title / consent proof), linking asset management to section 8.

### Gaps
- No authoritative source on seed usage practices in 2026 closed models; DAM tools (Frame.io, Eagle, Notion) not covered in sources retrieved.

---

## 5. Audio: voice cloning, lip sync, music, sound design

### Takeaway
Typical 2026 music-video/talking-character stack: Suno (v5.5) for music, ElevenLabs for voice, native-audio video models (Veo 3.1, Kling 3.0) for dialogue shots, and a dedicated lip-sync pass (Hedra Character-3, Kling Lip Sync, Sync.so, Runway Act-Two, HeyGen Avatar IV) for singing close-ups; then edit in a conventional NLE.

### Cited Findings
- Stack: Suno v5.5 → Kling 3.0 or Veo 3.1 → HeyGen Avatar IV or Hedra Character 3 for singing close-ups → conventional editor. — [Elser.ai: best AI music video stack 2026](https://www.elser.ai/blog/best-ai-music-video-creation-stack-2026)
- Lip-sync options: Sync.so, Hedra Character-3 (whole-face), Runway Act-Two, Kling, HeyGen; Kling Lip Sync can apply ElevenLabs audio to a neutral (silent) video. — [Freebeat: Suno music video workflow](https://freebeat.ai/articles/suno-music-video-workflow-8-tools-and-techniques-to-go-from-song-to-finished-video); [Kapwing](https://kapwing.com/resources/ai-music-video)
- Tips: test the chorus first (15–20 s shows if singer design and lip sync hold); export short vocal sections for lip-sync, keep full mix for final timeline; keep a backup lip-sync tool since manual fixes are common. — [Elser.ai](https://www.elser.ai/blog/best-ai-music-video-creation-stack-2026); [Freebeat](https://freebeat.ai/articles/suno-music-video-workflow-8-tools-and-techniques-to-go-from-song-to-finished-video)
- Suno's off-platform download policy changed Sept 3, 2026 — check terms before publishing. — [Analytics Insight: Suno music video 2026](https://www.analyticsinsight.net/artificial-intelligence/how-to-generate-a-suno-music-video-in-2026)
- Flow/Omni voice reference keeps character voice across clips (with reported regressions). — [Android Authority](https://androidauthority.com/google-flow-gemini-omni-1-1-flash-video-update-3704288); [Google forum](https://discuss.ai.google.dev/t/critical-regression-gemini-omni-1-1-flash-update-destroyed-conversational-voice-continuity-for-ugc-creators/182433)
- OpenArt Story assigns voices per character to reduce voice drift. — [OpenArt](https://openart.ai/blog/best-ai-video-generators-for-storytelling/)
- ElevenLabs offers a Scale tier for API/volume users. — [ElevenLabs Scale tier](https://elevenlabs.io/scale-tier)

### Gaps
- No primary-source detail retrieved on ElevenLabs Professional Voice Cloning consent/verification flow, Udio status in 2026, or AI sound-design tools (e.g., ElevenLabs SFX, MMAudio). The "~90% lip-sync accuracy" figure from Freebeat is self-reported marketing.

---

## 6. Editing and finishing: upscaling, color, editors

### Takeaway
Finishing is still done in conventional NLEs; upscaling is typically Topaz Video (video) and Magnific (images, now also the Freepik brand), with platform-native upscalers (Veo 3.1 higher-fidelity upscaling, Spaces' built-in Magnific) increasingly used.

### Cited Findings
- Topaz Video named as the upscaler in the ai-film-pipeline; Post = edit in an NLE outside the agent. — [ai-film-pipeline README](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)
- Freepik Spaces has built-in Magnific upscaling; Freepik rebranded as Magnific. — [Magnific Spaces](https://www.magnific.com/ai/spaces); [Freepik blog](https://www.freepik.com/blog/introducing-spaces)
- Veo 3.1 update adds higher-fidelity upscaling in Flow. — [YourStory](https://yourstory.com/ai-story/google-veo-3-1-ingredients-to-video-update)
- Music-video guides end with assembly in a conventional editor (CapCut/Dreamina ecosystem also offers AI music-video tooling). — [Elser.ai](https://www.elser.ai/blog/best-ai-music-video-creation-stack-2026); [Dreamina/CapCut](https://dreamina.capcut.com/resource/ai-music-video)

### Gaps
- No 2026 sources retrieved specifically comparing Premiere vs DaVinci Resolve vs CapCut for AI footage, or on color workflows (e.g., grading AI clips to match, film grain to hide artifacts). Treat editor choice as not evidenced here.

---

## 7. Developer route: selfie → character sheet → images/videos via APIs

### Takeaway
A typical architecture: upload selfie(s) → (consent + identity verification) → image model (Nano Banana Pro via Gemini API/fal) generates a multi-view character sheet stored as canonical refs → per-scene keyframes with refs → image-to-video (Kling 3.0, Seedance 2.0, Veo 3.1) via aggregator (fal.ai, Replicate, WaveSpeed) with async queue/webhooks → optional lip sync/TTS → ffmpeg assembly + QC. Costs: ~$0.14–0.15 per Nano Banana Pro image on fal; video ~$0.07–0.42/s depending on model/tier/audio.

### Cited Findings
- Nano Banana Pro ≈ $0.15/image on fal (another platform $0.14); one source lists $0.015/image for Nano Banana 2/Pro (likely error or different tier — conflicting). — [markaicode: fal.ai pricing Nov 2026](https://markaicode.com/pricing/fal-ai-pricing/); [teamday: fal pricing 2026](https://www.teamday.ai/blog/fal-ai-pricing-2026); [fal pricing](https://fal.ai/pricing)
- Veo 3.1: ~$0.20/s without audio, $0.40/s with audio (720p/1080p); another provider $0.40/s 720–1080p, $0.60/s 4K. One source says Veo 3.1 leaves fal on Nov 17, 2026 — verify availability. — [fal Veo 3.1 fast](https://fal.ai/models/fal-ai/veo3.1/fast); [markaicode](https://markaicode.com/pricing/fal-ai-pricing/); [Invideo: AI video model pricing Aug 2026](https://invideo.io/blog/ai-video-model-pricing)
- Kling Video v3 ≈ $0.14/s, Kling v2.5 ≈ $0.07/s on fal; Kling 3.0 Pro listings range $0.11/s to $0.42/s (4K with audio). 5-s clip ≈ $0.075 (MiniMax cheap tier) to $0.70 (Kling v3 Pro). fal reportedly has a 2-concurrent-request limit on base tiers. — [markaicode](https://markaicode.com/pricing/fal-ai-pricing/); [Invideo pricing](https://invideo.io/blog/ai-video-model-pricing); [WaveSpeed pricing](https://wavespeed.ai/pricing)
- Veo 3.1 and Nano Banana Pro accessible via Google AI Studio (reportedly free tier at time of writing; verify). — [AI Video Bootcamp](https://aivideobootcamp.com/blog/ai-filmmaking-2026/)
- Agentic pipeline via Claude Code + MCP calling generation APIs. — [MindStudio](https://www.mindstudio.ai/blog/ai-film-production-workflow-claude-code-mcp); [ai-film-pipeline](https://raw.githubusercontent.com/Gregory-Esman/ai-film-pipeline/main/README.md)
- Krea Nodes can turn workflows into shareable apps (no-code "app" route). — [Krea docs](https://docs.krea.ai/user-guide/features/nodes.md)

### Inferences
- Rough unit economics for "selfie → 6-panel sheet → 6 keyframes → six 5-s clips": ~12 images × $0.15 ≈ $1.80 + 30 s video × $0.14 ≈ $4.20 → ~$6 per finished 30-s piece before retries; at a 20–30% keep rate, multiply video cost 3–5x (inference from cited unit prices).
- Model churn (e.g., Veo leaving fal) argues for a provider-abstraction layer and storing canonical references independent of any one platform.

### Gaps
- No primary OpenAI image/Sora API pricing or Replicate pricing retrieved; no published reference architectures from fal/Replicate for selfie apps found.

---

## 8. Legal / ethical: likeness consent, platform policies, commercial rights, watermarking

### Takeaway
Likeness law in the US is still state-led; the federal NO FAKES Act (S.4591 / H.R.8915, 2026) cleared Senate Judiciary in June 2026 but has not become law (a Sept 30, 2026 floor block is reported by one source). Platforms are building consent-based likeness tools (YouTube likeness detection requires ID + selfie video). Google extends SynthID/C2PA verification across Search, Chrome and Gemini.

### Cited Findings
- NO FAKES Act of 2026 (S.4591): right to authorize digital replicas of voice/likeness; non-assignable during life but licensable; survives death; notice-and-takedown with counter-notice; platform liability with knowledge of non-consent. Senate Judiciary advanced it (unanimous vote, June 2026; dates cited as June 18 or 22). — [govinfo bill summary](https://www.govinfo.gov/bulkdata/BILLSUM/119/s/BILLSUM-119s4591.xml); [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/06/senate-judiciary-committee-advances-legislation-to-protect-name); [S&P Global](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/6/senate-judiciary-advances-no-fakes-act-on-unanimous-vote-103007539); [ByteBack Law Aug 2026](https://www.bytebacklaw.com/2026/08/a-federal-shift-in-ai-and-the-right-of-publicity-no-fakes-act-advances-in-congress/)
- Report that Sen. Ted Cruz blocked unanimous-consent passage on Sept 30, 2026 — single source, unverified. — [Wikipedia: No Fakes Act](https://en.wikipedia.org/wiki/No_Fakes_Act)
- Implications for creator marketing / entertainment deal terms. — [Storika guide](https://www.storika.ai/guides/ai-likeness-rights-creator-marketing); [Kaufman & Canoles](https://www.kaufcan.com/newsroom/news/the-no-fakes-act-moves-forward-how-ai-voice-and-likeness-rights-could-reshape-entertainment-deals); [Deepfake law tracker](https://www.afterlife.ai/deepfake-laws-by-country)
- YouTube likeness detection: experimental, 18+, channel owner/manager; ID + selfie-video verification; only matches enrolled consenting creators; discards non-matching face data; face only (audio planned); expanded to talent agencies/celebrities and (Mar 2026) civic leaders/journalists; may flag creators' own real uploads. — [YouTube Help](https://support.google.com/youtube/answer/16440338); [YouTube blog: civic leaders & journalists](https://blog.youtube/news-and-events/expanding-likeness-detection-civic-leaders-journalists/); [Tubefilter Mar 2026](https://tubefilter.com/2026/03/11/youtube-ai-deepfake-likeness-detection-celebrities-journalists); [Axios Sept 2025](https://www.axios.com/2025/09/16/youtube-ai-likeness-detection-deepfakes)
- Google extended SynthID and C2PA verification to Search, Chrome and the Gemini app for audio, video and images (Romanian-language Google blog). — [Google blog (RO)](https://blog.google/intl/ro-ro/produse/youtube-noi-instrumente-pentru-protectia-creatorilor-si-transparenta-utilizarii-ai/)
- Sora: Hollywood Reporter excerpt says the Sora app was flooded with IP and real-person likenesses, OpenAI curtailed MLK/IP deepfakes, and that OpenAI "shut Sora down" — timeline unclear/unverified. — [Hollywood Reporter](https://hollywoodreporter.com/business/digital/youtube-ai-deepfake-detection-tool-1236569593)
- Studio practice: logging prompts/versions for chain of title and insurance (Promise MUSE). — [Variety](https://variety.com/vip/ai-entertainment-studios-production-promise-tcl-edglrd-asteria-1236245068)
- Suno download/usage terms changed Sept 3, 2026 — check commercial rights. — [Analytics Insight](https://www.analyticsinsight.net/artificial-intelligence/how-to-generate-a-suno-music-video-in-2026)

### Inferences
- Apps letting users upload selfies should collect explicit consent, verify the uploader is the depicted person (liveness/ID like YouTube's model), and block third-party faces — aligning with the NO FAKES direction and platform policies.

### Gaps
- Not retrieved: Sora cameo consent mechanics and current Sora status; per-tool commercial-use terms (Kling, Higgsfield, Midjourney, ElevenLabs); EU AI Act Art. 50 labeling timeline; Denmark likeness-copyright law; TikTok/Meta AI-label policies; public SynthID Detector availability.
