"""Offline discovery only. Does not launch programs or read credentials."""
import os
import shutil
from bridge import locate
import sys
from pathlib import Path

def main():
    home = Path.home()
    roots = [Path(os.environ.get("CODEX_HOME") or home / ".codex") / "skills",
             home / ".agents" / "skills"]
    print("本机清单（离线检查，不验证登录、模型权限或额度）")
    print("Python", sys.version.split()[0], "可运行配套脚本" if sys.version_info >= (3,9) else "请准备 Python 3.9 或以上")
    cli = locate()
    print("小站 CLI", "发现命令，账号资格待核验" if cli else "未找到，进入小站工程流程时按需安装")
    for item, name in [("平台说明", "douyin-interact-bridge-skill"),
                       ("图片", ".system/imagegen"), ("图片扩展", "imagegen"),
                       ("视频", "seedance-2-5"), ("音效", "elevenlabs-game-sfx")]:
        if any((base / name / "SKILL.md").is_file() for base in roots):
            print(item, name.split("/")[-1], "发现本地说明，需核对会话工具")
        elif item != "图片扩展":
            print(item, "常见目录未发现该说明，请核对当前会话或其他接入方式")
    print("浏览器", "发现候选命令，预览待测" if any(shutil.which(b) for b in
          ["chrome","chromium","google-chrome","msedge"]) else "需由官方预览确认，图形应用可能不在 PATH 中")

if __name__ == "__main__":
    main()
