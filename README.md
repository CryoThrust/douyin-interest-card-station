# 抖音兴趣卡与抖音小站 · 从 0 到 1 新手教程

**第一次做，先[打开第 1 课](https://oakai.asia/rr-card/guide/#first)。** 点亮三颗星，把信里的祝福换成自己写的一句话。用浏览器就能完成，不需要先装开发工具、注册 GitHub 或开通抖音创作权限。

[打开互动课本](https://oakai.asia/rr-card/guide/)　·　[下载整套教程、源码和素材](https://oakai.asia/rr-card/guide/douyin-course.zip)　·　[遇到问题，查这里](lessons/04-help.md)

[![课程首页。先点亮三颗星，再选择抖音兴趣卡或抖音小站。](media/overview.jpg)](https://oakai.asia/rr-card/guide/)

## 兴趣卡和抖音小站，先学哪个？

| 我想做什么 | 跟哪条路线 | 先看效果 |
| --- | --- | --- |
| 让朋友点几下，拆开一封生日信 | **A · 抖音兴趣卡**，先学卡面和打开后的落地页 | [点亮三颗星](https://oakai.asia/rr-card/guide/letter.html) |
| 做一个能连续闯关的找猫游戏 | **B · 抖音小站**，先做网页原型，再学推荐页、详情页和打包 | [玩 20 关猫旅馆](https://oakai.asia/rr-card/guide/night-cats/#314159) |

这是两条教学路线，两边都可以设计轻量互动。**先读 01、02，再选 A 或 B，最后读 03。** 没有创作权限也能完成网页练习。两个案例均为网页原型，平台操作按当时的官方工具、账号权限和审核结果进行。

## 四步上手目录

| 步骤 | 这步做什么 | 链接 |
| --- | --- | --- |
| 第 1 步 | 先玩 1 分钟，看懂能做出什么 | [查看第 1 步](lessons/step1-play.md) |
| 第 2 步 | 下载素材和 Skill，直接让 AI 帮你做 | [查看第 2 步](lessons/step2-ai.md) |
| 第 3 步 | 抖音小站全流程 + 怎么把作品做好 | [查看第 3 步](lessons/step3-station.md) |
| 第 4 步 | 做错了、卡住了，怎么跟 AI 说 | [查看第 4 步](lessons/step4-help.md) |

## 不会写提示词，第一句发什么？

在电脑上新建一个空文件夹，用能编辑本地文件的 AI 编程工具打开它。把下面这段发进去。只用手机的读者可以先[改一句祝福，生成自己的提示词](https://oakai.asia/rr-card/guide/#practice)。

```text
请在当前空文件夹里创建一个能直接打开的 index.html。画面里有三颗星和一封信。点一颗星，它就变金色。同一颗只算一次。三颗都亮起后，才显示“等下次天晴，我们一起去看海”。点“再拆一次”回到 0 / 3。只在本地做，先不要上传或发布。做完告诉我怎么打开。
```

**试着故意点错。** 先点左边两次，再点右边一次。如果信已经打开，把这句发给 AI。

```text
我点的是左、左、右。现在已经拆信了，预期应该停在 2 / 3。请按星星的位置去重，保持画面不变。改完再试一次重玩。
```

## 下载后，双击哪一个文件？

解压整个文件夹，先打开最外面的 `index.html`。两份示例和课程正文都在里面，不需要联网。跳到外部资料、使用在线 AI 和平台功能时需要网络。

| 文件 | 用途 |
| --- | --- |
| `index.html` | 互动课本，能点星星、选路线、逐段复制提示词 |
| `letter.html` | 生日信编辑版，能换祝福并下载收信版 |
| `night-cats/index.html` | 完整 20 关试玩版 |
| `night-cats/learn.html` | 七轮 AI 对话和出题练习 |
| `night-cats/assets/` | 72 张猫图、2 张空底图，配合[动作图鉴](night-cats/docs/atlas.jpg)使用 |
| `night-cats/levels.js` | 20 关出题表，决定每关要找什么 |
| `skills/` | 开源工作流 Skill（`douyin-game-studio` 与 `douyin-station-lab`），可复制到本地 AI 工具直接使用 |

想让 AI 从空白开始做猫旅馆，另取[不含成品代码的练习包](https://oakai.asia/rr-card/guide/night-cats-starter.zip)。想看原图与制作过程，打开[猫旅馆美术和源码仓库](https://github.com/CryoThrust/night-cats)。想研究兴趣卡工程，打开[生日信组件与测试](https://github.com/CryoThrust/three-star-letter)。

## 官方入口与验证范围

- [抖音兴趣卡官方页](https://developer.open-douyin.com/interest-cards) · [兴趣卡 CLI 说明](https://www.npmjs.com/package/@open-dy/interest-card-cli)
- [抖音小站官方创作指引](https://creator.douyin.com/doubridge/portal/guide) · [抖音小站门户](https://creator.douyin.com/doubridge)

绒绒卡铺维护的非官方中文教程。2026 年 12 月 31 日核对平台说明。已验证浏览器课本与网页案例，未在抖音真机或投稿流程中验证。课程 ZIP 仅供学习，不可直接作为平台投稿包。本人授权、同步、上传和提交请分别核对。

原创教程、示例代码和随附图片按 [MIT 许可](LICENSE) 提供。修改教材时编辑 `lessons/` 和 `tools/home.html`。仅重新生成课本需要 Node.js 与 `marked` 17，在仓库根目录执行 `node tools/build.cjs`。

![小 Y 的 AI 实战圈](media/community-banner.png)
