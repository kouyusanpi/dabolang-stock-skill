# 大波浪数据 · A 股与港美股 AI Agent Skill

[大波浪数据官网](https://www.yyqyx.com/) · [金融数据工作台](https://www.yyqyx.com/data-client/) · [25 个提问示例](examples/prompts.md) · [接口目录](yyqdata/references/api-catalog.md)

> 贵州茅台最近 10 个交易日的成交额有什么变化？

在 Claude Code、OpenClaw、Cursor 或 Codex 中用中文提问，`yyqdata` 会先确认股票代码、交易日和可用权限，再查询行情，列出数据日期与来源。它使用 Markdown 和 REST API，无需运行 MCP 服务。

**v3.8.0** 收录 209 个数据查询接口和 1 个权限自查接口，涵盖 23 个数据维度。在线查询需要单独的 API 授权。个人套餐最多覆盖股票相关的 14 个维度，ETF、期货期权、宏观等属于内部权限。具体以 `whoami` 返回的 `scopes` 和 `allowedPaths` 为准。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Endpoints](https://img.shields.io/badge/OpenAPI_Endpoints-210-brightgreen.svg)](yyqdata/references/api-catalog.md)
[![Live Web](https://img.shields.io/badge/Web_Portal-yyqyx.com-orange.svg)](https://www.yyqyx.com/)

---

## 快速体验（无需写代码）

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
| **基本面与股东** | 三大财务报表、核心财务指标、业绩预告/快报、分红送转、股份回购、股权质押、北向/港股通持股与机构调研 | 基本面排雷、高股息筛选、机构动向跟踪 |
| **ETF / 基金 / 可转债** | 全市场 ETF 日线与份额变动、场外基金净值、可转债行情/转股溢价/强赎条款 | ETF 资金申赎跟踪、可转债双低策略 |
| **期货 / 期权 / 黄金** | 国内商品与股指期货日线/主力合约/持仓/仓单、ETF 与指数期权日线及分钟线、上金所现货 | 期货跨期与基差分析、期权波动率与 PCR 监控 |
| **港股 / 美股 / 宏观** | 港美股日线与财报、中国 CPI/PPI/PMI/GDP/社融/M1M2/LPR/Shibor、美债收益率曲线与全球财经日历 | 跨市场对比、宏观周期与利率环境跟踪 |

完整 210 个端点参数与响应模型见 [`yyqdata/references/api-catalog.md`](yyqdata/references/api-catalog.md) 与 [`yyqdata/references/openapi.json`](yyqdata/references/openapi.json)。

---

## 安装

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

在运行 Agent 的环境中设置服务方提供的可信 HTTPS 地址 `YYQDATA_API_BASE_URL`，通过密钥管理器注入 `YYQDATA_TOKEN`。也可按安装指南配置本地文件。请在[金融数据工作台](https://www.yyqyx.com/data-client/)核对接入信息。仓库不包含令牌，官网首页地址不能直接当作 API 地址。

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
