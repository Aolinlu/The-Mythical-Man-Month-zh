import { defineConfig } from 'vitepress'

const chapters = [
  { text: '第 1 章 焦油坑', link: '/ch1' },
  { text: '第 2 章 人月神话', link: '/ch2' },
  { text: '第 3 章 外科手术式团队', link: '/ch3' },
  { text: '第 4 章 贵族专制、民主政治和系统设计', link: '/ch4' },
  { text: '第 5 章 画蛇添足', link: '/ch5' },
  { text: '第 6 章 贯彻执行', link: '/ch6' },
  { text: '第 7 章 为什么巴比伦塔会失败？', link: '/ch7' },
  { text: '第 8 章 胸有成竹', link: '/ch8' },
  { text: '第 9 章 削足适履', link: '/ch9' },
  { text: '第 10 章 提纲挈领', link: '/ch10' },
  { text: '第 11 章 未雨绸缪', link: '/ch11' },
  { text: '第 12 章 干将莫邪', link: '/ch12' },
  { text: '第 13 章 整体与部分', link: '/ch13' },
  { text: '第 14 章 祸起萧墙', link: '/ch14' },
  { text: '第 15 章 另外一面', link: '/ch15' },
]

const anniversaryChapters = [
  { text: '初版尾声', link: '/epilogue' },
  { text: '第 16 章 没有银弹：软件工程的本质与偶然', link: '/ch16' },
  { text: '第 17 章 再论《没有银弹》', link: '/ch17' },
  { text: '第 18 章 《人月神话》的观点：是或非？', link: '/ch18' },
  { text: '第 19 章 20 年后的人月神话', link: '/ch19' },
  { text: '增订版尾声：五十年的惊奇、兴奋和喜悦', link: '/epilogue-1995' },
]

export default defineConfig({
  title: '《人月神话》中文翻译',
  description: 'Frederick P. Brooks 的《人月神话》中文翻译。',
  lang: 'zh-CN',
  base: '/The-Mythical-Man-Month-zh/',
  lastUpdated: true,
  // GitHub Pages serves the generated .html files directly.
  cleanUrls: false,
  vite: {
    build: {
      // Keep SVG filenames available so the theme can swap light/dark figures.
      assetsInlineLimit: 0,
    },
  },
  head: [
    ['link', { rel: 'icon', href: '/The-Mythical-Man-Month-zh/mark.svg' }],
  ],
  sitemap: {
    hostname: 'https://aolinlu.github.io/The-Mythical-Man-Month-zh/',
  },
  themeConfig: {
    logo: {
      src: '/mark.svg',
      alt: '《人月神话》中文翻译',
    },
    siteTitle: '《人月神话》中文翻译',
    nav: [
      { text: '开始阅读', link: '/ch1' },
      { text: '完整目录', link: '/README' },
      { text: 'GitHub', link: 'https://github.com/Aolinlu/The-Mythical-Man-Month-zh' },
    ],
    sidebar: [
      {
        text: '初版：焦油坑里的工程学',
        collapsed: false,
        items: chapters,
      },
      {
        text: '增订版：二十年后的回望',
        collapsed: false,
        items: anniversaryChapters,
      },
    ],
    outline: {
      level: [2, 3],
      label: '本章小节',
    },
    docFooter: {
      prev: '上一章',
      next: '下一章',
    },
    lastUpdatedText: '最近校订',
    returnToTopLabel: '回到顶部',
    sidebarMenuLabel: '打开目录',
    darkModeSwitchLabel: '切换主题',
    lightModeSwitchTitle: '切换到浅色模式',
    darkModeSwitchTitle: '切换到深色模式',
    search: {
      provider: 'local',
    },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/Aolinlu/The-Mythical-Man-Month-zh' },
    ],
    editLink: {
      pattern: 'https://github.com/Aolinlu/The-Mythical-Man-Month-zh/edit/main/docs/:path',
      text: '在 GitHub 上改进这页',
    },
    footer: {
      message: '一份面向程序员的中文翻译，持续校对中。',
      copyright: '原书版权归原作者及权利人所有；项目文件遵循 MIT 协议。',
    },
  },
})
