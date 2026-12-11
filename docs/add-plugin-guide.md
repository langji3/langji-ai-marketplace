# 登记与发布插件

**登记**：在 [catalog/plugins.json](../catalog/plugins.json) 的 `plugins` 数组中填写唯一的插件名、显示名称、说明和分类，并设置 `"status": "registered"`。同步更新首页。登记项没有可安装版本，不加入 Codex 或 Claude Code 安装清单。

**首次发布**：准备好可分发的插件后，将源码的发布快照放入 `plugins/<插件名>/`，记录源码地址、提交、版本和文件摘要。更新目录项，移除 `registered`，填入版本、来源与支持的宿主；在这些宿主的市场清单中加入安装入口，更新首页和对应的安装文档。

发布前运行 `python scripts/validate_marketplace.py` 校验目录、快照和宿主入口。
