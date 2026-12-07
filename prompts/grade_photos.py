"""Colour-grade brand photos toward a measured reference look.

Profiles (CIELAB targets measured from reference photos):
  film       Tin's sun-washed references (prompts/refs/sunwashed/): lifted charcoal blacks
             (L5 ~19), soft highlight rolloff (L95 ~88), warm whites (b* ~8), natural chroma ~17.
             Adds a gentle highlight glow.
  brandbook  the earlier bright, clean-white look (L5 ~11, L95 ~90, chroma ~18, b* ~5).
Each photo is tone-mapped part of the way (strength) toward the profile's L* percentiles,
its white balance is moved toward the profile, chroma is scaled toward the target, and
near-white highlights are pulled to the profile's white tint; coloured areas keep their colour.

    python3 prompts/grade_photos.py in.png [more.png ...] --out folder --profile film --camera

Two grades:
  sun-washed (default)  sunlit and outdoor scenes, matched to prompts/refs/sunwashed:
    python3 prompts/grade_photos.py pw-*.png pl-*.png ph-*.png --out folder
  neutral               indoor daylight and flash scenes, matched to prompts/refs/neutral
                        (cleaner whites, deeper blacks, brighter highlights):
    python3 prompts/grade_photos.py scene-*.png --out folder --match-set prompts/refs/neutral --clean
  unify                 a mixed set (sunny outdoor + moody indoor): shared paper white, warm-neutral whites,
                        deeper, less cyan skies, fine grain; each image keeps its own light
    python3 prompts/grade_photos.py set/*.png --out folder --unify
  light touch           low-key, lamp-lit or strongly directional images: fine grain only, tone and colour untouched
    python3 prompts/grade_photos.py night-*.png --out folder --light-touch
  (--clean: contemporary digital look; no glow or vignette, fine grain near the references' level,
   slightly warm neutral whites, saturation capped so wood and skin don't go orange.)
"""
import argparse, os
import numpy as np
from PIL import Image

PCT = [0, 5, 25, 50, 75, 95, 100]
PROFILES = {
    # Tin's bright-lifestyle board (prompts/refs/bright-lifestyle/tiles): bright, neutral whites, deep blacks, clean colour.
    # Per-image use pulls every frame into the same range, so a mixed set reads as one.
    "board": dict(L=np.array([0.0, 11.0, 40.7, 63.9, 84.0, 94.0, 98.0]), chroma=15.0, a=1.0, b=4.0, hi_b=1.0,
                  k_range=(0.85, 1.25), glow=0.0),
    # board, brighter and softer: lifted shadows and mids, neutral whites (Tin: "too dark and harsh")
    "board_bright": dict(L=np.array([0.0, 20.0, 50.0, 68.0, 86.0, 95.0, 98.0]), chroma=14.0, a=0.5, b=1.5, hi_b=0.0,
                         k_range=(0.85, 1.2), glow=0.0),
    "film": dict(L=np.array([2.5, 19.4, 51.2, 70.9, 82.2, 87.6, 92.0]), chroma=16.7, a=3.7, b=12.5, hi_b=8.3,
                 k_range=(0.7, 1.6), glow=0.14),
    "brandbook": dict(L=np.array([0.0, 10.67, 41.1, 63.77, 79.96, 90.35, 99.93]), chroma=18.2, a=5.8, b=12.5,
                      hi_b=5.0, k_range=(1.0, 2.0), glow=0.0),
}
REF_L = PROFILES["brandbook"]["L"]
def srgb_to_lab(rgb):
    c = rgb/255.0
    c = np.where(c<=0.04045, c/12.92, ((c+0.055)/1.055)**2.4)
    M = np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz = c @ M.T / np.array([0.95047,1.0,1.08883])
    f = np.where(xyz>0.008856, np.cbrt(xyz), 7.787*xyz+16/116)
    L = 116*f[...,1]-16; a = 500*(f[...,0]-f[...,1]); b = 200*(f[...,1]-f[...,2])
    return np.stack([L,a,b],-1)
