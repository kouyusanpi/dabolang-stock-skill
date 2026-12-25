# 安装和更新 yyqdata

从 [GitHub](https://github.com/kouyusanpi/dabolang-stock-skill) · [Gitee](https://gitee.com/kouyusanpi/dabolang-stock-skill) 任选一个来源。下例适用于 macOS 或 Linux 首次安装到 Claude Code。

```bash
git clone https://github.com/kouyusanpi/dabolang-stock-skill.git
# 两个来源任选一个，也可以执行下面这行
# git clone https://gitee.com/kouyusanpi/dabolang-stock-skill.git
cd dabolang-stock-skill
mkdir -p ~/.claude/skills
cp -R yyqdata/. ~/.claude/skills/yyqdata/
```

其他客户端请将上面最后两行中的 `~/.claude/skills` 换成相应的目录。安装后，目标目录中应有 `yyqdata/SKILL.md` 和 `yyqdata/references/`。重新加载技能或启动新会话。

| 客户端 | 用户技能目录 |
|---|---|
| Claude Code | `~/.claude/skills` |
| OpenClaw | `~/.openclaw/skills` |
| Hermes Agent | `~/.hermes/skills` |
| Codex | `~/.agents/skills` |
| Cursor | `~/.cursor/skills` |

## 配置访问

到[大波浪金融数据工作台](https://www.yyqyx.com/data-client/)查看接入指南和令牌权限。请使用服务方确认的 HTTPS 接口根地址，不含末尾的 `/openapi/v1`。若只有 HTTP 地址，请先联系服务方确认加密接入方式。不要向明文地址发送令牌。

- 托管环境可通过密钥管理器注入 `YYQDATA_TOKEN`，并设置 `YYQDATA_API_BASE_URL`。
- 自行安装时，也可以在安装后的 `yyqdata` 目录中运行下面的命令。把服务地址和本人令牌填入本地 `config.json`。切勿把实际配置放到公开仓库、聊天记录或 Issue 中。

```bash
(umask 077 && test ! -e config.json && cp config.json.example config.json)
chmod 600 config.json
```

已配置可信地址、服务支持试用且本人同意时，可让 Agent 申请免费令牌。试用时长和频率限制以服务返回为准。

## 验证与更新

1. 请 Agent「检查 yyqdata 权限，只展示可用数据维度和每分钟次数」。它应访问 `POST /openapi/v1/whoami`。请勿打印完整响应或令牌。
2. 如有 `stock.kline` 权限，再问「列出 600519.SH 最近 5 个交易日的收盘价和成交额，标出日期和单位」。权限自查成功不代表行情查询成功。
3. 若出现 401，请核对连接地址、令牌有效期、允许的出口 IP 和权限。遇到限流请等待配额恢复。
4. 更新时，在克隆的仓库中运行 `git pull --ff-only`，备份已有安装目录后重新复制 `yyqdata/.`。保留本地 `config.json`，不要把它复制回源码目录。
