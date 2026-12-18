#!/usr/bin/env python3
"""Batch generate Mako's original HarvardX-style bioelectric stock videos on Spark MiniMax H3 (4-step Turbo I2V).
Includes hard code-level guard `assert_safe_bio_prompt()` to permanently block anatomical gore/flesh prompts.
"""
from __future__ import annotations
import base64, json, re, shutil, subprocess
from pathlib import Path
from PIL import Image, ImageDraw

LIB = Path("/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library")
ORIG = LIB / "original_stock"
KF_DIR = ORIG / "keyframes"
CLIP_DIR = ORIG / "h3_clips"
QA_2X2 = LIB / "sheets" / "sheet_original_h3_stock_2x2.jpg"
QA_ALL = LIB / "sheets" / "sheet_original_h3_stock_all7.jpg"
QA_ALL15 = LIB / "sheets" / "sheet_original_h3_stock_all15.jpg"

KF_DIR.mkdir(parents=True, exist_ok=True)
CLIP_DIR.mkdir(parents=True, exist_ok=True)

# Hard safety gate: permanently block uncanny-valley exposed-muscle / peeled-skin / talking-head human prompts
BANNED_BIO_PAT = re.compile(
    r"anatomical\s+(?:human\s+)?forearm|muscle\s+fibers?|exposed\s+muscle|translucent\s+skin|peeled\s+skin|raw\s+flesh|\bblood\b|\btendon|\bgore\b|human\s+face|talking\s+head|presenter",
    re.I,
)

def assert_safe_bio_prompt(slug: str, prompt: str) -> None:
    m = BANNED_BIO_PAT.search(prompt)
    if m:
        raise ValueError(f"[SAFETY GATE BLOCKED] {slug} contains banned uncanny-valley term: {m.group(0)!r}")

