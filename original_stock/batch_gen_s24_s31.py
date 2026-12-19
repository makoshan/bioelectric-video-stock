#!/usr/bin/env python3
"""生成 bioelectric-video-stock s24–s31 零人物零文字关键帧（FLUX.2 Klein 9B）
与 10 秒加长版 MiniMax H3 动画（默认 length=243 帧 @ 24fps = 10.13s，17k+5 网格）。
内置硬门禁 assert_safe_bio_prompt() 永久拦截人体、血肉、人脸与文字词。
"""
from __future__ import annotations

import argparse
import base64
import json
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from PIL import Image, ImageDraw

LIB = Path("/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library")
ORIG = LIB / "original_stock"
KF_DIR = ORIG / "keyframes"
CLIP_DIR = ORIG / "h3_clips"
SHEETS_DIR = LIB / "sheets"
KF_DIR.mkdir(parents=True, exist_ok=True)
CLIP_DIR.mkdir(parents=True, exist_ok=True)
SHEETS_DIR.mkdir(parents=True, exist_ok=True)

BANNED_BIO_PAT = re.compile(
    r"anatomical\s+(?:human\s+)?forearm|muscle\s+fibers?|exposed\s+muscle|translucent\s+skin|"
    r"peeled\s+skin|raw\s+flesh|\bblood\b|\btendon|\bgore\b|human\s+face|talking\s+head|"
    r"presenter|person|man\b|woman\b|doctor|scientist",
    re.I,
)


def assert_safe_bio_prompt(slug: str, prompt: str) -> None:
    m = BANNED_BIO_PAT.search(prompt)
    if m:
        raise ValueError(f"[SAFETY GATE BLOCKED] {slug} contains banned term: {m.group(0)!r}")


