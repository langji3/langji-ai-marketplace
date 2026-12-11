# Langji AI Marketplace MVP 设计（历史摘要）

2026 年 6 月的首版设计把市场定位为分发仓库：插件在各自的源码仓库维护，市场收录经过验证、可供宿主读取的发布快照。

`catalog/plugins.json` 是工具无关的目录；`.agents/plugins/marketplace.json` 和 `.claude-plugin/marketplace.json` 分别供 Codex 和 Claude Code 发现安装入口。发布快照只包含安装所需的资源，不携带源码仓库的 Git 历史。首版不负责自动发布、复杂版本解析或 CI。

本文记录当时的设计边界。当前收录情况以[市场首页](../../../README.md)为准。