# New clean batch (4 clips: clean s02 replacement + s05 RC circuit + s06 Na+/K+ pump + s07 3-electrode oscilloscope)
NEW_SOURCES = [
    (
        "s02_clean_emg_wristband",
        "/Users/thursday/.gemini/antigravity/brain/0e506024-a5de-44cf-b82b-08a6d6771095/force_wristband_editorial_keyframe_1797607284825.jpg",
        "Clean minimalist pen-and-ink editorial science animation on warm off-white gridded paper, strictly locked static camera, "
        "the translucent electric-teal and warm-amber waveform ribbons and pulse arcs gently ripple and flow smoothly from the charcoal-black wristband toward the relaxed hand fingertips, "
        "crisp ink contours, friendly modern science textbook style, strictly zero text, no letters, no numbers.",
        20261212,
    ),
    (
        "s05_rc_membrane_circuit",
        "/Users/thursday/.gemini/antigravity/brain/0e506024-a5de-44cf-b82b-08a6d6771095/neuron_rc_membrane_keyframe_final_1797607333224.jpg",
        "Overhead tabletop stop-motion watercolor paper-cut animation on warm off-white matte surface, strictly locked static overhead camera, "
        "tiny glowing golden charge beads smoothly glide along the charcoal ink wires and rhythmically accumulate on the slate-blue parallel capacitor plates while soft golden pulses pass through the terracotta zig-zag resistor, "
        "tactile paper craft shadows, crisp focus, strictly zero text, no letters, no numbers.",
        20261215,
    ),
    (
        "s06_sodium_potassium_pump",
        "/Users/thursday/.gemini/antigravity/brain/0e506024-a5de-44cf-b82b-08a6d6771095/sodium_potassium_pump_keyframe_1797607281053.jpg",
        "Overhead tabletop stop-motion watercolor paper-cut animation on warm off-white matte surface, strictly locked static overhead camera, "
        "the golden star energy spark pulses gently at the pump base as the central coral-amber watercolor membrane pump rocks smoothly open upward to release the three sky-blue ion beads upward and welcome the two lavender-purple ion beads from below, "
        "charming handmade paper-cut texture, strictly zero text, no letters, no numbers.",
        20261216,
    ),
    (
        "s07_three_electrode_diff",
        "/Users/thursday/.gemini/antigravity/brain/0e506024-a5de-44cf-b82b-08a6d6771095/emg_forearm_oscilloscope_keyframe_1797607282611.jpg",
        "Clean minimalist pen-and-ink STEM educational animation on warm off-white paper, strictly locked static camera, "
        "subtle glowing teal and amber signal dots travel along the thin cables from the three neat forearm electrodes into the matte-charcoal tabletop oscilloscope on the right, "
        "where the luminous emerald-green EMG spike waveform actively sweeps and pulses smoothly across the dark screen, clean line art, strictly zero text, no letters, no numbers.",
        20261217,
    ),
    (
        "s08_myelin_saltatory_cutout",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s08_myelin_saltatory_cutout.jpg",
        "Overhead tabletop stop-motion watercolor paper-cut animation on warm cotton paper, strictly locked static camera, "
        "bright golden-yellow paper-cut electric spark arcs leap rhythmically from left to right across the exposed Ranvier node gaps between the four terracotta myelin sheath cushions, "
        "gentle tactile paper shadow flutter, crisp focus, strictly zero text, no letters, no numbers, no humans.",
        20261218,
    ),
    (
        "s09_synapse_vesicle_release",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s09_synapse_vesicle_release.jpg",
        "Overhead tabletop stop-motion watercolor paper-cut animation on warm cream paper, strictly locked static camera, "
        "round warm-ochre paper vesicles drift toward the presynaptic edge and gently release glowing turquoise neurotransmitter beads floating across the synaptic cleft into the lavender cup receptors on the right, "
        "tactile handmade paper craft shadows, strictly zero text, no letters, no numbers, no humans.",
        20261219,
    ),
    (
        "s10_voltage_gated_inactivation",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s10_voltage_gated_inactivation.jpg",
        "Clean HarvardX white-background scientific instructional animation, strictly locked static camera, "
        "sky-blue ion beads stream smoothly downward through the wide open central cobalt-blue channel while the coral-orange ball-and-chain stopper swings smoothly up into the right channel pore to plug it, "
        "subtle phospholipid membrane wave, crisp vector watercolor texture, strictly zero text, no letters, no numbers, no humans.",
        20261220,
    ),
    (
        "s11_length_constant_decay",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s11_length_constant_decay.jpg",
        "Clean minimalist white-background biophysical schematic animation, strictly locked static camera, "
        "luminous warm amber-gold voltage glow waves pulse continuously from the left ends of both horizontal cable tubes, fading quickly inside the thin upper tube while traveling far across the thick lower tube, "
        "as the three matte-charcoal mini oscilloscope screens pulse emerald waveforms in sync, strictly zero text, no letters, no numbers, no humans.",
        20261221,
    ),
    (
        "s12_motor_unit_rate_coding",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s12_motor_unit_rate_coding.jpg",
        "High-contrast editorial woodcut pen-and-ink print animation on warm off-white cotton paper, strictly locked static camera, "
        "luminous golden electric pulse sparks race rapidly and densely along the top ink axon branch and at progressively slower steady intervals along the lower branches toward the abstract cross-hatched geometric ribbons on the right, "
        "crisp archival etching style, strictly zero text, no letters, no numbers, no humans.",
        20261222,
    ),
    (
        "s13_differential_noise_cancel",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s13_differential_noise_cancel.jpg",
        "Clean minimalist technical schematic animation on warm archival grid paper, strictly locked static camera, "
        "matching rhythmic terracotta sinusoidal hum waves ripple smoothly from left to right along both left input tracks into the matte-charcoal triangle prism in the center, "
        "emerging cleanly on the right as a razor-sharp flat-baseline emerald bioelectric spike waveform with zero hum, strictly zero text, no letters, no numbers, no humans.",
        20261223,
    ),
    (
        "s14_hydration_shell_filter",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s14_hydration_shell_filter.jpg",
        "Overhead macro tabletop stop-motion watercolor paper-cut animation on warm cream cotton paper, strictly locked static camera, "
        "the lavender-purple paper ion disc glides smoothly downward through the narrow terracotta oxygen-pocket corridor while tiny red-and-white water cutouts drift gently away above, "
        "and the smaller sky-blue ion disc encircled by red-and-white water cutouts bounces gently back upward from the narrow entrance, strictly zero text, no letters, no numbers, no humans, no hands.",
        20261224,
    ),
    (
        "s15_action_potential_oscilloscope",
        "/Users/thursday/go/202611/v2bio/data/bioelectric-stock-library/original_stock/keyframes/s15_action_potential_oscilloscope.jpg",
        "Clean white-background scientific instrument animation, strictly locked static camera, "
        "the bright neon-green action potential spike waveform continuously sweeps smoothly across the dark charcoal laboratory oscilloscope screen while the cobalt-blue and lavender progress bars below pulse sequentially in sync with the sage-green membrane channels on the left, "
        "crisp retro textbook clarity, strictly zero text, no letters, no numbers, no humans.",
        20261225,
    ),
]

