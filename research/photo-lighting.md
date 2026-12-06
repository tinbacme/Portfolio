# Photography lighting: why ours falls short, and how editorial light works

Research only (Dec 2026). It covers lighting, the part of composition our images are weakest at, and how to get it right with the image model.

## Diagnosis: what is wrong with our light

### Measured (luminance, CIELAB L\*)

| Set | Blacks (p5) | Whites (p95) | Falloff across frame | Directional gradient | Shadow area | Deep shadow | Local contrast |
|---|---|---|---|---|---|---|---|
| Composition references (9) | 16.7 | 85.2 | 35.3 | 14.5 | 19.0% | 11.0% | **4.46** |
| Direction test (14) | 17.2 | 89.0 | 36.7 | 15.2 | 18.0% | 9.6% | **3.40** |
| Scenes round 4 (4) | 10.0 | 93.1 | 54.3 | 36.2 | 22.3% | 14.5% | 4.06 |
| Approved sun-washed set (18) | 23.7 | 86.2 | 27.8 | 10.8 | 11.8% | **1.7%** | 3.83 |

- "Falloff" is the brightness spread between the brightest and darkest ninth of the frame.
- "Directional gradient" is the left-right or top-bottom difference.
- "Local contrast" is the median standard deviation in small blocks, a proxy for how much the light models surfaces and texture.

**What the numbers say:**
- **The overall exposure is fine:** blacks, whites and frame-level falloff in the direction test almost match the references.
- **The light doesn't sculpt:** local contrast is about 25% lower in our images. Surfaces are evenly lit, so forms, faces, fabric and materials look smooth and rendered rather than modelled by a source.
- **The sun-washed set has almost no real shadow** (1.7% deep shadow against 11%), so it reads flat.
- **The round-4 scenes swing the other way:** more falloff and direction than the references, which reads as harsh flash rather than considered light.

### Seen in the reviews (independent reviews of every round)

- **Shadows that disagree:** the model and the hands cast shadows in different directions in one frame, and a shadow under a raised edge has no source.
- **Shadows that don't match the object:** a wall shadow shows a slot the object doesn't have.
- **Light with no source:** golden sun patches on a floor in a neutral indoor scene; a background lit as evenly as the subject under "direct flash", when flash should fall off.
- **Light asked for but not delivered:** flash came back as soft daylight until it was described by its evidence (a hard shadow and a darker background).
- **Render perfection:** an even, shadowless "catalogue" light everywhere, which is part of why still lifes read as CGI.

**The root cause:** our prompts named a light ("even daylight", "flash", "soft side light") but never described **where the light comes from, how big and hard it is, how much fill there is, and what that does to shadows and the background**. The model fills the gap with its default: an averaged, everywhere light. Grading can shift tones, but it **cannot create** direction, modelling or correct shadows. That has to happen at generation.

## How editorial light works

1. **One motivated key source.** Every frame has one main light with a reason to exist: a window, the sun, a desk lamp, a projector, an on-camera flash. In film language this is *motivated lighting*: the light comes from a visible or implied source in the scene. Interiors by day are usually motivated by windows, and at night by a desk lamp or other practical light.
2. **Direction sculpts.** Side light and back light create shadows, and shadows create depth. Light from the camera position (flat front light) erases form unless it is a deliberate flash look.
3. **Quality comes from size and distance.** A small or distant source gives hard light with crisp shadow edges. A large or close source gives soft light with gradual edges. A subject farther from a window gets a smaller, harder light.
4. **The ratio sets the mood.** Key-to-fill ratio is about 2:1 for friendly and commercial, 4:1 as the editorial starting point, and 8:1 for dramatic. Our "even" light is roughly 1:1, which is the stock-photo ratio.
5. **Falloff gives depth.** Light weakens quickly with distance, so the subject near the source is bright and the room behind drops darker. Direct flash is the extreme case: the subject is bright and the background goes dark fast.
6. **Shaping by taking light away.** Still-life and portrait photographers use flags and black cards (*negative fill*) to stop light bouncing back into the shadows, which keeps forms crisp and moody. One soft or hard light with a black card opposite is a standard still-life setup.
7. **Raking light reveals texture.** A low, side-on light skims across a surface and shows grain, foam texture and paper fibre. Straight-on light hides it.
8. **Colour temperature contrast.** A warm practical light (a lamp) against cool window light adds depth and time of day. Matching or contrasting colour temperatures is a deliberate choice.
9. **Catchlights show where the light is.** The shape of the reflection in the eyes reveals the light. Martin Schoeller's close-ups use tall vertical lights placed very close on both sides of the face, which gives his distinctive twin vertical catchlights.

