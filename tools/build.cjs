// Run from the course root. Only the build step needs marked 17.
const fs = require('node:fs')
const { parse } = require('marked')
const read = (path) => fs.readFileSync(path, 'utf8')
const chapters = [
  [
    'first',
    '01',
    '01-first',
    '点亮三颗星，做一封自己的信',
    [
      ['practice', '换一句祝福'],
      ['talk', '第 02 课 · 和 AI 对话'],
    ],
  ],
  [
    'talk',
    '02',
    '02-talk',
    '怎么跟 AI 说，才能做出能点的网页？',
    [
      ['a1', 'A · 做兴趣卡'],
      ['b1', 'B · 做小站'],
    ],
  ],
  ['a1', 'A1', 'a1-card', '兴趣卡怎么做？先设计卡面和落地页', [['a2', 'A2 · 看手机预览']]],
  ['a2', 'A2', 'a2-preview', '把兴趣卡放进练习项目，用手机验收', [['publish', '第 03 课 · 检查投稿条件']]],
  ['b1', 'B1', 'b1-cats', '跟 AI 做猫旅馆，从九宫格到 20 关', [['b2', 'B2 · 了解小站适配']]],
  ['b2', 'B2', 'b2-station', '抖音小站怎么做？从网页到预览、打包', [['b3', 'B3 · 全流程、提质与配套 Skill']]],
  ['b3', 'B3', 'b3-station-pro', '抖音小站全流程、质量提升与配套 Skill', [['publish', '第 03 课 · 检查投稿条件']]],
  ['publish', '03', '03-publish', '投稿前检查什么？怎样确认作品已公开？', [['help', '遇到问题怎么问']]],
  ['help', '问答', '04-help', '找不到文件、图片不显示、预览没更新', [['practice', '练习写给 AI 的话']]],
]
const articles = chapters
  .map(([id, num, slug, title, next]) => {
    const body = parse(
      read(`lessons/${slug}.md`)
        .replace(/^# .*\n/, '')
        .replaceAll('](../', '](')
        .replaceAll('](https://oakai.asia/rr-card/guide/letter.html)', '](letter.html)')
        .replaceAll(
          '](https://oakai.asia/rr-card/guide/night-cats/#314159)',
          '](night-cats/index.html#314159)',
        )
        .replaceAll('](https://oakai.asia/rr-card/guide/night-cats/learn.html', '](night-cats/learn.html')
        .replace(/^## /gm, '### '),
    )
      .replace(/<table>[\s\S]*?<\/table>/g, (table) => {
        const labels = [...table.matchAll(/<th>(.*?)<\/th>/g)].map((m) => m[1])
        let n = 0
        return table.replace(/<td>/g, () => `<td data-label="${labels[n++ % labels.length]}">`)
      })
      .replaceAll('<table>', '<div class="table"><table>')
      .replaceAll('</table>', '</table></div>')
      .replace(
        /<pre><code class="language-text">([\s\S]*?)<\/code><\/pre>/g,
        '<div class="prompt"><pre>$1</pre><button class="copy">复制这段话</button></div>',
      )
      .replaceAll('<a href=', '<a rel="noopener" target="_blank" href=')
    const links = next.map(([slug, title]) => `<a href="#${slug}">${title} →</a>`).join('')
    return `<details class="chapter" id="${id}"><summary><span class="num">${num}</span>${title}</summary><article class="lesson">${body}<nav class="next"><a href="#lessons">目录 ↑</a>${links}</nav></article></details>`
  })
  .join('\n')
const letter = read('letter.html')
const scene = letter.slice(letter.indexOf('<div class="sky">'), letter.indexOf('<section id="note"'))
const note =
  '<section tabindex="-1" id="note" hidden><b>写给第一次做卡的你</b><p>刚才是你拆信，<br>下一封由你来写。</p><a href="#first">去写第一封信 →</a></section></div>'
const envelope =
  '<svg viewBox="60 120 280 210" aria-hidden="true">' +
  letter.slice(letter.indexOf('<path d="M70 200'), letter.indexOf('</svg>')) +
  '</svg>'
const library = [
  ['letter.html', '生日信 · 试做与保存'],
  ['night-cats/learn.html', '猫旅馆 · 七轮 AI 对话'],
  ['night-cats/docs/atlas.jpg', '动作图鉴 · 查 72 张小猫图'],
  ['https://github.com/CryoThrust/night-cats', '原图与制作脚本 · 下载 PNG'],
  ['https://github.com/CryoThrust/douyin-interest-card-station/tree/main/skills', '开源 Skill · 下载制作与提质工作流'],
  ['https://developer.open-douyin.com/interest-cards', '官方入口 · 抖音兴趣卡'],
  ['https://creator.douyin.com/doubridge/portal/guide', '官方指引 · 抖音小站'],
]
  .map(([url, title]) => `<a href="${url}">${title}</a>`)
  .join('')
fs.writeFileSync(
  'index.html',
  read('tools/home.html')
    .replace('<!-- interactive-letter -->', () => scene + note)
    .replace('<!-- envelope -->', () => envelope)
    .replace('<!-- chapters -->', () => articles)
    .replace('<!-- library -->', () => library + '<!-- more-resources -->'),
)