def make_wf(slug: str, prompt: str, seed: int, remote_first_frame: str) -> dict:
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
                "length": 124,
            },
        },
        "7": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": ["2", 0], "scheduler": "simple", "steps": 4, "denoise": 1.0}},
        "10": {"class_type": "BasicGuider", "inputs": {"model": ["2", 0], "conditioning": ["6", 0]}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["7", 0], "guider": ["10", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["5", 0]}},
        "13": {"class_type": "CreateVideo", "inputs": {"images": ["12", 0], "fps": 24.0}},
        "14": {"class_type": "SaveVideo", "inputs": {"video": ["13", 0], "filename_prefix": f"video/biostock_{slug}", "format": "auto", "codec": "auto"}},
    }

REMOTE_EXEC = """
import json, sys, time, urllib.request
wf = json.loads(sys.stdin.read())
req = urllib.request.Request(
    'http://127.0.0.1:8199/prompt',
    data=json.dumps({'prompt': wf}).encode(),
    headers={'Content-Type': 'application/json'},
)
pid = json.loads(urllib.request.urlopen(req, timeout=20).read().decode())['prompt_id']
print('PID=' + pid, flush=True)
t0 = time.time()
while True:
    time.sleep(4)
    h = json.loads(urllib.request.urlopen(f'http://127.0.0.1:8199/history/{pid}', timeout=15).read().decode())
    if pid in h:
        st = h[pid].get('status', {})
        if st.get('status_str') != 'success':
            sys.exit('COMFY_ERR: ' + json.dumps(st, ensure_ascii=False))
        outs = h[pid].get('outputs', {}).get('14', {})
        arr = outs.get('images') or outs.get('videos') or outs.get('gifs') or []
        fn = arr[0]['filename']
        sub = arr[0].get('subfolder', 'video')
        rel = f'{sub}/{fn}' if sub else fn
        print(f'OUT={rel} DUR={time.time()-t0:.1f}s', flush=True)
        break
    if time.time() - t0 > 600:
        sys.exit('TIMEOUT_600S')
"""

def build_sheet(slugs: list[str], out_path: Path, cols: int) -> None:
    tw, th = 960 if cols == 2 else 640, 540 if cols == 2 else 360
    rows = (len(slugs) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols, th * rows), (12, 14, 18))
    for i, slug in enumerate(slugs):
        mp4 = CLIP_DIR / f"{slug}.mp4"
        tmp = CLIP_DIR / f"_qa_{slug}.jpg"
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", "2.5", "-i", str(mp4), "-vf", f"scale={tw}:{th}",
            "-frames:v", "1", "-update", "1", str(tmp)
        ], check=True)
        im = Image.open(tmp).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle([8, 8, 300, 36], fill=(0, 0, 0))
        d.text((14, 14), f"{i+1:02d} · {slug} (t=2.5s)", fill=(255, 220, 80))
        r, c = divmod(i, cols)
        sheet.paste(im, (c * tw, r * th))
        tmp.unlink(missing_ok=True)
    sheet.save(out_path, quality=92)
    print(f"SAVED SHEET: {out_path}", flush=True)