## Lighting recipes for the chosen directions

Each recipe is one source, a direction, a quality, a ratio and falloff, and what the shadows must look like.

| Recipe | After | Use for | Setup in words the model can act on |
|---|---|---|---|
| **North-window side light** | Irving Penn's daylight studio | Corner portraits, One-minute sculptures, calm interiors | One large window to the left, out of frame; the subject about 1 m from it; light falls off to the right; the shadow side of the face and body goes dark (about 4:1), with a black wall or card on the right adding no fill; the background darker than the subject. |
| **Raking hard sun** | Paul Outerbridge, our sun-washed look | Material crops, Designed light, still lifes | Low sun from one side, about 20° above the surface, skimming across it; one crisp hard shadow per object, all parallel and pointing the same way; texture visible; shadows lifted slightly by the sun-washed grade, not erased. |
| **Direct on-camera flash** | Juergen Teller, Apartamento | Lived-in documentary, deadpan sculptures | One small flash on the camera, pointing straight at the subject: frontal, flat, bright on the subject; a thin hard dark shadow outline just behind the subject's edges on the wall; the background falls off darker the farther it is; warm lamps in the background stay warm. |
| **Overhead soft box** | Typology and catalogue photography | Iteration grids, object singles | One large soft source directly above, slightly forward; every object lit identically; a small soft contact shadow under each, no cast shadows across the grid; even, but not flat: each form shows a highlight on top and darkening sides. |
| **Twin vertical strips** | Martin Schoeller | Big-head close-ups (real photos of Tin) | Two tall narrow lights very close on the left and right of the face; even, shadowless and hyper-detailed; twin vertical catchlights in each eye; a slightly darker strip down the centre of the face. |
| **Motivated practical (night)** | Film interiors | Hybrid moments at home | A desk lamp as the only key, warm; cool blue window light as faint fill on the far side; pools of light and dark across the room; nothing evenly lit. |

## How to tell the image model

1. **Name one source and its position:** "one large window out of frame on the left", not "soft daylight".
2. **Describe the evidence, not the label.** Say what the light does: "a crisp shadow falls to the right of every object", "the wall behind is two stops darker than her face", "twin vertical catchlights". Labels like "flash" or "studio light" were ignored or misread; evidence was followed (WB-B, round 4).
3. **State the ratio and the fill** in plain words: "the shadow side stays dark, no fill" for 4:1 or more; "a white card softens the shadows" for about 2:1.
4. **Give every shadow a direction and make it consistent:** "all shadows fall to the lower right". This is our most frequent physical error.
5. **Say where the falloff goes:** "the room behind falls into shade".
6. **Keep it short:** one source clause plus one evidence clause beats a list of lighting adjectives. Remove "even", "bright and airy", "soft everywhere" and "evenly lit" from shared prompt blocks, since they cancel the direction.
7. **Draw the light into the layout sketch:** shade the shadow side and the cast shadows in the grey-block sketch, and mark the source with an arrow or a bright edge. The sketch controlled composition reliably in tests, so it should control light the same way. This is untested.
8. **Grade after, never to fix light:** the grade sets white balance, tone and saturation; it can't add direction. Measure local contrast and shadow area after generation, and regenerate images that come out flat.

