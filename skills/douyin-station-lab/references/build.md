# 从空目录到可验收版本

先依[环境检查](setup.md)核实小站 CLI 和使用资格，核验通过后再操作平台工程。画面按[美术验收](art.md)逐帧核对。

下列命令按抖音互动工具 1.3.0 整理。先查本机版本、帮助、官方技能的容器与自检说明，以当前模板及账号权限为准。未安装时通过抖音创作者官方渠道取得 douyin-interact-bridge-cli 和配套技能，核实安装来源。需要时主动按[安装流程](bridge.md)装好并核验。安装受阻可先交本地手感原型，标清平台未测。

## 工程

在项目根目录运行，已有源码跳过 template。src 保持空目录或待创建。素材原稿、封面、视频、测试记录与包放在 src 外。

```sh
douyin-interact-bridge-cli version
douyin-interact-bridge-cli template src --engine canvas --name "潮汐印章"
douyin-interact-bridge-cli check src --json
douyin-interact-bridge-cli pack src --json
```

保留模板 SDK 与入口。先把示例玩法替换为独立的状态更新函数，再绑定输入、渲染和声音。每次动作只结算一次，按下记录指针，移动更新预览，抬起提交，取消、切后台或切页清空按压。使用实际经过时间，恢复时重置时钟。结算后等原手指离开，下一次新按下才可重开。存储只保留必要进度、最佳记录与静音偏好。加载失败可恢复，不让非核心资源阻塞第一次操作。

|位置|应实现|重点验证|
|---|---|---|
|封面|突出真实目标和一次动作的结果|缩小和裁切后仍能认出，点入内容兑现承诺|
|推荐流 Feed|只用独立单击。复杂手势给一次点按反馈并说清进入详情能做什么|不提示原地拖动、长按或快速连点。外横使用常驻平台主按钮，外竖按模板使用唯一入口或纯 Feed 闭环|
|详情|接续上一步，长按或拖动示范随首次输入消失|直接冷启动也能玩，返回再进不会重复扣次数或叠加监听|
 
按宿主视口、安全区和遮挡区动态排版。背景铺满，目标、文字和触控区避开侧栏与底栏。绘图与命中检测共用坐标变换，像素倍率只换算一次。首帧可操作后按模板发就绪信号。音频遵守静音、首次交互解锁和后台暂停。

## 验收

按 check 的规则号修复，复查警告。取 pack 返回的实际 ZIP 路径替换下方文件名。先看 preview --help 和官方 preview-selftest 说明，根据实际控件生成动作文件，别照搬其他游戏坐标。

```sh
douyin-interact-bridge-cli preview "game.zip" --json --no-open --port 0 --selftest-browser auto --scene feed --actions qa/actions.json --evidence qa/feed
douyin-interact-bridge-cli preview "game.zip" --json --no-open --port 0 --selftest-browser auto --scene detail --evidence qa/detail
```

每版使用新的证据目录。正式 Feed 验收不锁定单档 DPR，核实 pixel_ratio_runs 中 1 和 2 两档真实触摸均通过。详情冷启动单独核实。纯 Feed 无详情时跳过第二条。自绘入口用实际点击断言进入详情、返回和再次进入。纯 Feed 在用例声明 feed_only，只测适用场景。查看实际截图与测试报告，未覆盖的路径单列。测试首击、边缘、滑出取消、静音、失败重开、连续多局、后台恢复。真机另记设备、帧率变化、内存和发热。自检通过只证明覆盖到的行为。

交源码、资源来源清单、可复测 ZIP 与校验值、封面、截图、版本及已知问题。先按[提交前检查](submit.md)核对材料和历史草稿。用户要上传时核对目标账号、同版首屏和封面，按当前工具 upload 流程操作，保存任务号与版本。超时先查 status 和审核状态，避免重复上传。用户要求投稿时再走 publish，网页仍需确认时明确说明。打开投稿页不等于发布成功。