def lab_to_srgb(lab):
    L,a,b = lab[...,0],lab[...,1],lab[...,2]
    fy=(L+16)/116; fx=fy+a/500; fz=fy-b/200
    f=np.stack([fx,fy,fz],-1)
    xyz=np.where(f**3>0.008856, f**3, (f-16/116)/7.787)*np.array([0.95047,1.0,1.08883])
    Mi=np.array([[3.2406,-1.5372,-0.4986],[-0.9689,1.8758,0.0415],[0.0557,-0.2040,1.0570]])
    c=xyz@Mi.T
    c=np.where(c<=0.0031308, 12.92*c, 1.055*np.clip(c,0,None)**(1/2.4)-0.055)
    return np.clip(c*255,0,255)


def glow(img, amount=0.14, radius=14):
    """Soft film bloom: blurred highlights screened back over the image."""
    from PIL import ImageFilter
    arr = np.asarray(img.convert("RGB")).astype(float) / 255
    lum = arr.mean(-1, keepdims=True)
    hi = np.clip((lum - 0.65) / 0.35, 0, 1) * arr
    blur = np.asarray(Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))).astype(float) / 255
    out = 1 - (1 - arr) * (1 - amount * blur)
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


def grade(img, strength=0.8, profile="brandbook"):
    P = PROFILES[profile]
    rgb = np.asarray(img.convert("RGB")).astype(float)
    lab = srgb_to_lab(rgb.reshape(-1, 3))
    L, a, b = lab[:, 0], lab[:, 1], lab[:, 2]
    src = np.percentile(L, PCT)
    dst = np.maximum.accumulate(src + strength * (P["L"] - src))
    L2 = np.interp(L, src, dst)
    # white balance: move mean a*/b* part of the way toward the profile
    a2 = a + strength * 0.5 * (P["a"] - a.mean())
    b2 = b + strength * 0.35 * (P["b"] - b.mean())
    # chroma: scale toward the profile's target, within its allowed range
    C = np.hypot(a2, b2)
    k = 1 + strength * (np.clip(P["chroma"] / max(C.mean(), 1e-3), *P["k_range"]) - 1)
    a2, b2 = a2 * k, b2 * k
    # near-white highlights take the profile's white tint; coloured areas keep their colour
    w = np.clip((L2 - 70) / 20, 0, 1) * np.clip(1 - np.hypot(a, b) / 12, 0, 1)
    a2 = a2 * (1 - 0.6 * w)
    b2 = b2 * (1 - w) + (0.4 * b2 + 0.6 * P["hi_b"]) * w
    out = Image.fromarray(lab_to_srgb(np.stack([L2, a2, b2], -1)).reshape(rgb.shape).astype(np.uint8))
    return glow(out, P["glow"] * strength / 0.8) if P["glow"] else out


def unify(img, paper_white=86.0, white_b=2.0, sky_chroma=0.8, sky_shift=-6.0, sky_depth=0.93):
    """One shared finish for a mixed set that keeps each image's own light: set the paper-white level (L* p97) to a
    common value without touching shadows, pull near-neutral highlights to a slightly warm neutral, and make cyan-blue
    skies deeper and less cyan (lower chroma, hue nudged toward blue)."""
    rgb = np.asarray(img.convert("RGB")).astype(float)
    lab = srgb_to_lab(rgb.reshape(-1, 3))
    L, a, b = lab[:, 0], lab[:, 1], lab[:, 2]
    p97 = np.percentile(L, 97)
    k = min(paper_white / max(p97, 1e-3), 1.03)            # bring bright images down to the shared white; barely lift dim ones
    t = np.clip(L / max(p97, 1e-3), 0, 1) ** 2              # scale highlights, leave shadows alone
    L2 = L * (1 + (k - 1) * t)
    C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a)) % 360
    w = np.clip((L2 - 70) / 15, 0, 1) * np.clip(1 - C / 18, 0, 1)
    a = a * (1 - 0.7 * w); b = b * (1 - 0.7 * w) + 0.7 * w * white_b
    sky = ((h > 215) & (h < 290) & (C > 12)).astype(float)
    L2 = L2 * (1 - sky * (1 - sky_depth))                    # deeper sky
    C2 = np.hypot(a, b) * (1 - sky * (1 - sky_chroma))
    h2 = np.radians((np.degrees(np.arctan2(b, a)) % 360) + sky * sky_shift * -1)
    a, b = C2 * np.cos(h2), C2 * np.sin(h2)
    out = lab_to_srgb(np.stack([L2, a, b], -1)).reshape(rgb.shape)
    return Image.fromarray(out.astype(np.uint8))