## Suggested test (when ready)

Take three shots from the chosen directions (an iteration grid, a One-minute sculpture, a documentary frame), each with two or three of the recipes above. That is about eight images, half of them with the light drawn into the sketch. Measure local contrast, shadow area and falloff against the references, check shadow consistency by eye, and have Fable review them.

## Sources

- [Howlett Photography: still life lighting, beginner to professional](https://www.howlettphoto.com/howlett/still-life-photography-lighting-setup-beginner-to-professional-guide)
- [Wikipedia: Flag (lighting)](https://en.wikipedia.org/wiki/Flag_(lighting))
- [Colbor: negative fill techniques](https://www.colborlight.com/blogs/articles/negative-fill-light-techniques)
- [Frame & Focal: negative fill](https://frameandfocal.com/photography-tips/how-improve-your-photographs-using-negative-fill-598516)
- [B&H Explora: scrims and flags for portraits](https://www.bhphotovideo.com/explora/photography/tips-and-solutions/using-scrims-and-flags-for-portraits)
- [Medium: dark and moody still life with a single light](https://medium.com/full-frame/dark-and-moody-still-life-images-3ac99581be89)
- [Lehmann Maupin: Juergen Teller](https://www.lehmannmaupin.com/artists/juergen-teller/biography)
- [Wikipedia: Juergen Teller](https://en.wikipedia.org/wiki/Juergen_Teller)
- [The Talks: Juergen Teller interview](https://the-talks.com/interview/juergen-teller/)
- [What Camera Gear: Juergen Teller](https://www.whatcameragear.com/2025/07/juergen-teller.html)
- [Photogpedia: Irving Penn](https://photogpedia.com/irving-penn/)
- [Flickr Strobist: Irving Penn Small Trades lighting](https://www.flickr.com/groups/71917374@N00/discuss/72157622790624637/)
- [The First Frame: window light](https://thefirstframephoto.com/posts/window-light-indoor-natural-light-photography)
- [Luminencent: lighting ratios](https://luminencent.wordpress.com/2017/01/01/lighting-ratios/)
- [Frame & Focal: portrait lighting patterns](https://frameandfocal.com/shooting-techniques/9-types-portrait-lighting-every-photographer-should-know-487197)
- [StudioBinder: motivated lighting](https://www.studiobinder.com/blog/what-is-motivated-lighting/)
- [No Film School: practical lights primer](https://nofilmschool.com/2015/07/practical-light-primer-how-practical-lighting-bring-cinematography-to-life)
- [No Film School: motivated lighting](https://nofilmschool.com/2019/08/motivated-lighting)
- [Smithsonian: the technique behind Martin Schoeller's photography](https://www.smithsonianmag.com/legacy_blog/the-technique-behind-martin-schoellers-photography/)
- [Fstoppers: lighting diagrams, the Martin Schoeller portrait](https://fstoppers.com/fstoppers-lighting-diagrams-the-martin-schoeller-portrait)
- [PhLearn: Martin Schoeller lighting](https://phlearn.com/tutorial/martin-schoeller-lighting/)
- [Lensrentals: Schoeller-style lighting](https://www.lensrentals.com/blog/?p=42811)
- [Luma: AI lighting prompts](https://lumalabs.ai/news/ai-lighting-prompts)
- [Artlist: controlling lighting with AI prompts](https://artlist.io/blog/ai-lighting-prompts/)
- [Atlas Cloud: GPT Image lighting and composition tips](https://www.atlascloud.ai/nl/blog/guides/beyond-the-prompt-7-advanced-gpt-image-tips-for-perfect-lighting-and-composition)
- [PromptZone: a practical lighting vocabulary for AI image prompts](https://www.promptzone.com/arlo_mensah/a-practical-lighting-vocabulary-for-ai-image-prompts-544f)
