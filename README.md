# 大波浪数据 · A 股与港美股 AI Agent Skill

[大波浪数据官网](https://www.yyqyx.com/) · [金融数据工作台](https://www.yyqyx.com/data-client/) · [25 个提问示例](examples/prompts.md) · [接口目录](yyqdata/references/api-catalog.md)

> 今天 A 股多少家涨停？资金主要流向哪些行业？

在 Claude Code、OpenClaw、Cursor 或 Codex 中用中文提问，`yyqdata` 会先确认股票代码、交易日和可用权限，再查询行情，列出数据日期与来源。它使用 Markdown 和 REST API，无需运行 MCP 服务。

**数据口径更正**　股东持仓按股计。利润表净利润字段是 `nincome`，归母净利润是 `nincomeAttrP`。ETF 简称用 `csName`，全称用 `cname`。

**v3.10.3** 通过 `--whoami` 查看品类、试用状态和授权范围。查询工具会拒绝执行选股，遇到空结果或有特定口径限制时在 `notice` 中说明。

**金额与覆盖范围**  比较成交额时先核对单位。A 股、ETF 和境内指数日线按千元，A 股与 ETF 分钟线按元，期权和可转债日线按万元。东财大盘净额按元，当前北向成交额按百万元。详见[跨品种单位表](yyqdata/references/api-quick-reference.md#跨品种单位核对)。

电影票房、影视备案和台湾电子月营收覆盖有限。基金销售占比已核对至 2024 年，季度保有排名已核对至 2023 年末。请以实际返回日期为准，空记录不能按零统计。使用实时信号时还需区分未触发和数据未更新。

今日板块资金默认与[官网板块分时](https://www.yyqyx.com/sector-flow)一致，采用东财一级行业。涨跌停和板块资金都免 Key。

v3.10.3 收录 209 个数据接口（206 个只读查询、3 个选股执行入口）及 1 个权限自查接口。`/openapi/v1/token/info` 是 `/openapi/v1/whoami` 的别名。选股只查询已有结果。`execute` 会触发重算，可能覆盖已有结果。不得用它补空、验权、试连接或自动重试。

按品类订阅并使用 Key 调用。股票、衍生品和实时分钟分别授权，部分数据提供免费额度或试用。`whoami` 中的 `scopes`、`allowedPaths` 和 `rateLimitPerMin` 用于核对调用范围、路径和限频。`products` 列出当前 Key 可使用的产品代码，可能包含试用或已有授权，不能据此推断购买记录。实际权益、有效期和剩余额度以[金融数据工作台](https://www.yyqyx.com/data-client/)和服务端校验为准。

工作台 Key 和新签发的 Key 按对应品类的有效订阅或试用校验。迁移前已独立签发、授权未变更的长期 Key 可按原授权使用至原到期日。重新签发或变更授权后，按当前规则核验。

按北京时间区分历史和当日。A 股与期货的实时 1 分钟数据需核对实时分钟权益，跨日窗口可能同时涉及历史和实时授权。期权分钟线按历史覆盖范围查询。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Endpoints](https://img.shields.io/badge/Data_Endpoints-209-brightgreen.svg)](yyqdata/references/api-catalog.md)
[![Live Web](https://img.shields.io/badge/Web_Portal-yyqyx.com-orange.svg)](https://www.yyqyx.com/)

---

## 直接查今日 A 股行情

[下载最新版](https://www.yyqyx.com/skill-direct.zip) · [下载 v3.10.3](https://www.yyqyx.com/yyqdata-3.10.3.zip) · [安装到 Agent](yyqdata/INSTALL-AGENT.md)

v3.10.3 安装包的 SHA-256 为 `597f2c723e47a045f3d4cba5b697ffffc7e9d2def4d72f14162146f81e85e11c`。

**v3.10.3 安装包说明勘误**　`find-stocks` 只返回股票信息。请用 `shareholder/classify/list` 或公开披露核实股东全称，查询持仓用 `holder`。均价按季度资金流估算。影院名称筛选需逐行核对返回的 `cname`。

查询股东持仓时，请将 `calAvgPrice` 设为 `0`。当前均价选项可能报错。个股所属板块如果缺少代码、名称或类型，请将该条标为待核实，不能只按返回行数统计板块数量。

解压后在包含 `yyqdata` 目录的位置运行以下命令。需要 Python 3.9 或更高版本，无需安装第三方库。

```bash
python3 yyqdata/query.py --market
```

这条命令显示[涨停、跌停和炸板家数](https://www.yyqyx.com/limit-up)，以及东财一级行业净流入、净流出前五。每项都有独立的更新时间。缺少当天数据时会明确提示。

- 对照[官网板块分时](https://www.yyqyx.com/sector-flow)时，请看同一交易日、同一分钟的「分时累计方向净额」。`sectors.rows` 列出全部有效行业，`net_yi` 是按分钟成交方向估算的累计净额，单位为亿元。收盘后仍按此列排序。
- 查看收盘主力资金时，请看单列的 `sectors.close_main`。数据尚未齐全时，这一项为 `null`。
- 需要申万一级行业时执行 `python3 yyqdata/query.py --market --plate-type sw_l1`。两套分类的成分股不同，同名行业的金额和覆盖数可能不同。

## 查询个股历史行情

```bash
python3 yyqdata/query.py --apply-free
```

这条命令会优先使用已有令牌。没有令牌时，它会申请免费的个人试用，保存在用户配置目录，然后返回贵州茅台（600519.SH）最近 5 根日 K。后续运行 `python3 yyqdata/query.py` 即可。数据接口默认使用 `https://www.yyqyx.com`，无需填写地址。试用有频次、来源 IP 和权限限制。

也可以复制整个 `yyqdata` 目录到 Agent 的技能目录，重新加载后对它说「用 yyqdata 查询贵州茅台最近五个交易日的收盘价。没有令牌时，帮我申请并保存免费试用」。

## 直接浏览市场数据

可以直接在浏览器里查行情、看复盘或做练习。

- [市场数据导航](https://www.yyqyx.com/discover)
- [Quant 市场研究台](https://www.yyqyx.com/quant/) · 市场温度、资金流、ETF 与回测
- [大波浪 K 线练习](https://www.yyqyx.com/kt/) · 盲测与复盘
- 市场专题
  - [打板专区与连板率统计](https://www.yyqyx.com/limit-radar) · [涨停复盘](https://www.yyqyx.com/limit-up) · [龙虎榜](https://www.yyqyx.com/lhb) · [主力资金流](https://www.yyqyx.com/moneyflow)
  - [ETF 份额与资金流](https://www.yyqyx.com/etf-flow) · [指数估值分位](https://www.yyqyx.com/index-valuation) · [股指期货基差](https://www.yyqyx.com/futures-basis) · [期权 PCR](https://www.yyqyx.com/options-pcr)
  - [中国宏观经济（CPI / PPI / PMI / 社融 / M1M2）](https://www.yyqyx.com/macro) · [利率与中美利差](https://www.yyqyx.com/rates) · [金融计算器合集](https://www.yyqyx.com/tools)

---

## 覆盖的数据能力（210 端点 / 23 维度）

| 分类 | 包含数据维度 | 典型用途 |
|---|---|---|
| **A 股行情与技术面** | 股票列表、日/周/月 K 线、1 分钟线、复权因子、涨跌停价格、MACD/RSI/BOLL/KDJ 等技术指标 | 个股走势复盘、盘中分时分析、技术形态筛选 |
| **短线情绪与资金面** | 涨停池/炸板/连板天梯、龙虎榜与游资席位、个股与东财板块主力资金、筹码分布（CYQ）、两融余额、大宗交易 | 短线打板复盘、主线题材跟踪、筹码与资金共振 |
| **基本面与股东** | 三大财务报表、核心财务指标、业绩预告/快报、分红送转、股份回购、股权质押、港股通持股与机构调研 | 基本面排雷、高股息筛选、机构动向跟踪 |
| **ETF / 基金 / 可转债** | 全市场 ETF 日线与份额变动、场外基金净值、可转债行情/转股溢价/强赎条款 | ETF 资金申赎跟踪、可转债双低策略 |
| **期货 / 期权 / 黄金** | 国内商品与股指期货日线/主力合约/持仓/仓单、ETF 与指数期权日线及分钟线、上金所现货 | 期货跨期与基差分析、期权波动率与 PCR 监控 |
| **港股 / 美股 / 宏观** | 港美股日线与财报、中国 CPI/PPI/PMI/GDP/社融/M1M2/LPR/Shibor、美债收益率曲线与全球财经日历 | 跨市场对比、宏观周期与利率环境跟踪 |

完整 210 个端点参数与响应模型见 [`yyqdata/references/api-catalog.md`](yyqdata/references/api-catalog.md) 与 [`yyqdata/references/openapi.json`](yyqdata/references/openapi.json)。

---

## 从源码安装

同一份 `yyqdata` 技能只需安装一次。两个平台都使用本仓库的 `yyqdata/` 子目录。如果之前安装过旧仓 `yyqdata-stock-skill`，请按照[迁移说明](yyqdata/INSTALL-AGENT.md)更新。

仓库镜像 [GitHub](https://github.com/kouyusanpi/dabolang-stock-skill) · [Gitee](https://gitee.com/kouyusanpi/dabolang-stock-skill)

以首次安装到 Claude Code 为例，复制整个 `yyqdata` 目录。安装到 OpenClaw、Hermes、Codex 或 Cursor 时，按[安装指南](yyqdata/INSTALL-AGENT.md)替换目标目录。

```bash
git clone https://github.com/kouyusanpi/dabolang-stock-skill.git
# 两个来源任选一个，也可以执行下面这行
# git clone https://gitee.com/kouyusanpi/dabolang-stock-skill.git
cd dabolang-stock-skill
mkdir -p ~/.claude/skills
cp -R yyqdata/. ~/.claude/skills/yyqdata/
```

已有个人令牌时，可通过密钥管理器设置 `YYQDATA_TOKEN`。权限和续期可在[金融数据工作台](https://www.yyqyx.com/data-client/)查看。

## 试着问

- 列出贵州茅台最近 10 个交易日的收盘价和成交额，注明复权口径和单位。
- 对比沪深 300 和中证 500 的估值分位，写明统计区间。
- 整理上一个交易日的龙虎榜，列出机构席位净买入额最高的 10 只股票。

更多场景见 [25 个提问示例](examples/prompts.md)。缺少某项权限时，Agent 应标出未查询的部分。

## 文档

- [Skill 指令](yyqdata/SKILL.md)和[安装与更新](yyqdata/INSTALL-AGENT.md)
- [按数据维度查权限](yyqdata/references/data-catalog.md)和[常用调用示例](yyqdata/references/api-quick-reference.md)
- [接口参数与响应字段](yyqdata/references/api-full-spec.md)和 [OpenAPI 3.0.3 规范](yyqdata/references/openapi.json)

欢迎提交 Issue。请隐去令牌、个人信息和请求头。

## 许可

仓库中的 Skill、文档与示例采用 [MIT 许可](LICENSE)。数据访问及使用遵循服务方的授权范围。内容仅供学习与研究，不构成投资建议。
