# 更新已发布的插件

市场分发源仓库中已提交的快照。更新时，在源仓库验证并提交新版本，再将该提交的分发文件同步到 `plugins/<插件名>/`。

更新 [catalog/plugins.json](../catalog/plugins.json)、宿主安装清单、首页以及 `catalog/releases/<插件名>.json` 中的版本、源码提交和文件摘要。运行 `python scripts/validate_marketplace.py`，检查快照及来源记录后再发布。

用户可按 [Codex](install-codex.md) 或 [Claude Code](install-claude-code.md) 的步骤刷新和更新插件。