def camera_pass(img, grain=3.0, vignette=0.05, fringe=0.0, seed=0):
    """Add the sensor and lens character generated images lack: fine luminance grain,
    a light vignette and a soft optical blur under it. Lateral colour fringing is off
    by default (it showed as rainbow edges in review); pass fringe=1.0 to enable it."""
    from PIL import ImageFilter
    rng = np.random.default_rng(seed)
    im = img.convert("RGB").filter(ImageFilter.GaussianBlur(0.45))
    arr = np.asarray(im).astype(float)
    h, w, _ = arr.shape
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / np.sqrt(2)
    if fringe:
        # shift red outward and blue inward by up to `fringe` px at the corners
        for ch, sgn in ((0, 1), (2, -1)):
            sx = (xx - w / 2) * (1 + sgn * fringe * r / (w / 2))
            sy = (yy - h / 2) * (1 + sgn * fringe * r / (h / 2))
            ix = np.clip(np.round(sx + w / 2), 0, w - 1).astype(int)
            iy = np.clip(np.round(sy + h / 2), 0, h - 1).astype(int)
            arr[..., ch] = arr[iy, ix, ch]
    arr *= (1 - vignette * r ** 2)[..., None]
    lum_noise = rng.normal(0, grain, (h, w))
    lum_noise = np.asarray(Image.fromarray(np.clip(lum_noise * 10 + 128, 0, 255).astype(np.uint8))
                           .filter(ImageFilter.GaussianBlur(0.6))).astype(float)
    lum_noise = (lum_noise - 128) / 10
    mid = 1 - np.abs(arr.mean(-1) / 127.5 - 1) ** 2      # grain shows most in midtones
    arr += (lum_noise * (0.5 + mid))[..., None]
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=35, threshold=2))


def _lab_small(path, size=400):
    im = Image.open(path).convert("RGB"); im.thumbnail((size, size))
    return srgb_to_lab(np.asarray(im).astype(float).reshape(-1, 3))


BANDS = np.array([8, 22, 38, 55, 70, 85, 95])  # L* band centres for tint matching
DPCT = [0, 1, 5, 10, 25, 50, 75, 90, 95, 99, 100]


def _band_means(lab):
    L = lab[:, 0]; out = []
    for c in BANDS:
        m = np.abs(L - c) < 9
        out.append((lab[m, 1].mean(), lab[m, 2].mean()) if m.sum() > 50 else (np.nan, np.nan))
    return np.array(out)


def set_match_plan(files, ref_dir, strength=0.85):
    """One correction for the whole set: a single tone curve, tint per brightness band and a
    chroma curve, all fitted from the pooled photos to the pooled reference photos. Every image
    gets the same correction, so images keep their own differences instead of being flattened."""
    import glob as _g
    refs = sorted(_g.glob(os.path.join(ref_dir, "*")))
    R = np.concatenate([_lab_small(f) for f in refs]); S = np.concatenate([_lab_small(f) for f in files])
    plan = {"strength": strength}
    srcL, dstL = np.percentile(S[:, 0], DPCT), np.percentile(R[:, 0], DPCT)
    plan["L"] = (srcL, np.maximum.accumulate(srcL + strength * (dstL - srcL)))
    rb, sb = _band_means(R), _band_means(S)
    off = np.nan_to_num(rb - sb)
    plan["tint"] = strength * off
    srcC = np.percentile(np.hypot(S[:, 1], S[:, 2]), DPCT); dstC = np.percentile(np.hypot(R[:, 1], R[:, 2]), DPCT)
    plan["C"] = (srcC, np.maximum.accumulate(srcC + strength * (dstC - srcC)))
    return plan


