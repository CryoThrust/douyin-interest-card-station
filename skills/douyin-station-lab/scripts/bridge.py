"""Locate the Douyin CLI and optionally run its official installer if absent."""
import argparse
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

NAME = "douyin-interact-bridge-cli"
BASE = "https://creator.douyin.com/doubridge/interact_bridge_cli/"

def locate():
    found = shutil.which(NAME)
    if found:
        return found
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA")
        if not base:
            return None
        path = Path(base) / "Programs" / NAME / (NAME + ".exe")
    else:
        path = Path.home() / ".local/bin" / NAME
    return str(path) if path.is_file() and os.access(path, os.X_OK) else None

def ensure(install=False):
    found = locate()
    if not found:
        if not install:
            print("未找到小站 CLI，尚未安装。")
            return 2
        system = platform.system()
        if system == "Windows":
            shell = shutil.which("pwsh") or shutil.which("powershell")
            if not shell:
                raise RuntimeError("需要 PowerShell")
            cmd = [shell, "-NoProfile", "-Command",
                   "$ErrorActionPreference='Stop'; irm " + BASE + "install.ps1 | iex"]
        elif system in ("Darwin", "Linux"):
            cmd = ["bash", "-o", "pipefail", "-c", "curl -fsSL " + BASE + "install.sh | bash"]
        else:
            raise RuntimeError("请查询该系统的官方安装方式")
        subprocess.run(cmd, check=True)
        found = locate()
        if not found:
            raise RuntimeError("安装后仍找不到命令，检查安装目录和 PATH，请勿反复安装")
    print("已定位小站 CLI，开始检查版本。登录和使用资格另查。", flush=True)
    return subprocess.run([found, "version", "--json"]).returncode

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-if-missing", action="store_true",
                        help="缺失时执行官方安装程序，可能打开登录页")
    try:
        sys.exit(ensure(parser.parse_args().install_if_missing))
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        print("未完成，需排查：", error, file=sys.stderr)
        sys.exit(1)
