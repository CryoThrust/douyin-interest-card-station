"""Offline file checks only. Never contacts Douyin or submits anything."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def inspect(args):
    problems = []
    if not 1 <= len(args.title.strip()) <= 30:
        problems.append("标题须为 1 至 30 字")
    for p in (args.package, args.cover, args.screen):
        if not p.is_file() or not p.stat().st_size:
            problems.append("文件缺失或为空 " + p.name)
    if problems:
        return problems
    actual = digest(args.package)
    print("包 SHA-256", actual)
    if actual != args.sha256.strip().lower():
        problems.append("ZIP 与验收时记录的校验值不同，请重新验收")
    with zipfile.ZipFile(args.package) as z:
        names = {s.removeprefix("./") for s in z.namelist()}
        if not {"game.js", "game.json"} <= names:
            problems.append("缺少根目录 game.js 或 game.json，请确认选择的是小站 CLI 产物")
        if any(Path(n).name in {".env", "id_rsa", "credentials.json"} or
               ".douyin-interact-bridge-cli/state.json" in n for n in names):
            problems.append("包内发现疑似私密配置，请移除并重新打包")
    if args.cover.stat().st_size > 10 * 1024 * 1024:
        problems.append("封面超过 10 MB")
    if digest(args.cover) == digest(args.screen):
        problems.append("封面与首屏内容相同，请使用独立封面")
    for p, is_cover in [(args.cover, True), (args.screen, False)]:
        with p.open("rb") as f:
            header = f.read(24)
        suffix = p.suffix.lower()
        if (header.startswith(b"\x89PNG\r\n\x1a\n") and header[12:16] == b"IHDR"
                and suffix == ".png" and len(header) == 24):
            w,h = int.from_bytes(header[16:20],"big"),int.from_bytes(header[20:24],"big")
            if not w or not h or (is_cover and h <= w):
                problems.append("图片尺寸异常或封面不是竖版 " + p.name)
        elif is_cover and suffix in (".jpeg",".jpg") and header.startswith(b"\xff\xd8\xff"):
            print("请打开 JPG 确认竖版方向与裁切")
        else:
            problems.append("请检查封面 PNG/JPG 或首屏 PNG 的格式与扩展名 " + p.name)
    report = args.screen.with_name("selftest-report.json")
    if not report.is_file():
        problems.append("首屏同目录缺少 Feed 自检报告，请核实证据目录")
        return problems
    data = json.loads(report.read_text(encoding="utf-8-sig"))
    runs = data["selftest"]["pixel_ratio_runs"]
    if data["ok"] is not True:
        problems.append("Feed 报告未通过")
    if {r["device_pixel_ratio"] for r in runs} != {1, 2}:
        problems.append("未找到完整的两档 DPR 记录")
    for r in runs:
        if r["startup"] != "passed" or r["actions"] != "passed":
            problems.append("存在未通过的启动或操作测试")
        if r["round_trip"] != "passed" and not (args.feed_only and r["round_trip"] == "not_covered"):
            problems.append("往返未通过，请核实详情入口和纯 Feed 模式")
    return problems

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("package","cover","screen"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--feed-only", action="store_true", help="仅在确认没有详情入口时使用")
    parser.add_argument("--title", required=True)
    parser.add_argument("--sha256", required=True, help="验收时记录的 ZIP SHA-256")
    try:
        errors = inspect(parser.parse_args())
    except (KeyError, TypeError, ValueError, AttributeError):
        parser.exit(2, "无法解析当前报告，请按官方版本检查报告结构和测试结果。\n")
    except (OSError,zipfile.BadZipFile) as exc:
        parser.exit(2, f"文件无法读取，请核实路径和 ZIP 格式。{exc}\n")
    if errors:
        parser.exit(2, "\n".join(errors)+"\n")
    print("文件初检未见上述问题。仍需核对实际画面、同版截图来源、自检报告和目标草稿。未上传。")