SHOTS = [
    (
        "s24_innervation_zone_cancel",
        20261224,
        "Overhead tabletop stop-motion watercolor paper-cut diagram on warm cream cotton paper, "
        "a clean abstract horizontal terracotta striped ribbon centered across the frame with a glowing golden star at its exact midpoint, "
        "concentric golden ring ripples expanding left and right from the star, one neat pair of vertical brushed-brass disc probes resting directly above the star and a clean flat glass square panel to the right, "
        "minimalist flat editorial science illustration, symmetrical clean background with no loose floating sticks, zero text, zero letters, zero numbers, zero humans, zero hands.",
        "Overhead tabletop stop-motion watercolor paper-cut animation on completely flat smooth cream cotton paper, strictly locked static camera, zero background folds or ripples, "
        "matching golden light pulses radiate symmetrically left and right from the central star along the abstract horizontal ribbon, canceling flat under the centered brass disc pair while a soft emerald dot glows smoothly inside the right glass panel, "
        "subtle paper craft shadows, crisp focus, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s25_double_differential_3bar",
        20261225,
        "Clean minimalist technical pen-and-ink schematic on warm off-white archival gridded paper, "
        "three parallel matte-brass slender rectangular bar probes aligned horizontally above a clean geometric channel rail, "
        "thin charcoal ink wires connecting the three brass bars into two neat dark-slate triangular amplifier symbols merging into a single emerald waveform output box on the right, "
        "broad amber interference ripple arcs fading out on the far side, refined editorial scientific plate style, zero text, zero letters, zero numbers, zero humans.",
        "Clean minimalist pen-and-ink technical schematic animation on completely flat smooth gridded paper, strictly locked static camera, zero background folds or ripples, "
        "soft amber background ripple waves fade and cancel flat across the three parallel brass bars and dual charcoal amplifier triangles, while a razor-sharp emerald bioelectric spike glides smoothly across the output trace on the right, "
        "crisp archival line art, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s26_emg_force_nonlinearity",
        20261226,
        "Clean editorial warm-white gridded science textbook illustration with zero text, "
        "two neatly stacked dark-charcoal horizontal instrument panels: the upper panel displays a bright amber spike trace growing steadily denser from left to right, "
        "the lower panel displays a smooth glowing terracotta S-curve rising steeply on the left and flattening into a calm steady horizontal plateau across the right half, "
        "minimalist flat drafting style, completely blank panel margins without axis ticks or labels, zero text, zero letters, zero numbers, zero humans.",
        "Clean white-background scientific infographic animation, completely flat smooth background, strictly locked static camera, zero background warping, "
        "luminous amber vertical pulse ticks stream left to right growing rapidly denser and brighter inside the upper dark panel, while a glowing terracotta point sweeps along the lower curve climbing steeply then gliding smoothly along the flat horizontal saturation plateau, "
        "crisp textbook clarity, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s27_fatigue_spectrum_shift",
        20261227,
        "Retro editorial warm-cream archival paper scientific instrument illustration, "
        "upper half shows a matte-charcoal analog oscilloscope frame displaying a bright emerald wave smoothly widening from tight narrow spikes on the left to wider slower curves on the right, "
        "lower half shows a clean blank dark-slate rounded display with only two glowing translucent bell-shaped curves side by side: a bright amber mountain on the right and a softer terracotta mountain slightly shifted left, "
        "strictly smooth empty dark frame border with NO ticks, NO axes, NO grid markings, NO labels, zero text, zero letters, zero numbers, zero humans.",
        "Retro warm-paper scientific instrument animation on completely flat smooth cream paper, strictly locked static camera, zero background folds or ripples, "
        "the emerald waveform inside the matte-charcoal upper oscilloscope stretches gradually wider and slower across the glass screen, while the glowing amber frequency mountain curve in the lower dark display drifts smoothly leftward toward the terracotta curve, "
        "crisp vintage textbook style, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s28_forearm_8ch_ring_band",
        20261228,
        "Minimalist pen-and-ink engineering isometric illustration on warm off-white gridded cotton paper, "
        "a smooth matte-ceramic pale-beige geometric cylinder hovering gently in center frame encircled by a sleek charcoal-black elastomer smart band fitted with eight evenly spaced brushed-gold circular contact nodes, "
        "two subtle turquoise-and-amber holographic energy arcs floating cleanly beside the band, "
        "Apple-style industrial drafting clarity, zero text, zero letters, zero numbers, zero humans, zero skin.",
        "Clean minimalist engineering isometric animation on completely flat smooth gridded paper, strictly locked static camera, zero background warping, "
        "the eight brushed-gold circular electrode dots around the matte-ceramic cylinder light up sequentially in gentle electric-teal and warm-amber traveling waves, emitting soft synchronized pulse rings along the sleek charcoal band, "
        "crisp drafting precision, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s29_sliding_window_features",
        20261229,
        "Clean minimalist engineering schematic on warm cream archival drafting paper, "
        "eight neat horizontal parallel ink signal traces sweeping across the frame inside a delicate translucent cobalt-blue rectangular framing window highlighted in the center, "
        "on the right side the signal feeds into a tidy geometric grid of glowing teal and warm-amber vertical energy bars representing extracted numerical features, "
        "subtle blueprint gridlines, zero text, zero letters, zero numbers, zero humans.",
        "Clean minimalist engineering schematic animation on completely flat smooth cream drafting paper, strictly locked static camera, zero background folds or ripples, "
        "tiny emerald and charcoal waveforms flow smoothly leftward through the translucent cobalt-blue rectangular sliding window, causing the tidy matrix of teal and warm-amber vertical feature bars on the right to rise and fall rhythmically in real time, "
        "crisp editorial motion graphics feel, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s30_svm_five_finger_clusters",
        20261230,
        "Clean 3Blue1Brown-inspired warm-cream archival math visualization illustration, "
        "a spacious minimalist off-white gridded square plane containing ONLY FIVE well-separated clusters arranged in a gentle pentagon: "
        "one terracotta cluster top-left, one teal cluster top-right, one cobalt-blue cluster bottom-left, one amber-ochre cluster bottom-right, and one sage-green cluster at top-center, "
        "five clean charcoal-ink straight Voronoi dividing lines meeting near the center separating the five groups, flat geometric beauty, zero text, zero letters, zero numbers, zero humans.",
        "Clean 3Blue1Brown-inspired mathematical visualization animation on completely flat smooth cream paper, strictly locked static camera, zero background folds or ripples, "
        "the five harmoniously colored clusters of terracotta, teal, cobalt, amber, and sage dots drift gently within their own pentagonal regions as the crisp charcoal-ink dividing boundary lines glide softly into balanced margin equilibrium, "
        "crisp editorial math elegance, strictly zero text, no letters, no numbers, no humans.",
    ),
    (
        "s31_subcutaneous_lowpass_filter",
        20261231,
        "Overhead architectural cross-section paper-cut watercolor illustration on warm off-white cotton paper, "
        "strictly abstract geometric horizontal layers with zero organic flesh: a bottom slate-blue layer carrying sharp jagged emerald electric spike pulses, "
        "three stacked semi-translucent frosted cream-and-sandstone geometric glass spacer plates in the middle acting as a physical diffuser filter, "
        "and a clean warm-white top plate showing a smooth gentle rolling amber wave passing beneath two tiny brushed-gold square discs, zero text, zero letters, zero numbers, zero humans.",
        "Overhead cross-section watercolor paper-cut animation on completely flat smooth cream paper, strictly locked static camera, zero background folds or ripples, "
        "sharp jagged emerald electric spikes ripple briskly along the bottom slate-blue layer, glow softly upward through the three stacked translucent frosted-cream geometric diffuser plates losing high-frequency sharpness, and emerge on the top plate as a smooth calm rolling amber wave beneath two brushed-gold discs, "
        "tactile paper-craft precision, strictly zero text, no letters, no numbers, no humans.",
    ),
]


