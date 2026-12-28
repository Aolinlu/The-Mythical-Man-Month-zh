# 《人月神话》中文翻译

在线阅读：<https://aolinlu.github.io/The-Mythical-Man-Month-zh/>

这是 Frederick P. Brooks, Jr.《The Mythical Man-Month》的中文翻译与插图重绘项目，面向正在做软件、管理软件项目，或想理解软件工程历史的读者。

## 为什么重新做一份

本项目建立在一个旧开源仓库的基础上，继续整理其中的译文和插图，让读者能直接读懂书中的论述。

旧仓库采用 MIT 协议。本项目据此重新发布项目文件，并在鸣谢中保留原仓库链接。书籍正文的著作权仍归原作者及其他权利人所有；本仓库不主张改变原书的权利状态。

## 项目范围

- 按原版逐段核对第 1–19 章及两个尾声。
- 统一「架构」「概念完整性」「程序产品」「人月」等全书术语。
- 完整保留并翻译章末的 Notes and References，以 `[原注 N](#原注)` 回链正文。
- 按原书核对数字、比例、型号、年份和算例。
- 用可编辑的 SVG 重绘关系图、流程图和图表，并为每幅图补充无障碍描述。
- 为每幅 SVG 图提供日间与夜间两套配色，随站点主题自动切换。

## 目录

完整目录见 [`docs/README.md`](docs/README.md)。主要章节如下：

- [第 1 章 焦油坑](docs/ch1.md)
- [第 2 章 人月神话](docs/ch2.md)
- [第 3 章 外科手术式团队](docs/ch3.md)
- [第 4 章 贵族专制、民主政治和系统设计](docs/ch4.md)
- [第 5 章 画蛇添足](docs/ch5.md)
- [第 6 章 贯彻执行](docs/ch6.md)
- [第 7 章 为什么巴比伦塔会失败？](docs/ch7.md)
- [第 8 章 胸有成竹](docs/ch8.md)
- [第 9 章 削足适履](docs/ch9.md)
- [第 10 章 提纲挈领](docs/ch10.md)
- [第 11 章 未雨绸缪](docs/ch11.md)
- [第 12 章 干将莫邪](docs/ch12.md)
- [第 13 章 整体与部分](docs/ch13.md)
- [第 14 章 祸起萧墙](docs/ch14.md)
- [第 15 章 另外一面](docs/ch15.md)
- [初版尾声](docs/epilogue.md)
- [第 16 章 没有银弹：软件工程的本质与偶然](docs/ch16.md)
- [第 17 章 再论《没有银弹》](docs/ch17.md)
- [第 18 章 《人月神话》的观点：是或非？](docs/ch18.md)
- [第 19 章 20 年后的人月神话](docs/ch19.md)
- [增订版尾声](docs/epilogue-1995.md)

## 本地开发

需要 Node.js 和 npm。安装依赖后运行：

```sh
git clone https://github.com/Aolinlu/The-Mythical-Man-Month-zh.git
cd The-Mythical-Man-Month-zh
npm install
npm run docs:dev
```

构建静态站点：

```sh
npm run docs:build
```

## 鸣谢

参考仓库：[Cactus-proj/The-Mythical-Man-Month-zh](https://github.com/Cactus-proj/The-Mythical-Man-Month-zh)。

## License

项目代码、站点配置和其他项目文件遵循 [MIT License](LICENSE)。原书及其内容的权利归原作者及其他权利人所有。
