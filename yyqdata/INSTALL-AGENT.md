# 安装和更新 yyqdata

[下载独立安装包](https://www.yyqyx.com/skill-direct.zip)，解压后复制整个 `yyqdata` 目录到下表的目标目录即可。默认 HTTPS 地址已经配好。使用 Python 3.9+ 可直接查询，无需 pip。支持 HTTPS 请求的 Agent 也可以按 [SKILL.md](SKILL.md) 调用。

也可以从 [GitHub](https://github.com/kouyusanpi/dabolang-stock-skill) · [Gitee](https://gitee.com/kouyusanpi/dabolang-stock-skill) 任选一个来源。下例适用于 macOS 或 Linux 首次安装到 Claude Code。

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

## 首次使用

进入安装好的 `yyqdata` 目录。默认服务地址为 `https://www.yyqyx.com`。以下命令无需配置环境变量。

```bash
# 有令牌则复用，没有时申请免费试用并查询贵州茅台最近 5 根日 K
python3 query.py --apply-free
# 确认当前权限和限频
python3 query.py --whoami
# 查询另一只股票最近 3 根日 K
python3 query.py --path /openapi/v1/stock/kline/daily --body '{"tsCode":"000001.SZ","type":11,"page":1,"size":3}'
```

在 Agent 中可以直接说「用 yyqdata 查询 600519.SH 最近五个交易日的收盘价，缺少令牌时帮我申请并保存免费试用」。使用前请确认客户端允许调用本地工具并访问官网。

## 令牌与排错

- 脚本依次检查环境变量 `YYQDATA_TOKEN`、安装目录的 `config.json` 和个人配置 `~/.config/yyqdata/config.json`。设置了 `XDG_CONFIG_HOME` 时，个人配置在该目录的 `yyqdata/config.json`。
- `--apply-free` 只在无令牌时向官网申请。新令牌仅存入个人配置，文件权限为 0600。不要把令牌发到聊天、Issue 或代码仓库。
- 同一出口 IP 在 24 小时内只能匿名申请一次。如果已经领取，复用已有令牌或到[金融数据工作台](https://www.yyqyx.com/data-client/)查看授权。脚本不会自动替换失效令牌或付费。
- 脚本仅连接 `https://www.yyqyx.com`。若旧配置仍指向其他地址，请先核实凭据归属并移除旧地址。勿把第三方令牌用于本服务。
- 只有业务码 `0` 表示成功。HTTP 401 时查看业务码，`200` 表示缺少令牌，`203` 表示过期，`204` 表示出口 IP 不匹配，`205` 表示限流，`206` 表示权限不足。
- 更新前备份安装目录，再复制新版 `yyqdata`。保留原有个人配置。若使用源码，先在仓库运行 `git pull --ff-only`。
