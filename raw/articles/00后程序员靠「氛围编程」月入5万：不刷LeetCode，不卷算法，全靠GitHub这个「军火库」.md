---
title: "00后程序员靠「氛围编程」月入5万：不刷LeetCode，不卷算法，全靠GitHub这个「军火库」"
source: "https://mp.weixin.qq.com/s/LoinU-cgVoInkK6dsuPDAg?click_id=1"
author:
  - "[[吾想]]"
published:
created: 2026-04-16
description: "当同龄人还在刷300道LeetCode，B站UP主用GitHub上一个冷门中文仓库，30天肝出3款小游戏，单月"
tags:
  - "weixin"
---
吾想 *2025年12月22日 13:33*

当同龄人还在刷300道LeetCode，B站UP主用GitHub上一个冷门中文仓库，30天肝出3款小游戏，单月变现5万。他说：「不是AI太强，是我找到了国产Prompt军火库——vibe-coding-cn。」

![[Image 5.png]]

## 01｜道：凡AI能做的，绝不动手

阿星的第一原则： **把大脑从「怎么写」解放到「写什么」** 。

- 需求文档 = 给AI的「剧本」
- 技术栈文档 = 给AI的「道具清单」
- 实施计划 = 给AI的「分镜脚本」

「先写剧本再开机，否则AI就是脱缰的哈士奇。」

这套「剧本」来自GitHub爆火项目 **vibe-coding-cn** ——一个把AI编程从“玄学”变“工程”的中文军火库，3天上星榜，1.2k星，B站UP主直呼：终于不怕AI写崩代码了！

## 02｜法：一句话目标 + 正交拆分

阿星的产品公式： **一句话目标 = 用户痛点 + 场景 + 差异化**

> 「做一款打工人在地铁能单手玩的解压小游戏，30秒一局，广告变现。」

随后用「正交拆分」让AI并行：

- 美术生成 → 独立会话
- 关卡设计 → 独立会话
- 音效BGM → 独立会话

「别让AI一次干完所有活，它会精神分裂。」

拆分模板哪来的？直接克隆

```
vibe-coding-cn/i18n/zh/prompts/coding_prompts/正交拆分器.md
```
，改3个变量就能用。

## 03｜术：上下文就是第一性原理

阿星的「记忆银行」文件夹， **仓库给模板，他填内容** ：

memory-bank/

├── game-design-document.md # 剧本（仓库模板）

├── tech-stack.md # 道具（仓库模板）

├── implementation-plan.md # 分镜（仓库模板）

├── progress.md # 场记（仓库模板）

└── architecture.md # 设定集（仓库模板）

每次开新会话，先让AI「读剧本」再开拍。  
**垃圾进，垃圾出；剧本稳，AI顺。**

## 04｜器：4个免费工具 + 军火库外挂

| 工具 | 用途 | 阿星技巧 | 来源 |
| --- | --- | --- | --- |
| **Claude Code** | 主编程引擎 | ``` /clear ``` 清上下文，防AI「失忆」 | 官方 |
| **Superwhisper** | 语音转prompt | 地铁里口述需求，AI自动整理成文档 | 第三方 |
| **BrowserTools** | 一键抓报错 | 控制台error自动截图发给AI | 第三方 |
| **prompts-library** | Excel↔Markdown互转 | 用飞书表格维护prompt，自动同步本地 | **军火库自带** |
| **backups/** | 一键快照+Git tag | AI改崩代码秒回滚 | **军火库自带** |

「我把军火库当『外脑』，自己只负责创意和审核。」

## 05｜闭环：30天交付流水线

| 阶段 | 工具 | 模板来源 |
| --- | --- | --- |
| Day1　剧本生成 | ①剧本生成器prompt | 仓库 `coding_prompts/` |
| Day2-3　原型 | ②正交拆分器prompt | 仓库coding\_prompts/ |
| Day4-7　关卡 | ③记忆银行更新器prompt | 仓库coding\_prompts/ |
| Day8-10　美术 | ``` canvas-design ``` | 仓库skills/ |
| Day11-15　广告SDK | implementation-plan.md | 仓库模板 |
| Day16-20　多语言 | system\_prompts/国际化.md | 仓库system\_prompts/ |
| Day21-30　宣传片 | assistant\_prompts/视频脚本.md | 仓库 `assistant_prompts/` |

「30天，我全程只干两件事：口述创意 + 审核输出。」

## 06｜项目高光速览（能直接抄的）

- **中文双语** ：所有prompt、文档、注释中英对照，Cursor高亮0乱码。
- **MIT协议** ：prompt、脚本、模板可商用，已有团队2天交付外包，纯利5位数。
- **防崩神器** ：「记忆银行」4件套锁死上下文，AI再嗨也跑不出剧本。
- **Excel飞书联动**
	```
	prompts-library
	```
	一键把飞书表格同步成Markdown，运营也能改prompt。
- **一键回滚** ：
	```
	backups/一键快照.sh
	```
	改崩代码秒恢复，再也不用
	```
	/rewind
	```
	拼人品。

## 07｜3步把军火库变成你的外挂

## 1️⃣ 克隆

```bash
git clone https://github.com/2025Emma/vibe-coding-cn.git
```

2️⃣ **安装**

```bash
cd vibe-coding-cn/libs/external/prompts-librarypip install -r requirements.txt
```

**3️⃣ **跑起来****

```css
python main.py
```

## 08｜网友真实反馈

> 「用它的‘正交拆分’prompt，把需求拆成4个并行任务，2天搞定客户Admin后台，老板以为我偷偷加班。」  
> ——@阿星|自由开发者

> 「把prompts-library接进公司飞书，运营自己改文案，AI自动出页面，前端同事终于不被‘再调一像素’折磨。」  
> ——@Lily|创业公司CTO

**别再一个人踩坑了，整个仓库都是你的外挂。**  
先去给

vibe-coding-cn 点个star，让AI听你指挥，而不是把你逼疯。

项目链接：https://github.com/2025Emma/vibe-coding-cn

关注我，了解更多AI知识！

**微信扫一扫赞赏作者**

继续滑动看下一个

吾想

向上滑动看下一个

解释