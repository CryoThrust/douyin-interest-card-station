# 缺少小站工具时，负责装好并验证

1. 首次调用先用离线检查定位命令。仅查环境、纯选品、评估、写提示词、数据分析或用户要求不安装时不改电脑。用户要求配置环境、开始小站新作、续做、模拟器试玩或打包时，主动补齐缺少的小站 CLI。安装会在用户目录写入官方 CLI 和配套技能，可能修改 PATH 并打开登录页。先简短告知。已有授权直接执行；若买家所在环境要求同意且还没有授权，只询问一次安装许可，获准后自己执行。
2. 在技能根目录运行 `python3 scripts/bridge.py --install-if-missing`，Windows 可用 `py -3 scripts/bridge.py --install-if-missing`。它先检查 PATH 和官方默认目录，已有命令就复用，缺失才通过抖音官方安装程序安装一次，最后查询版本。若已有更新的官方安装指引，按最新指引执行。不要运行来源不明的镜像。
3. Python 不可用也能执行。先查 PATH 和 macOS/Linux 的 `~/.local/bin/douyin-interact-bridge-cli` 或 Windows 的 `$env:LOCALAPPDATA\Programs\douyin-interact-bridge-cli\douyin-interact-bridge-cli.exe`。确认缺失且在安装范围内时由助手按系统直接运行下面对应的一条。安装失败先查原因，不要把下列命令当作第二轮自动重装。

macOS / Linux

```bash
curl -fsSL https://creator.douyin.com/doubridge/interact_bridge_cli/install.sh | bash
```

Windows PowerShell

```powershell
irm https://creator.douyin.com/doubridge/interact_bridge_cli/install.ps1 | iex
```

4. 使用实际可执行文件路径核对 `version --json` 和配套技能。新安装后按官方说明检查 `upgrade --check --json`。找不到命令先用完整路径。版本太旧或缺少功能，按官方指南升级并复验。安装后重新读取官方技能及安装说明。检查版本可能触发官方工具自身的更新，离线检查只用 doctor.py。
5. 实际操作平台工程前运行 `douyin-interact-bridge-cli auth status --require-access --json`。仅退出码 0 且 access_granted 为 true 才继续。遇到登录过期，复用有效授权页或按官方流程运行 `login --json`。让买家本人完成浏览器确认。提示邀请码时依官方指引提供申请入口，页面过期按官方流程刷新。用户确认后主动复核资格，接回原任务。不可代填验证码。安装与登录不包含上传和投稿。
6. 失败时先自行排查路径、工具依赖、网络及权限。禁止绕过系统安全设置。仍无法执行时才给买家具体的那一步操作、成功标志和复查方式。例如“系统要求本人确认，请在刚打开的抖音页面点确认授权，回来告诉我已授权，我会复查后继续打包”。对话中不贴密钥或原始账号日志。