def apply_plan(img, plan, glow_amount=0.12, knee=42.0, knee_slope=0.65, max_mean_chroma=22.5, white_b=None):
    """Apply a set_match_plan. Saturation is capped two ways so accents survive without
    overshooting the references: a soft knee compresses chroma above `knee`, and no single
    image may average more chroma than `max_mean_chroma` (the most saturated reference)."""
    rgb = np.asarray(img.convert("RGB")).astype(float)
    lab = srgb_to_lab(rgb.reshape(-1, 3))
    L, a, b = lab[:, 0], lab[:, 1], lab[:, 2]
    C = np.hypot(a, b)
    srcC, dstC = plan["C"]
    k = np.interp(C, srcC, dstC) / np.maximum(C, 1e-3)
    a, b = a * k, b * k
    L2 = np.interp(L, *plan["L"])
    a = a + np.interp(L2, BANDS, plan["tint"][:, 0])
    b = b + np.interp(L2, BANDS, plan["tint"][:, 1])
    C2 = np.hypot(a, b)
    Ck = np.where(C2 > knee, knee + (C2 - knee) * knee_slope, C2)          # soft knee
    Ck *= min(1.0, max_mean_chroma / max(Ck.mean(), 1e-3))                 # per-image ceiling
    r = Ck / np.maximum(C2, 1e-3)
    a, b = a * r, b * r
    if white_b is not None:
        # white point: pull near-neutral highlights to a* 0 and b* = white_b (removes cool or cyan casts
        # from projectors and screens without touching coloured objects)
        w = np.clip((L2 - 65) / 15, 0, 1) * np.clip(1 - np.hypot(a, b) / 28, 0, 1)
        a = a * (1 - 0.9 * w)
        b = b * (1 - 0.9 * w) + 0.9 * w * white_b
    out = Image.fromarray(lab_to_srgb(np.stack([L2, a, b], -1)).reshape(rgb.shape).astype(np.uint8))
    return glow(out, glow_amount) if glow_amount else out



if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="assets-kit/photos/graded")
    ap.add_argument("--strength", type=float, default=1.0)
    ap.add_argument("--match-set", metavar="REF_DIR", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs", "sunwashed"),
                    help="reference photos to grade the whole set toward (default: the main sun-washed style)")
    ap.add_argument("--profile", choices=sorted(PROFILES), help="legacy: grade each photo to a fixed profile instead of --match-set")
    ap.add_argument("--no-camera", dest="camera", action="store_false", help="skip the grain and vignette pass")
    ap.add_argument("--unify", action="store_true", help="one shared finish for a mixed indoor/outdoor set: common paper white, "
                    "slightly warm white point, deeper and less cyan skies, fine grain; keeps each image's own light")
    ap.add_argument("--light-touch", action="store_true", help="keep the generated tone, colour and light; add fine grain only "
                    "(for low-key, lamp-lit or strongly directional images that set matching would flatten)")
    ap.add_argument("--clean", action="store_true", help="contemporary digital look: no glow or vignette, fine grain only, "
                    "whites set to a slightly warm neutral, wood and skin saturation capped")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    plan = None if (args.profile or args.light_touch or args.unify) else set_match_plan(args.files, args.match_set, args.strength)
    for f in args.files:
        name = os.path.splitext(os.path.basename(f))[0]
        if args.unify:
            camera_pass(unify(Image.open(f)), grain=0.9, vignette=0.0).save(os.path.join(args.out, name + ".png"))
            print(name, "graded")
            continue
        if args.light_touch:
            camera_pass(Image.open(f).convert("RGB"), grain=0.9, vignette=0.0).save(os.path.join(args.out, name + ".png"))
            print(name, "graded")
            continue
        if plan:
            if args.clean:
                out = apply_plan(Image.open(f), plan, glow_amount=0, knee=34.0, knee_slope=0.5, white_b=3.0)
                out = camera_pass(out, grain=0.9, vignette=0.0)
            else:
                out = apply_plan(Image.open(f), plan, glow_amount=0.12)
        else:
            out = grade(Image.open(f), strength=args.strength, profile=args.profile)
        if args.camera and not args.clean:
            out = camera_pass(out)
        out.save(os.path.join(args.out, name + ".png"))
        print(name, "graded")
