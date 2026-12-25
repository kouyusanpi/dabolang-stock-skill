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

## 今天的涨停和行业资金（免 Key）

在技能目录运行 `python3 query.py --market`，或者直接问「今天 A 股多少家涨停，哪些行业净流入和净流出最多？」无需登录、填写接口地址或领取试用。程序只向官网发送公开 HTTPS GET 请求，不读取个人令牌。

| 数据 | 交易时段及午休 | 收盘以后 |
|---|---|---|
| 涨停家数 | 统计当时仍封板的股票，炸板单列 | 数据源明确确认收盘名单后显示收盘值 |
| 东财一级行业资金 | 按成分股每分钟的涨跌方向和成交额累计估算，单位亿元 | 继续按分时累计方向净额排名。收盘主力净额另列，单位亿元 |

对照[官网板块分时](https://www.yyqyx.com/sector-flow)时，先核对交易日、行业分类和截至时间。午休保留上午的快照。行情时间以 `sectors.as_of` 为准，`members_as_of` 有值时表示沿用了该日的行业成分。

- 默认查东财一级（`dc_l1`）。明确要看申万一级时，运行 `python3 query.py --market --plate-type sw_l1`。同名行业的成分股可能不同。
- `sectors.rows` 列出全部有效行业，`members` 和 `total_members` 分别是有分钟数据的成分股数和成分股总数。官网会剔除覆盖率低于 80% 的行业。以实际返回数为准。
- `net_yi` 对应「分时累计方向净额」，`close_real_yi` 对应「收盘主力对照」。分时到达 15:00 且各行业主力净额齐全、未全部为零时，才提供 `sectors.close_main` 排名。缺失值保留为 `null`。

两项分开更新。收盘主力快照会随数据补录变化。待披露时仍展示带时间的估算。数据延迟超过 5 个交易分钟会提示，午休时间不计。查询日按北京时间确定，休市、盘前或更新延迟时不会把历史记录当作今天。个别接口失败会标明缺失项，两项均无有效数据时命令返回非零状态。

## 从旧版迁移

旧仓 `yyqdata-stock-skill` 将 `SKILL.md` 放在仓库根目录。当前 GitHub 和 Gitee 的 `dabolang-stock-skill` 使用 `yyqdata/` 子目录，官网 ZIP 也采用同样结构。只保留一个启用的 `yyqdata` 目录，避免把整个源码仓库和解压后的技能同时安装。

先将旧目录备份到客户端不会扫描的位置，再将新版 `yyqdata` 放入技能目录。保留个人配置。若旧目录有 `config.json`，先核实令牌归属与 HTTPS 地址，勿把旧版 `update.sh` 复制进新版。重新加载技能，运行 `python3 query.py --market` 验证公开查询。需要查个人权限时再运行 `python3 query.py --whoami`。

## 首次使用 OpenAPI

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


## 权限核对

按品类订阅并使用 Key 调用。股票、衍生品和实时分钟分别授权，部分数据提供免费额度或试用。`whoami` 中的 `scopes`、`allowedPaths` 和 `rateLimitPerMin` 用于核对调用范围、路径和限频。`products` 列出当前 Key 可使用的产品代码，可能包含试用或已有授权，不能据此推断购买记录。实际权益、有效期和剩余额度以[金融数据工作台](https://www.yyqyx.com/data-client/)和服务端校验为准。

按北京时间区分历史和当日。A 股与期货的实时 1 分钟数据需核对实时分钟权益，跨日窗口可能同时涉及历史和实时授权。期权分钟线按历史覆盖范围查询。

仅查询已有结果。`execute` 会触发重算，可能覆盖已有结果。不得用它补空、验权、试连接或自动重试。

业务码 230 表示产品暂停，231 表示需要订阅，235 表示注册时间待核验。遇到这些情况应说明原因并停止该请求，不得把拒绝访问写成空记录。