def make_flux_wf(slug: str, prompt: str, seed: int) -> dict:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "flux-2-klein-9b-nvfp4.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_8b_fp4mixed.safetensors", "type": "flux2", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "5": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": 1024, "height": 576, "batch_size": 1}},
        "6": {"class_type": "Flux2Scheduler", "inputs": {"steps": 4, "width": 1024, "height": 576}},
        "7": {"class_type": "CFGGuider", "inputs": {"model": ["1", 0], "positive": ["4", 0], "negative": ["4", 0], "cfg": 1.0}},
        "8": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "9": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "10": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["8", 0], "guider": ["7", 0], "sampler": ["9", 0], "sigmas": ["6", 0], "latent_image": ["5", 0]}},
        "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["3", 0]}},
        "12": {"class_type": "SaveImage", "inputs": {"images": ["11", 0], "filename_prefix": f"kf_{slug}"}},
    }


def make_h3_wf(slug: str, prompt: str, seed: int, remote_first_frame: str, length: int = 243) -> dict:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_fl2va_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors", "strength_model": 1.0}},
        "3": {"class_type": "LoadImage", "inputs": {"image": remote_first_frame}},
        "4": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_video_vae_fp16.safetensors"}},
        "6": {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {
                "clip": ["4", 0],
                "vae": ["5", 0],
                "first_frame": ["3", 0],
                "prompt": prompt,
                "width": 1024,
                "height": 576,
                "length": length,
            },
        },
        "7": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": ["2", 0], "scheduler": "simple", "steps": 4, "denoise": 1.0}},
        "10": {"class_type": "BasicGuider", "inputs": {"model": ["2", 0], "conditioning": ["6", 0]}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["7", 0], "guider": ["10", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["5", 0]}},
        "13": {"class_type": "CreateVideo", "inputs": {"images": ["12", 0], "fps": 24.0}},
        "14": {"class_type": "SaveVideo", "inputs": {"video": ["13", 0], "filename_prefix": f"video/biostock_{slug}_8s", "format": "auto", "codec": "auto"}},
    }


REMOTE_RUN = r"""
import json, sys, time, urllib.parse, urllib.request
wf = json.loads(sys.stdin.read())
out_node = sys.argv[1]
dest = sys.argv[2]
req = urllib.request.Request(
    'http://127.0.0.1:8199/prompt',
    data=json.dumps({'prompt': wf}).encode(),
    headers={'Content-Type': 'application/json'},
)
pid = json.loads(urllib.request.urlopen(req, timeout=20).read().decode())['prompt_id']
print(f'PID={pid}', flush=True)
t0 = time.time()
while True:
    time.sleep(3)
    h = json.loads(urllib.request.urlopen(f'http://127.0.0.1:8199/history/{pid}', timeout=15).read().decode())
    if pid in h:
        st = h[pid].get('status', {})
        if st.get('status_str') != 'success':
            sys.exit('COMFY_ERR: ' + json.dumps(st, ensure_ascii=False)[:600])
        outs = h[pid].get('outputs', {}).get(out_node, {})
        arr = outs.get('images') or outs.get('videos') or outs.get('gifs') or []
        if not arr:
            sys.exit('NO_OUTPUT: ' + json.dumps(outs)[:300])
        item = arr[0]
        qs = urllib.parse.urlencode({'filename': item['filename'], 'subfolder': item.get('subfolder', ''), 'type': item.get('type', 'output')})
        data = urllib.request.urlopen(f'http://127.0.0.1:8199/view?{qs}', timeout=60).read()
        with open(dest, 'wb') as f:
            f.write(data)
        print(f'DONE elapsed={time.time()-t0:.1f}s bytes={len(data)} file={item["filename"]}', flush=True)
        break
    if time.time() - t0 > 900:
        sys.exit('TIMEOUT_900S')
"""


