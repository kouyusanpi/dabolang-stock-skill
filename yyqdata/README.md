# yyqdata · 股票数据 Skill

[大波浪数据](https://www.yyqyx.com/) · [安装与配置](INSTALL-AGENT.md) · [金融数据工作台](https://www.yyqyx.com/data-client/)

在本目录执行 `python3 query.py --market` 可免 Key 查看今日 A 股涨停家数和东财一级行业资金。默认与[官网板块分时](https://www.yyqyx.com/sector-flow)同口径，收盘主力榜单列在 `sectors.close_main`。需要申万一级时执行 `python3 query.py --market --plate-type sw_l1`。详见[安装与口径](INSTALL-AGENT.md)。

以下 OpenAPI 默认连接 `https://www.yyqyx.com`。在本目录运行 `python3 query.py --apply-free` 可申请免费试用并查询最近五根日 K。查询最近 A 股日 K 时使用北京时间当日作为 `endDate`，脚本会自动补齐。下列示例供查询参数参考。按品类订阅并使用 Key 调用。股票、衍生品和实时分钟分别授权，部分数据提供免费额度或试用。`whoami` 中的 `scopes`、`allowedPaths` 和 `rateLimitPerMin` 用于核对调用范围、路径和限频。`products` 列出当前 Key 可使用的产品代码，可能包含试用或已有授权，不能据此推断购买记录。实际权益、有效期和剩余额度以[金融数据工作台](https://www.yyqyx.com/data-client/)和服务端校验为准。完整的 23 个数据维度见[权限索引](references/data-catalog.md)。

## 🟢 stock.basic — 股票基础信息（5 个示例）

> 把"茅台 / 600519 / GZMT"统一成 `tsCode`，是几乎所有研究流程的第一步。

### `POST /openapi/v1/stock/basic/search` — 模糊搜索 ⭐

```json
{ "nameOrCode": "茅台" }
→
[{ "tsCode": "600519.SH", "symbol": "600519", "name": "贵州茅台" }]
```

支持：纯数字代码 / 含交易所后缀 / 中文简称 / 中文全称 / 拼音首字母（GZMT）。

### `POST /openapi/v1/stock/basic/list` — 全市场股票列表

5000+ 只 `{tsCode, symbol, name}` 三元组。客户端缓存 24h，不要每次都拉。

### `POST /openapi/v1/stock/basic/detail` — 单只详情

```json
{ "tsCode": "600519.SH" }
→ { 名称 / 上市日 / 注册地 / 行业 / 交易所 / currType / 英文名 / 实控人 ... }
```

> tsCode 必须**精确**含后缀。只知道公司名 → 先调 `/search`。

### `POST /openapi/v1/stock/basic/classify` — 行业目录

返回申万一级 / 二级 / 三级行业树，用于"按行业筛选 / 同行业对比"。

### `POST /openapi/v1/stock/basic/classify/list` — 按分类拿成分股

```json
{ "id": "801080", "level": 1 }
```

---

## 🟢 stock.kline — K 线 + 价格层（6 个示例）

### `POST /openapi/v1/stock/kline/daily` — 日 / 周 / 月 K 线 ⭐⭐

最高频端点。**不复权**原始 OHLCV，配合 `/adj-factor` 做复权换算。

```json
{
  "tsCode": "600519.SH",
  "startDate": "20260101",
  "endDate": "20260430",
  "type": 11,            // 11 日 / 12 周 / 13 月
  "page": 1, "size": 100
}
→ List<{ tradeDate, time, open, high, low, close, preClose, chg, pctChg, vol, amount }>
```

> 日期升序返回；`time` 是毫秒时间戳，前端图表友好。

### `POST /openapi/v1/stock/kline/adj-factor` — 复权因子

```json
{ "tsCode": "600519.SH" }
→ List<{ tradeDate, adjFactor }>
```

**线性指标**（MA/EMA/BOLL/KTN）：`HFQ = BFQ × adj_factor`
**非线性指标**（MACD/KDJ/RSI）：必须用复权价**独立计算**，不能换算。
跨除权日比较股价**必须**用 adj_factor 修正，否则跌幅"虚假"。

### `POST /openapi/v1/stock/kline/limits` — 涨跌停价

```json
{ "tsCode": "600519.SH", "startDate": "20260301", "endDate": "20260430" }
→ List<{ tradeDate, preClose, upLimit, downLimit }>
```

ST 加挂 5%、北交所 30%、创业 / 科创板 20% 已按板块规则算好。判断"是否触及涨跌停"用此。

### `POST /openapi/v1/stock/kline/percentage-change` — 多周期涨跌幅

```json
{ "tsCode": "600519.SH", "orderBy": "pctChg1m", "direction": "desc", "page": 1, "size": 50 }
→ List<{ tsCode, name, tradeDate, close, pctChg(当日), pctChg3d, pctChg1w, pctChg2w, pctChg1m, pctChg1q, pctChg2q, pctChg1y + 各周期 closeXx }>
```

不传 `tsCode` = **全市场扫描**，按 `orderBy` 排序——"找最近一月涨幅最高的股票"一行搞定。

### `POST /openapi/v1/stock/kline/limit-up` — 连板筛选

```json
{ "tadeDays": 10, "limitUpNum": 3 }
→ List<tsCode>
```

近 N 个交易日内至少 M 个涨停板的股票。情绪交易 / 妖股追踪场景。

> 注意拼写：字段名 `tadeDays` 不是 `tradeDays`（历史遗留）。

### `POST /openapi/v1/stock/kline/graph-type` — K 线形态查找

按预定义形态（箱体震荡 / 突破 / 双底）找符合的股票。

```json
{ "tadeDays": 30, "type": 1, "lineType": "W_BOTTOM" }
```

---

## 更多数据维度

请查看[权限索引](references/data-catalog.md)，以实际授权为准。

## 🔗 链接

- [SKILL.md](SKILL.md) — agent 必读的核心指令集（高频端点编排）
- [references/api-catalog.md](references/api-catalog.md) — 210 接口清单（按 scope 列出查询和执行入口）
- [references/openapi.json](references/openapi.json) — OpenAPI 3.0.3 规范
- [INSTALL-AGENT.md](INSTALL-AGENT.md) — 给最终用户的 agent 安装指引
- [references/api-quick-reference.md](references/api-quick-reference.md) — 高频端点调用范式 + 实测坑
- [references/api-full-spec.md](references/api-full-spec.md) — 每个端点的请求参数 + 响应字段说明（从源码生成）
- [references/data-catalog.md](references/data-catalog.md) — 23 scope 数据维度索引（2026-06 重排版）
