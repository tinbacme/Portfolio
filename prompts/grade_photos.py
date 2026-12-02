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
"""
import argparse, os
import numpy as np
from PIL import Image

PCT = [0, 5, 25, 50, 75, 95, 100]
PROFILES = {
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


def camera_pass(img, grain=3.0, vignette=0.12, fringe=1.0, seed=0):
    """Add the sensor and lens character generated images lack: fine luminance grain,
    a light vignette, slight lateral colour fringing toward the edges and a soft
    optical blur under it. Kept subtle so it reads as a camera, not a filter."""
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


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="assets-kit/photos/graded")
    ap.add_argument("--strength", type=float, default=0.8)
    ap.add_argument("--profile", choices=sorted(PROFILES), default="brandbook")
    ap.add_argument("--camera", action="store_true", help="add subtle grain, vignette and lens fringing")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    for f in args.files:
        name = os.path.splitext(os.path.basename(f))[0]
        out = grade(Image.open(f), strength=args.strength, profile=args.profile)
        if args.camera:
            out = camera_pass(out)
        out.save(os.path.join(args.out, name + ".png"))
        print(name, "graded")