def main():
    # Hard safety gate check on all prompts BEFORE touching GPU
    for slug, _, prompt, _ in NEW_SOURCES:
        assert_safe_bio_prompt(slug, prompt)
    print("SAFETY GATE PASSED (0 banned terms)", flush=True)

    upload_paths = []
    for slug, src_jpg, _, _ in NEW_SOURCES:
        dst_kf = KF_DIR / f"{slug}.jpg"
        if Path(src_jpg).resolve() != dst_kf.resolve():
            shutil.copy2(src_jpg, dst_kf)
        upload_paths.append(str(dst_kf))
    subprocess.run(["/usr/bin/scp", "-q", *upload_paths, "spark-ts:/home/mako/ComfyUI/input/"], check=True)
    print(f"Uploaded {len(upload_paths)} clean keyframes to Spark", flush=True)

    b64 = base64.b64encode(REMOTE_EXEC.encode()).decode()
    tot = len(NEW_SOURCES)
    for idx, (slug, _, prompt, seed) in enumerate(NEW_SOURCES, 1):
        out_mp4 = CLIP_DIR / f"{slug}.mp4"
        if out_mp4.exists() and out_mp4.stat().st_size > 100_000:
            print(f"[{idx}/{tot}] SKIP {slug}", flush=True)
            continue
        wf = make_wf(slug, prompt, seed, f"{slug}.jpg")
        print(f"[{idx}/{tot}] START {slug} on Spark H3...", flush=True)
        res = subprocess.run(
            ["/usr/bin/ssh", "spark-ts", f"python3 -u -c \"import base64; exec(base64.b64decode('{b64}').decode())\""],
            input=json.dumps(wf), text=True, capture_output=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"Spark H3 failed on {slug}:\n{res.stdout}\n{res.stderr}")
        rel_out, dur_s = "", ""
        for ln in res.stdout.splitlines():
            if ln.startswith("OUT="):
                parts = ln.split()
                rel_out = parts[0].split("=", 1)[1]
                dur_s = parts[1] if len(parts) > 1 else ""
        subprocess.run(["/usr/bin/scp", "-q", f"spark-ts:/home/mako/ComfyUI/output/{rel_out}", str(out_mp4)], check=True)
        print(f"[{idx}/{tot}] DONE  {slug} ({dur_s}, {out_mp4.stat().st_size//1024} KB)", flush=True)

    # Rebuild clean 2x2 hero showcase + 7-clip gallery + 15-clip full gallery (5x3 zero-empty)
    build_sheet([
        "s01_papercut_ion_channels",
        "s02_clean_emg_wristband",
        "s03_ink_neuron_saltatory",
        "s04_gouache_ion_diffusion",
    ], QA_2X2, cols=2)
    build_sheet([
        "s01_papercut_ion_channels",
        "s02_clean_emg_wristband",
        "s03_ink_neuron_saltatory",
        "s04_gouache_ion_diffusion",
        "s05_rc_membrane_circuit",
        "s06_sodium_potassium_pump",
        "s07_three_electrode_diff",
    ], QA_ALL, cols=3)
    build_sheet([
        "s01_papercut_ion_channels",
        "s02_clean_emg_wristband",
        "s03_ink_neuron_saltatory",
        "s04_gouache_ion_diffusion",
        "s05_rc_membrane_circuit",
        "s06_sodium_potassium_pump",
        "s07_three_electrode_diff",
        "s08_myelin_saltatory_cutout",
        "s09_synapse_vesicle_release",
        "s10_voltage_gated_inactivation",
        "s11_length_constant_decay",
        "s12_motor_unit_rate_coding",
        "s13_differential_noise_cancel",
        "s14_hydration_shell_filter",
        "s15_action_potential_oscilloscope",
    ], QA_ALL15, cols=5)

    subprocess.run([
        "/usr/bin/ssh", "spark-ts",
        "curl -s -X POST http://127.0.0.1:8199/free -H 'Content-Type: application/json' -d '{\"unload_models\":true,\"free_memory\":true}' > /dev/null || true"
    ], check=False)
    print("CLEAN BATCH 2 ALL DONE", flush=True)

if __name__ == "__main__":
    main()
