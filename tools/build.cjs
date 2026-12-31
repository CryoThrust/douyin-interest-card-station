// Run from the course root. Only the build step needs marked 17.
const fs = require('node:fs')
const { parse } = require('marked')
const read = (path) => fs.readFileSync(path, 'utf8')
const chapters = [
  ['first', '01', 'step1-play', '先玩 1 分钟，看懂你要做什么', [['ai', '第 2 步 · 下载素材和 Skill 让 AI 做']]],
  ['ai', '02', 'step2-ai', '下载素材和 Skill，直接让 AI 帮你做', [['station', '第 3 步 · 抖音小站全流程与提质']]],
  ['station', '03', 'step3-station', '抖音小站全流程 + 怎么把作品做好', [['help', '第 4 步 · 卡住了怎么跟 AI 说']]],
  ['help', '04', 'step4-help', '做错了、卡住了，怎么跟 AI 说？', [['practice', '练一练，改一句发给 AI']]],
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
  ['https://oakai.asia/rr-card/guide/douyin-course.zip', '整套教程、源码和 Skill 下载'],
  ['https://github.com/CryoThrust/douyin-interest-card-station/tree/main/skills', '开源 Skill · 抖音小站制作说明书'],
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