def spark_run_wf(wf: dict, out_node: str, remote_dest: str, local_dest: Path) -> float:
    t0 = time.time()
    p = subprocess.run(
        ["/usr/bin/ssh", "spark-ts", f"python3 -c {shlex.quote(REMOTE_RUN)} {shlex.quote(out_node)} {shlex.quote(remote_dest)}"],
        input=json.dumps(wf),
        text=True,
        capture_output=True,
        timeout=960,
    )
    if p.returncode != 0:
        raise RuntimeError(f"Spark failed rc={p.returncode}: {p.stdout[-400:]} {p.stderr[-400:]}")
    print(" ", p.stdout.strip().replace("\n", " | "), flush=True)
    scp = subprocess.run(["/usr/bin/scp", f"spark-ts:{remote_dest}", str(local_dest)], capture_output=True, text=True, timeout=120)
    if scp.returncode != 0:
        raise RuntimeError(f"scp failed: {scp.stderr}")
    return time.time() - t0


def spark_free() -> None:
    subprocess.run(
        [
            "/usr/bin/ssh", "spark-ts",
            "curl -sS -X POST http://127.0.0.1:8199/free -H 'Content-Type: application/json' -d '{\"unload_models\":true,\"free_memory\":true}'",
        ],
        capture_output=True,
        timeout=20,
    )


def spark_upload_image(local_path: Path, remote_name: str) -> str:
    b64 = base64.b64encode(local_path.read_bytes()).decode()
    script = (
        "import base64, json, sys, urllib.request; "
        f"raw=base64.b64decode(sys.stdin.read()); "
        "b='----bioBoundary'; "
        f"body=(f'--{{b}}\\r\\nContent-Disposition: form-data; name=\"image\"; filename=\"{remote_name}\"\\r\\nContent-Type: image/jpeg\\r\\n\\r\\n'.encode()+raw+f'\\r\\n--{{b}}\\r\\nContent-Disposition: form-data; name=\"overwrite\"\\r\\n\\r\\ntrue\\r\\n--{{b}}--\\r\\n'.encode()); "
        "req=urllib.request.Request('http://127.0.0.1:8199/upload/image',data=body,headers={'Content-Type':f'multipart/form-data; boundary={b}'}); "
        "print(urllib.request.urlopen(req,timeout=30).read().decode())"
    )
    p = subprocess.run(["/usr/bin/ssh", "spark-ts", f"python3 -c {shlex.quote(script)}"], input=b64, text=True, capture_output=True, timeout=60)
    if p.returncode != 0:
        raise RuntimeError(f"upload failed: {p.stderr}")
    info = json.loads(p.stdout.strip().splitlines()[-1])
    return info["name"]


