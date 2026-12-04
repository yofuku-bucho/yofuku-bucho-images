"""投稿前のリール確認。
  python3 tools/check_reel.py reels/<r>            → 確認シート(check_sheet.jpg)とちらつき値を作る
  python3 tools/check_reel.py reels/<r> --approve  → シートを目で見て問題なければ承認（publish.py --reel はこの承認がないと投稿しない）
ちらつき: 小さくした白黒コマで、明るさが「上がってすぐ下がる」(またはその逆)画素の割合。動画が差し替わると承認は無効になる。
"""
import hashlib, json, pathlib, subprocess, sys
import numpy as np
from PIL import Image

LIMIT_MEAN = 0.002  # 場面転換の上位10%を除いた平均ちらつき率
LIMIT_FRAC = 0.20   # ちらつき率0.3%超えのコマの割合

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def frames(mp4, w=135, h=240):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)

def flicker(F, th=18):
    d1 = F[1:-1] - F[:-2]; d2 = F[2:] - F[1:-1]
    fl = (np.abs(d1) > th) & (np.abs(d2) > th) & (np.sign(d1) != np.sign(d2))
    per = fl.mean(axis=(1, 2))
    tm = float(np.sort(per)[:int(len(per) * 0.9)].mean())
    return tm, float((per > 0.003).mean()), int(per.argmax()) + 1, per

def sheet(mp4, out, n=24):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                               capture_output=True, text=True).stdout)
    tiles = []
    for i in range(n):
        t = dur * (i + 0.5) / n
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", "-vf", "scale=270:480",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        tiles.append(Image.frombytes("RGB", (270, 480), raw))
    cols = 6; rows = (n + cols - 1) // cols
    s = Image.new("RGB", (270 * cols, 480 * rows))
    for i, im in enumerate(tiles):
        s.paste(im, ((i % cols) * 270, (i // cols) * 480))
    s.save(out, quality=85)

def main():
    d = pathlib.Path(sys.argv[1]); mp4 = d / "reel.mp4"; cj = d / "check.json"
    if "--approve" in sys.argv:
        c = json.loads(cj.read_text())
        if c["sha256"] != sha(mp4): sys.exit("動画が変わっています。もう一度チェックしてください")
        if not c["ok"]: sys.exit(f"ちらつきが基準を超えています（{c}）。承認できません")
        c["approved"] = True; cj.write_text(json.dumps(c, ensure_ascii=False, indent=1)); print("approved", d.name); return
    F = frames(mp4); tm, fr, at, _ = flicker(F); ok = tm <= LIMIT_MEAN and fr <= LIMIT_FRAC
    sheet(mp4, d / "check_sheet.jpg")
    cj.write_text(json.dumps({"sha256": sha(mp4), "flicker_mean": round(tm, 5), "flicker_frac": round(fr, 3), "worst_at_s": round(at / 30, 2), "ok": ok, "approved": False}, indent=1))
    print(f"{d.name}: flicker_mean={tm:.5f} frac={fr:.3f} worst {at/30:.1f}s -> {'OK' if ok else 'NG'}  sheet={d/'check_sheet.jpg'}")

def require_approved(d):
    d = pathlib.Path(d); cj = d / "check.json"
    if not cj.exists(): sys.exit(f"{d.name}: 確認がまだです（tools/check_reel.py を実行し、シートを見てから --approve）")
    c = json.loads(cj.read_text())
    if c.get("sha256") != sha(d / "reel.mp4"): sys.exit(f"{d.name}: 確認後に動画が変わっています。もう一度確認してください")
    if not c.get("approved"): sys.exit(f"{d.name}: まだ承認されていません（シートを見てから --approve）")

if __name__ == "__main__":
    main()
