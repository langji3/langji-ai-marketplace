# 在 Claude Code 安装

添加市场，按需执行对应插件的安装命令，然后重载：

```text
/plugin marketplace add langji3/langji-ai-marketplace
/plugin install apifox-fast@langji-ai-marketplace
/plugin install code-simplifier@langji-ai-marketplace
/reload-plugins
```

更新已有安装：

```text
/plugin marketplace update langji-ai-marketplace
/plugin update apifox-fast@langji-ai-marketplace
/plugin update code-simplifier@langji-ai-marketplace
/reload-plugins
```

Apifox Fast 需 Node.js 18 或更高版本，以及已登录的官方 `apifox` CLI。运行方式见 [Apifox Fast 使用说明](../plugins/apifox-fast/README.md)。