def make_kf_sheet(slugs: list[str], out_path: Path) -> None:
    tw, th = 512, 288
    cols = 4
    rows = (len(slugs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (24, 24, 24))
    dr = ImageDraw.Draw(sheet)
    for i, slug in enumerate(slugs):
        fp = KF_DIR / f"{slug}.jpg"
        if not fp.exists():
            continue
        im = Image.open(fp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(im, (x, y))
        dr.rectangle([x + 6, y + 6, x + 280, y + 28], fill=(15, 15, 15))
        dr.text((x + 12, y + 11), slug[:30], fill=(248, 245, 236))
    sheet.save(out_path, quality=92)
    print(f"SAVED_KF_SHEET={out_path}")


def make_video_sheet(slugs: list[str], out_path: Path, samples_per_vid: int = 1) -> None:
    tw, th = 512, 288
    cols = 4 if samples_per_vid == 1 else samples_per_vid
    rows = (len(slugs) + cols - 1) // cols if samples_per_vid == 1 else len(slugs)
    sheet = Image.new("RGB", (cols * tw, rows * th), (20, 20, 20))
    dr = ImageDraw.Draw(sheet)
    tmp = SHEETS_DIR / "_tmp_frame.jpg"
    for r_idx, slug in enumerate(slugs):
        vp = CLIP_DIR / f"{slug}.mp4"
        if not vp.exists():
            continue
        dur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(vp)],
            text=True,
        ).strip())
        ts_list = [dur * 0.5] if samples_per_vid == 1 else [0.25, dur * 0.5, max(0.3, dur - 0.35)]
        for c_idx, ts in enumerate(ts_list):
            subprocess.run(["ffmpeg", "-y", "-ss", f"{ts:.2f}", "-i", str(vp), "-frames:v", "1", "-q:v", "2", str(tmp)],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            im = Image.open(tmp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            if samples_per_vid == 1:
                x, y = (r_idx % cols) * tw, (r_idx // cols) * th
                label = f"{slug[:24]} ({dur:.1f}s)"
            else:
                x, y = c_idx * tw, r_idx * th
                label = f"{slug[:22]} @{ts:.1f}s/{dur:.1f}s"
            sheet.paste(im, (x, y))
            dr.rectangle([x + 6, y + 6, x + 290, y + 28], fill=(15, 15, 15))
            dr.text((x + 12, y + 11), label, fill=(248, 245, 236))
    if tmp.exists():
        tmp.unlink()
    sheet.save(out_path, quality=92)
    print(f"SAVED_VIDEO_SHEET={out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["keyframes", "h3", "sheet"], required=True)
    ap.add_argument("--slugs", nargs="*", help="Filter specific slug prefixes (e.g. s24)")
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--length", type=int, default=243, help="MiniMax H3 frames @ 24fps (17k+5: 192=8s, 243=10.13s)")
    args = ap.parse_args()

    # Validate safety gate for ALL prompts upfront
    for slug, _seed, kf_p, h3_p in SHOTS:
        assert_safe_bio_prompt(slug + "_kf", kf_p)
        assert_safe_bio_prompt(slug + "_h3", h3_p)

    selected = [s for s in SHOTS if not args.slugs or any(s[0].startswith(p) for p in args.slugs)]
    if not selected:
        sys.exit("No matching shots")

    if args.mode == "keyframes":
        spark_free()
        for slug, seed, kf_p, _h3_p in selected:
            out = KF_DIR / f"{slug}.jpg"
            png_tmp = KF_DIR / f"{slug}.png"
            print(f"[KF] {slug} seed={seed + args.seed_offset}", flush=True)
            dt = spark_run_wf(make_flux_wf(slug, kf_p, seed + args.seed_offset), "12", f"/tmp/kf_{slug}.png", png_tmp)
            Image.open(png_tmp).convert("RGB").save(out, quality=94)
            png_tmp.unlink(missing_ok=True)
            print(f"  OK {out.name} ({dt:.1f}s)", flush=True)
        spark_free()
        make_kf_sheet([s[0] for s in SHOTS], SHEETS_DIR / "sheet_keyframes_s24_s31.jpg")

    elif args.mode == "h3":
        spark_free()
        for slug, seed, _kf_p, h3_p in selected:
            kf = KF_DIR / f"{slug}.jpg"
            if not kf.exists():
                raise FileNotFoundError(kf)
            out_mp4 = CLIP_DIR / f"{slug}.mp4"
            print(f"[H3] {slug} length={args.length} ({args.length/24:.2f}s) seed={seed + args.seed_offset}", flush=True)
            rname = spark_upload_image(kf, f"kf_{slug}.jpg")
            dt = spark_run_wf(make_h3_wf(slug, h3_p, seed + args.seed_offset, rname, length=args.length), "14", f"/tmp/h3_{slug}.mp4", out_mp4)
            dur = subprocess.check_output(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(out_mp4)],
                text=True,
            ).strip()
            print(f"  OK {out_mp4.name} dur={float(dur):.2f}s total={dt:.1f}s", flush=True)
        spark_free()
        if len(selected) == 1:
            make_video_sheet([selected[0][0]], SHEETS_DIR / f"sheet_smv_{selected[0][0]}.jpg", samples_per_vid=3)
        else:
            make_video_sheet([s[0] for s in SHOTS], SHEETS_DIR / "sheet_original_h3_stock_s24_s31.jpg", samples_per_vid=1)

    elif args.mode == "sheet":
        all_mp4s = sorted(p.stem for p in CLIP_DIR.glob("s*.mp4"))
        make_video_sheet([s[0] for s in SHOTS], SHEETS_DIR / "sheet_original_h3_stock_s24_s31.jpg", samples_per_vid=1)
        make_video_sheet(all_mp4s, SHEETS_DIR / f"sheet_original_h3_stock_all{len(all_mp4s)}.jpg", samples_per_vid=1)


if __name__ == "__main__":
    main()
