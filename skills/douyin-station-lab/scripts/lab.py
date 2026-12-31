"""Offline starter and nested unique-user funnel. Python 3.9+."""
import argparse
import csv
import shutil
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / "assets"
fields = "group feed detail act finish replay".split()

def init(path):
    path.mkdir(parents=True, exist_ok=False)
    for folder in ("qa", "media/cover", "dist"):
        (path / folder).mkdir(parents=True)
    for name in ("计划.md", "素材.csv", "测试.csv", "漏斗.csv", "玩法库.csv", "成本.csv"):
        shutil.copyfile(assets / name, path / name)
    print("已建策划和测试目录，游戏源码待创建", path)

def ratio(a, b):
    return f"{a}/{b} ({a/b:.1%})" if b else "无分母"

def report(path):
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != fields:
            raise ValueError("表头应为 " + ",".join(fields))
        for row in reader:
            if not row:
                continue
            group = row[0].strip()
            if len(row) != len(fields) or not group or group in rows:
                raise ValueError(f"第{reader.line_num}行检查列数和唯一组名")
            if not all(x.strip().isdecimal() for x in row[1:]):
                raise ValueError(f"第{reader.line_num}行人数应为非负整数，缺失不能填零")
            counts = list(map(int, row[1:]))
            if counts != sorted(counts, reverse=True):
                raise ValueError(f"第{reader.line_num}行后一步人数超过前一步，请检查去重、顺序和入口")
            rows[group] = counts
    if not rows:
        raise ValueError("没有样本行")
    print("仅适用于经推荐流进入详情的同批有序去重人数")
    for group, counts in rows.items():
        print("\n" + group)
        for label, before, after in zip(("进详情", "有效操作", "完成首局", "主动复玩"), counts, counts[1:]):
            print(label, ratio(after, before), "未继续", before-after)
        print("全程复玩", ratio(counts[-1], counts[0]))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["init", "report"])
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    try:
        (init if args.action == "init" else report)(args.path)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"无法处理：{exc}\n")
