---
title: XVFB
description: X Virtual Framebuffer，在无图形界面的 Linux 上虚拟显示器以运行“有头浏览器”（规避 headless 指纹）
type: concept
created: 2026-04-20
updated: 2026-04-20
sources:
  - "[[wiki/summaries/用OpenClaw构建跨境电商多Agent流水线]]"
links:
  - "[[OpenClaw]]"
  - "[[反爬]]"
tags: [概念, 反爬, 浏览器自动化, Linux]
---
# XVFB

## 定义

XVFB（X Virtual Framebuffer）是在 Linux 服务器上“虚拟一个显示器”的技术，让浏览器以 `headless:false` 的方式运行。

在很多反爬场景（亚马逊/Reddit/Cloudflare 等）里，纯 headless 浏览器的指纹特征更容易被检测与拦截；XVFB 的思路是让浏览器“看起来像在真实桌面环境运行”。

## 典型用法（来源文章给出的落地片段）

```bash
sudo apt-get install -y xvfb

xvfb-run --auto-servernum \
  --server-args="-screen 0 1280x960x24" \
  openclaw gateway start
```

并配合浏览器配置把 headless 关掉：

- `headless: false`

## 为什么有效（机制解释）

- “无头浏览器”会暴露一组可检测的自动化特征（UA/WebGL/字体列表/Navigator 属性等差异）。
- XVFB 让浏览器走“有头路径”，减少指纹异常点，从而提高通过率。

## 适用边界

- 只解决“是否存在 GUI 环境”的一类特征，并不等价于完整的隐身方案；实际仍需配合其他浏览器反检测策略。

## 来源

- [[用OpenClaw构建跨境电商多Agent流水线]]

---
