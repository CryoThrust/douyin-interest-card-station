# 从九宫格到 20 关，先让第一关能玩

打开[晚安猫旅馆](https://oakai.asia/rr-card/guide/night-cats/#314159)，试着找出唯一醒着的小猫。左上角可以暂停。继续挑战后，点右上角的小衣服就能换主题。记下你第一眼看的地方和第一下点的位置。这就是你要教 AI 做出来的画面。

![四个阶段的找猫游戏网页实录](../night-cats/docs/gameplay.jpg)

## 先选对下载包

- **想亲手做一遍**，下载[练习包](https://oakai.asia/rr-card/guide/night-cats-starter.zip)。解压后打开 `learn.html`。有题目和素材，游戏入口由你和 AI 一起生成。
- **想先改现成游戏**，下载[整套课程](https://oakai.asia/rr-card/guide/douyin-course.zip)。解压后打开 `night-cats/index.html`。改题目找 `night-cats/levels.js`，查动作看[图鉴](../night-cats/docs/atlas.jpg)。
- **只想试一试**，手机直接打开上面的试玩链接。先不用下载或登录。

## 第一关只用三张图

让 AI 编程工具打开练习包中能看到 `assets` 和 `levels.js` 的那个文件夹。`scene.webp` 是空底图，另外两张分别是睁眼和熟睡的猫。看见 `docs/first.jpg` 时，把它当成摆放参考。

```text
请用 assets/night/scene.webp 做底图，在木框里放 3 行 3 列的按钮。目标项是 1 张 awake-0.webp，干扰项是 8 张 sleep-0.webp，都从 assets/night/ 取。先按数量放好再打乱，保证每局只有一只醒猫。点到醒猫就显示对勾和重玩，点错只显示红叉。按 docs/first.jpg 对齐位置。只做一个本地网页，告诉我新建了哪些文件。
```

**目标项**就是要找的那只猫。**干扰项**是让你仔细辨认的其他猫。若九个格子分别随机选择睡猫或醒猫，就可能出现一只都没醒的情况。把「先放好数量，再打乱」写进需求，能避免这个问题。

## 每次只加一条新规则

| 阶段 | 跟 AI 说什么 | 你来验收 |
| --- | --- | --- |
| 第 1 至 5 关 | 只换要找的动作和干扰项 | 每关只有一个正确答案 |
| 第 6 至 10 关 | 扩成 4 × 4，左右按看屏幕的人来分 | 只睁左眼和右眼能区分 |
| 第 11 至 15 关 | 找齐多只，已点中的格子画勾 | 连点同一格只算一只 |
| 第 16 至 20 关 | 按箭头顺序找，标出下一步 | 先点错的眼镜猫，后面还能再点 |

把这一套出题规则写成表，就叫**关卡配置**。在[七轮对话练习](https://oakai.asia/rr-card/guide/night-cats/learn.html)里按顺序做，也可以直接[试着出第 21 关](https://oakai.asia/rr-card/guide/night-cats/learn.html#lab)。如果你刚刚完成第一关，继续练习时从第 3 轮接上。完成的网页先保留一份，下节会用它说明小站需要改哪些地方。
