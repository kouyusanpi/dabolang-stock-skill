# yyqdata OpenAPI v1 数据说明（自动生成）

> 生成于 2026-11-25 · 来源 `stock/controller/.../openapi/OpenApiV1*Controller.java + ScopeRegistry.java` · **210 个接口（含权限自查）**
> 本文由 `stock/skill/gen-api-docs.py` 从 Java 源码（控制器 Javadoc + Form/Model 字段注释）生成，**请勿手改**。
> 端点总表 / 套餐归属见 [api-catalog.md](./api-catalog.md)；调用范式与常见坑见 [api-quick-reference.md](./api-quick-reference.md)。

## 共享约定

**请求**：同一端点 GET / POST 皆可。GET 把字段拼在查询串；POST 用 `application/json` 传 JSON 对象。字段名严格 camelCase，snake_case 会被忽略（端点按默认值跑，常表现为返回空）。

**鉴权** 使用 `Authorization: Bearer <token>` 或 `X-Api-Key: <token>` 请求头。

**响应信封**（所有端点一致，下文各端点只列 `data` 的结构）：

| 字段 | 类型 | 说明 |
|---|---|---|
| `code` | 整数 | 业务状态码：仅 `0` 成功；其他失败，语义见 `msg` |
| `msg` | 字符串 | 成功通常为 `success`；失败为中文错误信息（参数缺失 / token 无效 / 403 无 scope / 429 限速 等） |
| `data` | 各端点不同 | 业务数据；失败时通常为 `null` |
| `traceId` | 字符串 | 服务端分配的全局唯一请求 ID，排障时提供 |

**分页**：form 继承 `OpenApiPageForm` 的端点接受 `page`（从 1 起，默认 1）+ `size`（默认 50，硬上限 100，超出静默截断到 100，<1 当 1）。下文每个端点都标了「分页 / 不分页」。

**时间字段**：请求只用 `tradeDate`（单日）/ `startDate` / `endDate`（区间），格式随端点粒度：日频 `YYYYMMDD`，月频 `YYYYMM`（部分端点自动截前 6 位），分钟频 `YYYY-MM-DD HH:mm:ss`；具体看各端点参数说明。响应里的 `annDate` / `endDate` / `quarter` 等只是返回字段，不要回填到请求。

**鉴权 / 限流失败**：HTTP 状态一律 **401**，看信封 `code`（业务参数错误则是 200 + 非 0 code）：

| code | 含义 |
|---|---|
| 200 | 缺少鉴权令牌 |
| 201 | token 不存在或不匹配 |
| 202 | token 已吊销 |
| 203 | token 已过期（免费档 15 天；到 https://www.yyqyx.com/ 续期） |
| 204 | 来源 IP 不在 token 的白名单 |
| 205 | 超过套餐每分钟频率限制（等下一分钟再调，别加大 size 硬撑） |
| 206 | token 缺少该端点所需 scope（升级套餐，不是没数据） |
| 208 | 路径不在 token 的 allowed_paths 白名单 |
| 209 | 端点已下线 / 维护中 |
| 210 | 端点未注册 |

**必填**列：✅ = 该字段的源码注释明确写了「必填」；空 = 可选（不传按注释里的默认行为）。

## 目录

- [`stock.basic`](#scope-stock-basic) — 股票/公司基础、交易日历、停复牌、IPO、管理层、调研、BSE 映射（🟢 free 起 · 6 端点）
- [`stock.kline`](#scope-stock-kline) — 日/周/月 K 线、复权因子、多周期涨跌幅、涨跌停、形态匹配、备用日线（🟢 free 起 · 8 端点）
- [`stock.indicator`](#scope-stock-indicator) — 技术指标 (MA/MACD/KDJ/RSI 等) + 估值 (PE/PB/换手/市值) + 短线因子 + 九转 + 指数因子宽表（🟢 free 起 · 11 端点）
- [`stock.index`](#scope-stock-index) — 指数 K 线、申万行业、指数估值、申万周月、权重、国际指数（🔵 plus 起 · 12 端点）
- [`stock.minute`](#scope-stock-minute) — 分钟 K 线（实时 + 历史）、分钟成交快照、盘前数据、指数分钟（🔵 plus 起 · 3 端点）
- [`stock.financial`](#scope-stock-financial) — 利润表 / 资产负债表 / 现金流 / 财务指标 / 分红 / 回购 / 质押（🔵 plus 起 · 12 端点）
- [`stock.research`](#scope-stock-research) — 券商研报 + 卖方评级 + 月度推荐（🔵 plus 起 · 3 端点）
- [`stock.shareholder`](#scope-stock-shareholder) — 股东持仓、机构持仓、流通股东、增减持、港股通持股（🔵 plus 起 · 9 端点）
- [`stock.plate`](#scope-stock-plate) — 板块/概念/行业分类（东财 DC / 申万 SW / 同花顺 THS / 通达信 TDX / 中信 CI / 开盘啦 KPL）+ 成分股 + 板块行情（🟣 pro 起 · 15 端点）
- [`stock.lhb`](#scope-stock-lhb) — 龙虎榜（上榜清单/单股详情）+ 机构席位 + 券商营业部 + 游资名录/明细 + 开盘啦榜单（🟣 pro 起 · 8 端点）
- [`stock.moneyflow`](#scope-stock-moneyflow) — 个股资金流（东财/Tushare 多口径）+ 板块资金流 + 板块连续净流入 + 北向/沪深港通资金（🟣 pro 起 · 7 端点）
- [`stock.sentiment`](#scope-stock-sentiment) — 热度榜/股吧排名/新闻情绪 + 筹码 cyq + 涨跌停连板天梯 + ST 警示 + 集合竞价 + 大宗交易 + 备用行情 + 放量突破（🟣 pro 起 · 15 端点）
- [`stock.hk`](#scope-stock-hk) — 港股基础 / 日线 / 复权 / 财务 / 指标 / AH 比价（🟡 max 起 · 10 端点）
- [`stock.us`](#scope-stock-us) — 美股基础 / 日线 / 复权 / 财务 / 指标（🟡 max 起 · 9 端点）
- [`stock.selection`](#scope-stock-selection) — ML 智能选股 / 价值选股 / 动量选股 / 回测摘要（内部）（🔒 ultra 起 · 6 端点）
- [`market`](#scope-market) — 宏观经济（CPI/PPI/PMI/GDP/M0M1M2/社融/Shibor/LPR）+ 政策档案 + 经济事件日历（🔒 ultra 起 · 11 端点）
- [`derivative`](#scope-derivative) — 期货 + 期权 + SGE 上海黄金（不含可转债，可转债在 bond）（🔒 ultra 起 · 19 端点）
- [`fund`](#scope-fund) — ETF + 公募基金（NAV / 持仓 / 规模 / 因子 / 分红 / 销售）（🔒 ultra 起 · 12 端点）
- [`bond`](#scope-bond) — 可转债 + 国债逆回购 + 国债收益率曲线 + 债券大宗（🔒 ultra 起 · 12 端点）
- [`forex`](#scope-forex) — 外汇基础 + 日线（🔒 ultra 起 · 2 端点）
- [`intl-macro`](#scope-intl-macro) — 国际宏观（US 利率、HK HIBOR、国际 LIBOR、民间利率 GZ/WZ）（🔒 ultra 起 · 9 端点）
- [`news`](#scope-news) — 实时新闻 / 资讯（news_list，按类型 / 关键字 / 时间筛选）（🔒 ultra 起 · 2 端点）
- [`tmt`](#scope-tmt) — TMT 票房 / 影视备案 / TW 电子（数据待补齐，暂不外卖）（🔒 ultra 起 · 8 端点）
- [（无需 scope · 任何有效 token）](#scope-none)（1）

<a id="scope-stock-basic"></a>

## `stock.basic` — 股票/公司基础、交易日历、停复牌、IPO、管理层、调研、BSE 映射

> 最低套餐：🟢 **free**（含更高档）· 6 个端点

<a id="ep-stock-basic-search"></a>

### `/openapi/v1/stock/basic/search` — 按代码 / 简称 / 拼音模糊搜索股票。

**方法** GET/POST · **scope** `stock.basic`（free 起） · **请求 form** `StockSearchForm`（不分页） · **响应 data** `List<StockSimpleModel>`

按代码 / 简称 / 拼音模糊搜索股票。返回 [{tsCode, symbol, name}]。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `nameOrCode` | 字符串 |  |  | 股票代码 / 简称 / 中文名 / 拼音首字母（任选其一）。<br>**示例**：<br>- `"600519"` —— 纯数字代码<br>- `"600519.SH"` —— 带交易所后缀的 ts_code<br>- `"茅台"` —— 中文简称<br>- `"贵州茅台"` —— 中文全称<br>- `"GZMT"` —— 拼音首字母<br>支持模糊匹配；多解时返回所有候选，由调用方自行二选一。 |

**响应 `data`**：数组，每个元素为 `StockSimpleModel` — 股票精简信息：仅 tsCode + symbol + name 三字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀）。<br>格式：`<symbol>.<exchange>`，例如：<br>- `"600519.SH"` —— 上交所主板<br>- `"000001.SZ"` —— 深交所主板<br>- `"300750.SZ"` —— 深交所创业板<br>- `"688981.SH"` —— 上交所科创板<br>- `"832149.BJ"` —— 北交所<br>**这是后续所有数据查询的主键**，几乎每个端点都需要它。 |
| `symbol` | 字符串 | 纯数字股票代码（无交易所后缀），例如 `"600519"` / `"000001"`。<br>主要用于显示；实际查询请用 `tsCode`。 |
| `name` | 字符串 | 股票中文名（一般是简称），例如 `"贵州茅台"` / `"中国平安"`。 |

<a id="ep-stock-basic-list"></a>

### `/openapi/v1/stock/basic/list` — 全市场股票精简列表（通常 5000+ 条；MCP 端会截断到 200）。

**方法** GET/POST · **scope** `stock.basic`（free 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<StockSimpleModel>`

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：数组，每个元素为 `StockSimpleModel` — 股票精简信息：仅 tsCode + symbol + name 三字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀）。<br>格式：`<symbol>.<exchange>`，例如：<br>- `"600519.SH"` —— 上交所主板<br>- `"000001.SZ"` —— 深交所主板<br>- `"300750.SZ"` —— 深交所创业板<br>- `"688981.SH"` —— 上交所科创板<br>- `"832149.BJ"` —— 北交所<br>**这是后续所有数据查询的主键**，几乎每个端点都需要它。 |
| `symbol` | 字符串 | 纯数字股票代码（无交易所后缀），例如 `"600519"` / `"000001"`。<br>主要用于显示；实际查询请用 `tsCode`。 |
| `name` | 字符串 | 股票中文名（一般是简称），例如 `"贵州茅台"` / `"中国平安"`。 |

<a id="ep-stock-basic-detail"></a>

### `/openapi/v1/stock/basic/detail` — 单只股票详情（公司简介级：名称、上市日、注册地、行业、交易所、currType）。

**方法** GET/POST · **scope** `stock.basic`（free 起） · **请求 form** `StockDetailForm`（不分页） · **响应 data** `StockBaseInfoModel`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀）。<br>格式：`<symbol>.<exchange>`，例如 `"600519.SH"` / `"000001.SZ"` / `"832149.BJ"`。<br>本端点要求**精确匹配**，不支持模糊查询。若只知道公司名，先调<br>`/openapi/v1/stock/basic/search` 拿到 tsCode。 |

**响应 `data`**：对象 `StockBaseInfoModel` — 股票公司基本信息（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"` / `"832149.BJ"`。 |
| `symbol` | 字符串 | 纯数字股票代码（不带交易所后缀），如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"` / `"中国平安"`。 |
| `area` | 字符串 | 注册地（省 / 直辖市），如 `"贵州"` / `"北京"` / `"广东"`。 |
| `industry` | 字符串 | 所属行业（口径同申万），如 `"白酒"` / `"保险"` / `"半导体"`。 |
| `cnSpell` | 字符串 | 公司名称拼音首字母，如贵州茅台 = `"GZMT"`。可用于按拼音搜索。 |
| `market` | 字符串 | 市场板块名：`"主板"` / `"创业板"` / `"科创板"` / `"北交所"`。 |
| `listDate` | 整数(int64) | 上市日期（Date 对象，JSON 序列化为时间戳）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `listDateStr` | 字符串 | 上市日期格式化字符串 `"YYYYMMDD"`（如 `"19990601"` = 1999 年 6 月 1 日）。<br>给前端展示用，比 `listDate` 更易读。 |
| `actName` | 字符串 | 实际控制人姓名 / 机构名（如 `"国资委"` / `"马化腾"`）。可能为空。 |
| `actEntType` | 字符串 | 实控人类型：`"G"`（国企）/ `"P"`（私企）/ `"F"`（外资）等。可能为空。 |
| `exchange` | 字符串 | 交易所代码：`"SSE"`（上交所）/ `"SZSE"`（深交所）/ `"BSE"`（北交所）。 |
| `currType` | 字符串 | 计价币种：`"CNY"`（人民币）/ `"HKD"`（港币）/ `"USD"`（美元）等。 |
| `listStatus` | 字符串 | 上市状态：`"L"`（在市）/ `"D"`（已退市）/ `"P"`（暂停上市）。 |
| `delistDate` | 整数(int64) | 退市日期（Date 对象）。在市股票为 null。 （JSON 为 Unix epoch 毫秒时间戳） |
| `delistDateStr` | 字符串 | 退市日期格式化字符串 `"YYYYMMDD"`。在市股票为 null。 |
| `isHs` | 字符串 | 是否沪深港通标的：`"H"`（沪股通）/ `"S"`（深股通）/ `"N"`（不是）。 |
| `enName` | 字符串 | 公司英文名（如有）。 |
| `fullName` | 字符串 | 公司中文全称，如 `"贵州茅台酒股份有限公司"`。 |

<a id="ep-stock-basic-classify"></a>

### `/openapi/v1/stock/basic/classify` — 行业 / 主题分类目录（一级 / 二级）。

**方法** GET/POST · **scope** `stock.basic`（free 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<StockClassifyModel>`

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：数组，每个元素为 `StockClassifyModel` — 申万行业分类项（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | 整数 | 行业分类 ID（申万口径）。<br>用作 `/classify/list` 端点的 `id` 入参。 |
| `name` | 字符串 | 行业分类中文名，如 `"信息技术"` / `"白酒"` / `"半导体"`。 |

<a id="ep-stock-basic-classify-list"></a>

### `/openapi/v1/stock/basic/classify/list` — 按分类拿成分股（id + level）。

**方法** GET/POST · **scope** `stock.basic`（free 起） · **请求 form** `StockClassifyForm`（不分页） · **响应 data** `List<StockSwClassifyNameModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `id` | 整数 |  |  | 父级分类 ID。<br>由 `/openapi/v1/stock/basic/classify` 端点返回的 `id` 字段提供。<br>例如申万一级分类"信息技术"的 id 可能是 `14`（实际数值随数据更新而变）。 |
| `level` | 整数 |  |  | 申万行业级别：`1` / `2` / `3`。<br>- `1` —— 一级行业（如"信息技术"，全市场约 31 个一级）<br>- `2` —— 二级行业（如"半导体"，全市场约 134 个二级）<br>- `3` —— 三级行业（如"集成电路制造"，全市场约 346 个三级） |

**响应 `data`**：数组，每个元素为 `StockSwClassifyNameModel` — 申万行业分类项（带申万代码，响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `classifyName` | 字符串 | 分类中文名（如行业名 / 概念名 / 地域名），例如 `"白酒"` / `"新能源汽车"` / `"广东"`。 |
| `stockCount` | 整数 | 该分类下的股票数量（成分股数）。 |
| `swCode` | 字符串 | 申万行业分类代码（官方编码）。<br>**示例**：<br>- `"801080"` —— 申万一级"电子"<br>- `"801081"` —— 申万二级"半导体"<br>- `"801120"` —— 申万一级"食品饮料"<br>用于跨数据源匹配申万体系的行情 / 估值数据（如 `/openapi/v1/stock/index/sw-industry-quo`）。 |

<a id="ep-stock-basic-bse-mapping"></a>

### `/openapi/v1/stock/basic/bse-mapping` — 北交所新旧代码对照（`bse_mapping`）。

**方法** GET/POST · **scope** `stock.basic`（free 起） · **请求 form** `BasicExtQueryForm`（分页） · **响应 data** `List<BseMappingModel>`

北交所新旧代码对照（`bse_mapping`）。可按 keyword 模糊匹配 name / oCode / nCode。

用途：精选层（老三板）转板北交所时的代码映射，跨时间口径对齐成交 / 财务 / 公告数据。
例如：8 字头老代码 → 9 字头北交所新代码。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `keyword` | 字符串 |  |  | 通用关键字（按表内最关键文本列模糊匹配，参类级注释）。 |
| `year` | 整数 |  |  | 年度（fund-sales-ratio / fund-sales-vol 用）。 |
| `startYear` | 整数 |  |  | 起始年度（fund-sales-ratio 区间）。 |
| `endYear` | 整数 |  |  | 结束年度（fund-sales-ratio 区间）。 |
| `quarter` | 字符串 |  |  | 季度（fund-sales-vol，如 "1"/"2"/"3"/"4" 或 "Q1"/...）。 |
| `startDate` | 字符串 |  |  | 起始日期 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期 `YYYYMMDD`。 |
| `country` | 字符串 |  |  | 国家代码（eco-cal）。 |
| `currency` | 字符串 |  |  | 货币代码（eco-cal，USD/EUR/CNY/...）。 |
| `ptype` | 字符串 |  |  | 政策类型（policy-npr）。 |
| `puborg` | 字符串 |  |  | 发布机构（policy-npr）。 |
| `exchange` | 字符串 |  |  | 交易所（futures-weekly-detail，DCE/CFFEX/CZCE/SHFE/INE）。 |
| `prd` | 字符串 |  |  | 期货品种代码（futures-weekly-detail，如 CU/RB/IF）。 |

**响应 `data`**：数组，每个元素为 `BseMappingModel` — 北交所新旧代码对照表（`bse_mapping`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | 字符串 | 股票名称 |
| `oCode` | 字符串 | 原代码（精选层 / 老三板） |
| `nCode` | 字符串 | 新代码（北交所） |
| `listDate` | 整数(int64) | 北交所上市日期 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="scope-stock-kline"></a>

## `stock.kline` — 日/周/月 K 线、复权因子、多周期涨跌幅、涨跌停、形态匹配、备用日线

> 最低套餐：🟢 **free**（含更高档）· 8 个端点

<a id="ep-stock-kline-daily"></a>

### `/openapi/v1/stock/kline/daily` — 日 / 周 / 月 K 线 —— 最常用的只读端点。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `StockCandlesDailyForm`（分页） · **响应 data** `List<StockCandlesDailyModel>`

日 / 周 / 月 K 线 —— 最常用的只读端点。
Scope: stock.kline（含 K 线、复权因子、多周期涨跌幅）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期（含），格式 `YYYYMMDD`（如 `"20260101"`）。<br>可空。不传时由 page/size 决定窗口（最近 N 个交易日往前）。 |
| `endDate` | 字符串 |  |  | 结束日期（含），格式 `YYYYMMDD`（如 `"20260430"`）。<br>可空。不传时取最新交易日。 |
| `type` | 整数 |  | `11（StockKLineType.DAY）` | K 线类型枚举值（来自 `com.common.enums.StockKLineType`）：<br>- `11` —— 日 K（默认）<br>- `12` —— 周 K<br>- `13` —— 月 K<br>带默认值 `11`（日 K）：调用方不传时按日 K 处理。<br>历史缺陷：此前无默认值，不传 type 时反序列化为 0，服务层查表 miss 静默返回空列表<br>且被 @Cacheable 缓存，调用方误判"无数据"。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |

**响应 `data`**：数组，每个元素为 `StockCandlesDailyModel` — 日 / 周 / 月 K 线（OHLCV）响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。 |
| `time` | 整数(int64) | Unix 毫秒时间戳（与 `tradeDate` 表示同一天，给前端画图方便）。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `preClose` | 数值(decimal) | 前收盘价（昨日收盘价，元）。用于计算涨跌幅。 |
| `chg` | 数值(decimal) | 涨跌额 = close - preClose（元）。 |
| `pctChg` | 数值(decimal) | 涨跌幅 = (close - preClose) / preClose × 100（百分比，如 `1.23` 表示 +1.23%）。 |
| `vol` | 数值(decimal) | 成交量（手）。1 手 = 100 股。 |
| `amount` | 数值(decimal) | 成交额（千元）。 |

<a id="ep-stock-kline-adj-factor"></a>

### `/openapi/v1/stock/kline/adj-factor` — 股票复权因子（adj_factor）。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `StockIndexKlineForm`（分页） · **响应 data** `List<StockAdjFactorModel>`

股票复权因子（adj_factor）。tsCode 必填。

用途：

- 线性指标（MA / EMA / BOLL / KTN 等）：HFQ = BFQ × adj_factor

- 非线性指标（MACD / KDJ / RSI 等）必须用复权价独立计算，不能换算

- 跨除权日比较股价时必须用复权因子修正，否则跌幅会"虚假"

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 股票：`"600519.SH"` / `"000001.SZ"`<br>- 指数：`"000300.SH"`（沪深 300）/ `"000016.SH"`（上证 50）<br>- 申万行业：`"801080"`（一级"电子"）/ `"801120"`（一级"食品饮料"） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260101"`）。可空，不传时用默认窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `StockAdjFactorModel` — 股票复权因子模型（对应 stock_adj_factor）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `tradeDate` | 字符串 | 交易日期 YYYYMMDD |
| `adjFactor` | 数值(decimal) | 复权因子（每股分红 / 拆股调整后的乘数） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `adj_factor` 的同名列。

<a id="ep-stock-kline-limits"></a>

### `/openapi/v1/stock/kline/limits` — 股票每日涨跌停价（stock_limits）。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `StockIndexKlineForm`（分页） · **响应 data** `List<StockLimitsModel>`

股票每日涨跌停价（stock_limits）。tsCode 必填；缺日期默认最近 60 天。

覆盖 ST 加挂 5%、北交所 30%、创业 / 科创板 20% 等不同板规则。量化策略需要判断"是否触及涨跌停"用此端点。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 股票：`"600519.SH"` / `"000001.SZ"`<br>- 指数：`"000300.SH"`（沪深 300）/ `"000016.SH"`（上证 50）<br>- 申万行业：`"801080"`（一级"电子"）/ `"801120"`（一级"食品饮料"） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260101"`）。可空，不传时用默认窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `StockLimitsModel` — 股票每日涨跌停价（stock_limits）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `tsCode` | 字符串 | TS股票代码 |
| `preClose` | 数值(decimal) | 前收 |
| `upLimit` | 数值(decimal) | 当日涨停价 |
| `downLimit` | 数值(decimal) | 当日跌停价 |

> 其中 2 个字段源码未写注释，说明补自 Tushare 接口 `stk_limit` 的同名列。

<a id="ep-stock-kline-percentage-change"></a>

### `/openapi/v1/stock/kline/percentage-change` — 多周期涨跌幅（stock_percentage_change）。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `StockPercentageChangeForm`（分页） · **响应 data** `List<StockPercentageChangeModel>`

多周期涨跌幅（stock_percentage_change）。1d / 3d / 1w / 2w / 1m / 1q / 2q / 1y。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。可空——空时配合 `orderBy` 全市场排序。 |
| `orderBy` | 字符串 |  |  | 排序字段。可选值：<br>- `"pctChg"` —— 当日涨跌幅<br>- `"pctChg3d"` —— 近 3 日涨跌幅<br>- `"pctChg1w"` —— 近 1 周涨跌幅<br>- `"pctChg2w"` —— 近 2 周<br>- `"pctChg1m"` —— 近 1 个月<br>- `"pctChg1q"` —— 近 1 个季度<br>- `"pctChg2q"` —— 近 2 个季度<br>- `"pctChg1y"` —— 近 1 年 |
| `direction` | 字符串 |  |  | 排序方向：`"asc"`（升序）/ `"desc"`（降序）。默认 `"desc"`。 |
| `exchange` | 字符串 |  |  | 交易所过滤：`"SH"`（上交所）/ `"SZ"`（深交所）/ `"BJ"`（北交所）。可空，空 = 全市场。 |

**响应 `data`**：数组，每个元素为 `StockPercentageChangeModel` — 多周期涨跌幅响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 整数(int64) | 截止交易日（区间右端点）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `pctChg` | 数值(decimal) | 当日涨跌幅（%），即 (close - preClose) / preClose × 100。 |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `pctChg3d` | 数值(decimal) | 近 3 个交易日涨跌幅（%）。 |
| `close3d` | 数值(decimal) | 3 个交易日前的收盘价（元，用于反推区间起点）。 |
| `pctChg1w` | 数值(decimal) | 近 1 周（5 个交易日）涨跌幅（%）。 |
| `close1w` | 数值(decimal) | 1 周前的收盘价（元）。 |
| `pctChg2w` | 数值(decimal) | 近 2 周（10 个交易日）涨跌幅（%）。 |
| `close2w` | 数值(decimal) | 2 周前的收盘价（元）。 |
| `pctChg1m` | 数值(decimal) | 近 1 个月（约 20 个交易日）涨跌幅（%）。 |
| `close1m` | 数值(decimal) | 1 个月前的收盘价（元）。 |
| `pctChg1q` | 数值(decimal) | 近 1 个季度（约 60 个交易日）涨跌幅（%）。 |
| `close1q` | 数值(decimal) | 1 个季度前的收盘价（元）。 |
| `pctChg2q` | 数值(decimal) | 近 2 个季度（约 120 个交易日）涨跌幅（%）。 |
| `close2q` | 数值(decimal) | 2 个季度前的收盘价（元）。 |
| `pctChg1y` | 数值(decimal) | 近 1 年（约 240 个交易日）涨跌幅（%）。 |
| `close1y` | 数值(decimal) | 1 年前的收盘价（元）。 |

<a id="ep-stock-kline-limit-up"></a>

### `/openapi/v1/stock/kline/limit-up` — 涨停股票筛选（按近 N 个交易日内连板数）。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `StockCandlesDailyLimitUpForm`（不分页） · **响应 data** `List<String>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tadeDays` | 整数 |  |  | 回看 N 个交易日。例如 `5` = 近 5 个交易日内的连板情况。<br>⚠ 字段名拼写为 `tadeDays`（历史遗留，正确应为 `tradeDays`），保持兼容不改名。 |
| `limitUpNum` | 整数 |  |  | 至少 M 个涨停板。例如 `limitUpNum=2` 表示"最少 2 板"，包括 2 / 3 / 4 / 5 板及以上。 |
| `type` | 整数 |  |  | K 线形态枚举（来自 `com.common.enums.StockKLineGraphType`）。<br>仅 `/graph-type` 端点使用。常见值：<br>- W 底 / M 顶<br>- 头肩顶 / 头肩底<br>- 箱体震荡<br>具体枚举映射请参考后端 `StockKLineGraphType`。 |
| `lineType` | 整数 |  |  | K 线周期（来自 `com.common.enums.StockKLineType`）：`11`=日 / `12`=周 / `13`=月。<br>仅 `/graph-type` 端点使用。 |

**响应 `data`**：`List<String>`（字符串数组）

<a id="ep-stock-kline-graph-type"></a>

### `/openapi/v1/stock/kline/graph-type` — 按 K 线形态查找股票（箱体震荡 / 突破等）。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `StockCandlesDailyLimitUpForm`（不分页） · **响应 data** `List<StockKLineTypeInfoModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tadeDays` | 整数 |  |  | 回看 N 个交易日。例如 `5` = 近 5 个交易日内的连板情况。<br>⚠ 字段名拼写为 `tadeDays`（历史遗留，正确应为 `tradeDays`），保持兼容不改名。 |
| `limitUpNum` | 整数 |  |  | 至少 M 个涨停板。例如 `limitUpNum=2` 表示"最少 2 板"，包括 2 / 3 / 4 / 5 板及以上。 |
| `type` | 整数 |  |  | K 线形态枚举（来自 `com.common.enums.StockKLineGraphType`）。<br>仅 `/graph-type` 端点使用。常见值：<br>- W 底 / M 顶<br>- 头肩顶 / 头肩底<br>- 箱体震荡<br>具体枚举映射请参考后端 `StockKLineGraphType`。 |
| `lineType` | 整数 |  |  | K 线周期（来自 `com.common.enums.StockKLineType`）：`11`=日 / `12`=周 / `13`=月。<br>仅 `/graph-type` 端点使用。 |

**响应 `data`**：数组，每个元素为 `StockKLineTypeInfoModel` — K 线形态识别响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 命中此形态的股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `kLineType` | 整数 | K 线周期（`com.common.enums.StockKLineType`）：`11`=日 / `12`=周 / `13`=月。 |
| `data` | 数组<Map> | 形态特征点序列，每项是一个 key-value map，键随形态类型不同而异。<br>例如 W 底形态可能含：<br>- `"leftBottom"` —— 左底点（含 tradeDate / price）<br>- `"rightBottom"` —— 右底点<br>- `"neckline"` —— 颈线价<br>- `"confidence"` —— 置信度评分（0~1）<br>- `"breakout"` —— 突破点（如已突破颈线）<br>调用方按形态类型解析具体字段。 |

<a id="ep-stock-kline-weekly-monthly"></a>

### `/openapi/v1/stock/kline/weekly-monthly` — 股票周/月线一体（`stk_weekly_monthly`）—— 不复权。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<WeeklyMonthlyModel>`

股票周/月线一体（`stk_weekly_monthly`）—— 不复权。tsCode 必填。

区别于站内 weekly / monthly 单独表：此表把周线和月线放在一张表里，按 `freq` 区分
（freq=week/month），适合一次性拉取做长周期对齐。不复权（BFQ）— 跨除权日比较需结合 adj-factor。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `WeeklyMonthlyModel` — 股票周/月线一体表（`stk_weekly_monthly`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日（周线 = 周内最后一个交易日；月线 = 月内最后一个交易日） （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 股票 TS 代码 |
| `endDate` | 整数(int64) | 周期末日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `freq` | 字符串 | 频率：week / month |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `preClose` | 数值(decimal) | 前收盘价 |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（千元） |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChg` | 数值(decimal) | 涨跌幅（%） |

<a id="ep-stock-kline-week-month-adj"></a>

### `/openapi/v1/stock/kline/week-month-adj` — 股票周/月线复权一体（`stk_week_month_adj`）—— 同时含 BFQ / QFQ / HFQ 三套 OHLC。

**方法** GET/POST · **scope** `stock.kline`（free 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<WeekMonthAdjModel>`

股票周/月线复权一体（`stk_week_month_adj`）—— 同时含 BFQ / QFQ / HFQ 三套 OHLC。tsCode 必填。

这是替代 weekly-monthly + adj-factor 自行换算的"开箱即用"长周期复权 K，
适合直接画长周期复权 K 线、做中长期回测。freq=week/month。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `WeekMonthAdjModel` — 股票周/月线复权表（`stk_week_month_adj`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 股票 TS 代码 |
| `endDate` | 整数(int64) | 周期末日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `freq` | 字符串 | 频率：week / month |
| `open` | 数值(decimal) | (周/月)开盘价 |
| `high` | 数值(decimal) | (周/月)最高价 |
| `low` | 数值(decimal) | (周/月)最低价 |
| `close` | 数值(decimal) | (周/月)收盘价 |
| `preClose` | 数值(decimal) | 前收盘价 |
| `openQfq` | 数值(decimal) | 前复权(周/月)开盘价 |
| `highQfq` | 数值(decimal) | 前复权(周/月)最高价 |
| `lowQfq` | 数值(decimal) | 前复权(周/月)最低价 |
| `closeQfq` | 数值(decimal) | 前复权(周/月)收盘价 |
| `openHfq` | 数值(decimal) | 后复权(周/月)开盘价 |
| `highHfq` | 数值(decimal) | 后复权(周/月)最高价 |
| `lowHfq` | 数值(decimal) | 后复权(周/月)最低价 |
| `closeHfq` | 数值(decimal) | 后复权(周/月)收盘价 |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（千元） |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChg` | 数值(decimal) | 涨跌幅（%） |

> 其中 12 个字段源码未写注释，说明补自 Tushare 接口 `stk_week_month_adj` 的同名列。

<a id="scope-stock-indicator"></a>

## `stock.indicator` — 技术指标 (MA/MACD/KDJ/RSI 等) + 估值 (PE/PB/换手/市值) + 短线因子 + 九转 + 指数因子宽表

> 最低套餐：🟢 **free**（含更高档）· 11 个端点

<a id="ep-stock-indicator-latest"></a>

### `/openapi/v1/stock/indicator/latest` — 批量获取最新估值指标快照（PE / PB / 换手 / 市值 / ROE 等）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTsCodeForm`（不分页） · **响应 data** `List<StockIndicatorModel>`

批量获取最新估值指标快照（PE / PB / 换手 / 市值 / ROE 等）。
Scope: stock.indicator（技术指标 + 估值；详见 OpenApiV1StockIndicatorController 的历史时间序列端点）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tsCodes` | 数组<字符串> |  |  | 股票代码列表（带交易所后缀）。<br>**示例**：<br>```<br>["600519.SH", "000858.SZ", "300750.SZ"]<br>```<br>建议单次 ≤ 50 个；超出可能被截断。同一只票多次出现会被去重。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。<br>可选；不传时取数据库里最新交易日。多数批量查询接口默认就是最新一日，<br>只在用户明确说"看 X 月 Y 日"时才需要传。 |

**响应 `data`**：数组，每个元素为 `StockIndicatorModel` — 估值与市场指标快照（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `symbol` | 字符串 | 纯数字股票代码，如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `tradeDate` | 整数(int64) | 数据所属交易日。 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `turnoverRate` | 数值(decimal) | 换手率（%）= 当日成交量 / 流通股本 × 100。 |
| `turnoverRateF` | 数值(decimal) | 自由流通换手率（%）= 当日成交量 / 自由流通股本 × 100。一般比 `turnoverRate` 更高。 |
| `volumeRatio` | 数值(decimal) | 量比 = 当日成交量 / 近 5 日平均成交量。`> 1` 表示放量，`> 2` 显著放量。 |
| `pe` | 数值(decimal) | 静态市盈率：股价 / 上一年度 EPS。 |
| `peTtm` | 数值(decimal) | 滚动市盈率：股价 / 最近 4 个季度 EPS（最常用）。 |
| `pb` | 数值(decimal) | 市净率：股价 / 每股净资产。 |
| `ps` | 数值(decimal) | 静态市销率：股价 / 上一年度 EPS_revenue。 |
| `psTtm` | 数值(decimal) | 滚动市销率：股价 / 最近 4 个季度营收（更平滑）。 |
| `dvRatio` | 数值(decimal) | 静态股息率（%）= 上一年度每股分红 / 股价 × 100。 |
| `dvTtm` | 数值(decimal) | 滚动股息率（%）= 最近 4 个季度每股分红 / 股价 × 100。 |
| `totalShare` | 数值(decimal) | 总股本（万股）。 |
| `floatShare` | 数值(decimal) | 流通股本（万股）。 |
| `freeShare` | 数值(decimal) | 自由流通股本（万股）。剔除限售 / 高管 / 国资等长期不流通部分。 |
| `totalMv` | 数值(decimal) | 总市值（万元）= 总股本 × 当日收盘价。 |
| `circMv` | 数值(decimal) | 流通市值（万元）= 流通股本 × 当日收盘价。 |
| `limitStatus` | 整数 | 涨跌停状态。<br>- `0` —— 普通<br>- `1` —— 涨停<br>- `2` —— 跌停<br>- `3` —— 一字涨停（开盘即涨停）<br>- `4` —— 一字跌停<br>具体编码以后端 `com.common.enums.LimitStatus` 为准。 |
| `roe` | 数值(decimal) | 净资产收益率（%，最近一期）。`> 15%` 普遍认为是优秀。 |
| `chg` | 数值(decimal) | 涨跌额（元）= close - preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅（%）。 |
| `roeDate` | 整数(int64) | ROE 数据所属报告期日（季末日期，如 `2026-03-31`）。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-indicator-ma-channel"></a>

### `/openapi/v1/stock/indicator/ma-channel` — MA / EMA / BOLL / BBI / KTN / TAQ / EXPMA 均线与通道指标。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTechIndicatorForm`（分页） · **响应 data** `List<StockTechMaChannelModel>`

MA / EMA / BOLL / BBI / KTN / TAQ / EXPMA 均线与通道指标。

tsCode: 股票代码（必填，带交易所后缀如 600519.SH）
            startDate: 起始日期 YYYYMMDD（可空，默认最近 60 天）
            endDate:   结束日期 YYYYMMDD
            adjType:   bfq / hfq / qfq（默认 bfq）
            page / size: 默认 1 / 20

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260301"`）。可空。<br>不传时取最近 60 个交易日（约 3 个月）窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>不传时取最新交易日。 |
| `adjType` | 字符串 |  | `ADJ_BFQ` | 复权类型：`"bfq"`（不复权，默认）/ `"hfq"`（后复权）/ `"qfq"`（前复权）。<br>**怎么选**：<br>- 看图 / 看趋势 → `"bfq"` 或 `"qfq"`<br>- 量化策略 / 跨除权日比较 → `"hfq"`（基准固定，最稳）<br>仅 `ma-channel` / `oscillator` / `trend-volume` 三个端点生效，其余端点忽略此字段。 |

**响应 `data`**：数组，每个元素为 `StockTechMaChannelModel` — 均线与通道指标模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `ma5` | 数值(decimal) | MA5：5 日简单移动平均（短期支撑 / 阻力）。 |
| `ma10` | 数值(decimal) | MA10：10 日简单移动平均。 |
| `ma20` | 数值(decimal) | MA20：20 日简单移动平均（月线，趋势分水岭）。 |
| `ma30` | 数值(decimal) | MA30：30 日简单移动平均。 |
| `ma60` | 数值(decimal) | MA60：60 日简单移动平均（季线，中期趋势）。 |
| `ma90` | 数值(decimal) | MA90：90 日简单移动平均。 |
| `ma250` | 数值(decimal) | MA250：250 日简单移动平均（年线，长期趋势）。 |
| `ema5` | 数值(decimal) | EMA5：5 日指数移动平均（对近期价格更敏感）。 |
| `ema10` | 数值(decimal) | EMA10：10 日指数移动平均。 |
| `ema20` | 数值(decimal) | EMA20：20 日指数移动平均。 |
| `ema30` | 数值(decimal) | EMA30：30 日指数移动平均。 |
| `ema60` | 数值(decimal) | EMA60：60 日指数移动平均。 |
| `ema90` | 数值(decimal) | EMA90：90 日指数移动平均。 |
| `ema250` | 数值(decimal) | EMA250：250 日指数移动平均。 |
| `bollUpper` | 数值(decimal) | 布林线上轨 = MA20 + 2 × StdDev20（突破上轨可能超买）。 |
| `bollMid` | 数值(decimal) | 布林线中轨 = MA20。 |
| `bollLower` | 数值(decimal) | 布林线下轨 = MA20 − 2 × StdDev20（跌破下轨可能超卖）。 |
| `bbi` | 数值(decimal) | BBI：多空指标 = (MA3 + MA6 + MA12 + MA24) / 4，用于判断多空力量平衡。 |
| `ktnUpper` | 数值(decimal) | 肯特纳通道上轨 = EMA20 + 2 × ATR。 |
| `ktnMid` | 数值(decimal) | 肯特纳通道中轨 = EMA20。 |
| `ktnDown` | 数值(decimal) | 肯特纳通道下轨 = EMA20 − 2 × ATR。 |
| `taqUp` | 数值(decimal) | 唐安奇通道上轨 = 近 N 日最高价（突破即买入信号）。 |
| `taqMid` | 数值(decimal) | 唐安奇通道中轨 = (taqUp + taqDown) / 2。 |
| `taqDown` | 数值(decimal) | 唐安奇通道下轨 = 近 N 日最低价。 |
| `expma12` | 数值(decimal) | EXPMA12：12 日指数平均。 |
| `expma50` | 数值(decimal) | EXPMA50：50 日指数平均。 |

<a id="ep-stock-indicator-oscillator"></a>

### `/openapi/v1/stock/indicator/oscillator` — MACD / KDJ / RSI / BIAS / DMI / CCI / WR / BRAR / CR 振荡与情绪指标。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTechIndicatorForm`（分页） · **响应 data** `List<StockTechOscillatorModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260301"`）。可空。<br>不传时取最近 60 个交易日（约 3 个月）窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>不传时取最新交易日。 |
| `adjType` | 字符串 |  | `ADJ_BFQ` | 复权类型：`"bfq"`（不复权，默认）/ `"hfq"`（后复权）/ `"qfq"`（前复权）。<br>**怎么选**：<br>- 看图 / 看趋势 → `"bfq"` 或 `"qfq"`<br>- 量化策略 / 跨除权日比较 → `"hfq"`（基准固定，最稳）<br>仅 `ma-channel` / `oscillator` / `trend-volume` 三个端点生效，其余端点忽略此字段。 |

**响应 `data`**：数组，每个元素为 `StockTechOscillatorModel` — 振荡与情绪指标模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `macd` | 数值(decimal) | MACD 柱状值（DIF − DEA）。`> 0` 多头，`< 0` 空头。 |
| `macdDif` | 数值(decimal) | MACD DIF（快线）= EMA12 − EMA26。 |
| `macdDea` | 数值(decimal) | MACD DEA（慢线）= DIF 的 9 日 EMA。DIF 上穿 DEA = 金叉。 |
| `kdjK` | 数值(decimal) | KDJ K 值（[0,100]）。`> 80` 超买，`< 20` 超卖。 |
| `kdjD` | 数值(decimal) | KDJ D 值（K 的平滑均线）。 |
| `kdjJ` | 数值(decimal) | KDJ J 值 = 3K − 2D（更敏感，可超出 [0,100]）。 |
| `rsi6` | 数值(decimal) | RSI 6 日（短期，[0,100]）。`> 80` 超买，`< 20` 超卖。 |
| `rsi12` | 数值(decimal) | RSI 12 日。 |
| `rsi24` | 数值(decimal) | RSI 24 日（长期）。 |
| `bias1` | 数值(decimal) | BIAS1：6 日乖离率（%）= (close − MA6) / MA6 × 100。 |
| `bias2` | 数值(decimal) | BIAS2：12 日乖离率。 |
| `bias3` | 数值(decimal) | BIAS3：24 日乖离率。 |
| `dmiPdi` | 数值(decimal) | DMI +DI：上升动向指标。+DI 上穿 −DI 看多。 |
| `dmiMdi` | 数值(decimal) | DMI −DI：下降动向指标。 |
| `dmiAdx` | 数值(decimal) | DMI ADX：平均趋向。`> 25` 趋势明显。 |
| `dmiAdxr` | 数值(decimal) | DMI ADXR：平均趋向评估。 |
| `cci` | 数值(decimal) | CCI：顺势指标。`> +100` 超买，`< −100` 超卖。 |
| `wr` | 数值(decimal) | WR：威廉指标（[0,100]，反向）。`< 20` 超买，`> 80` 超卖。 |
| `wr1` | 数值(decimal) | WR1：威廉指标（更长周期）。 |
| `brarAr` | 数值(decimal) | BRAR AR：人气指标。`> 150` 强势。 |
| `brarBr` | 数值(decimal) | BRAR BR：意愿指标。AR / BR 同向上升 = 多方占优。 |
| `cr` | 数值(decimal) | CR：价格动量指标。`> 200` 高位，`< 50` 低位。 |
| `upDays` | 整数 | 当前已连续上涨 N 天。 |
| `downDays` | 整数 | 当前已连续下跌 N 天。 |
| `lowDays` | 整数 | 距离最近创新低 N 天（`0` 表示当日就是最新低点）。 |
| `topDays` | 整数 | 距离最近创新高 N 天。 |

<a id="ep-stock-indicator-trend-volume"></a>

### `/openapi/v1/stock/indicator/trend-volume` — ATR / OBV / ASI / TRIX / VR / PSY / MTM / ROC / EMV / DFMA / DPO / MASS / MFI / XSII 趋势、量…

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTechIndicatorForm`（分页） · **响应 data** `List<StockTechTrendVolumeModel>`

ATR / OBV / ASI / TRIX / VR / PSY / MTM / ROC / EMV / DFMA / DPO / MASS / MFI / XSII
趋势、量能与动量指标。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260301"`）。可空。<br>不传时取最近 60 个交易日（约 3 个月）窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>不传时取最新交易日。 |
| `adjType` | 字符串 |  | `ADJ_BFQ` | 复权类型：`"bfq"`（不复权，默认）/ `"hfq"`（后复权）/ `"qfq"`（前复权）。<br>**怎么选**：<br>- 看图 / 看趋势 → `"bfq"` 或 `"qfq"`<br>- 量化策略 / 跨除权日比较 → `"hfq"`（基准固定，最稳）<br>仅 `ma-channel` / `oscillator` / `trend-volume` 三个端点生效，其余端点忽略此字段。 |

**响应 `data`**：数组，每个元素为 `StockTechTrendVolumeModel` — 趋势、量能与动量指标模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `atr` | 数值(decimal) | ATR：真实波动幅度（绝对波动量）。`ATR / close` 越大波动越大。 |
| `obv` | 数值(decimal) | OBV：能量潮（累计净买卖量）。OBV 创新高 + 价格未创新高 = 多头确认。 |
| `asi` | 数值(decimal) | ASI：振动升降指标。趋势确认。 |
| `asit` | 数值(decimal) | ASIT：ASI 累计值。 |
| `trix` | 数值(decimal) | TRIX：三重指数平滑（消除噪音的趋势）。 |
| `trma` | 数值(decimal) | TRMA：TRIX 的均线（信号线）。TRIX 上穿 TRMA = 买入。 |
| `vr` | 数值(decimal) | VR：容量比率。`> 250` 高位需谨慎，`< 70` 低位可关注。 |
| `psy` | 数值(decimal) | PSY：心理线（[0,100]）。`> 75` 超买，`< 25` 超卖。 |
| `psyMa` | 数值(decimal) | PSY 的均线（平滑信号）。 |
| `mtm` | 数值(decimal) | MTM：动量指标 = close − close[N]。 |
| `mtmMa` | 数值(decimal) | MTM 的均线。 |
| `roc` | 数值(decimal) | ROC：变动率（%）= (close − close[N]) / close[N] × 100。 |
| `maRoc` | 数值(decimal) | ROC 的均线。 |
| `emv` | 数值(decimal) | EMV：简易波动指标。判断量价配合，`> 0` 量价齐升。 |
| `maemv` | 数值(decimal) | EMV 的均线。 |
| `dfmaDif` | 数值(decimal) | DFMA DIF：平行线差。 |
| `dfmaDifma` | 数值(decimal) | DFMA DIFMA：DIF 的均线。 |
| `dpo` | 数值(decimal) | DPO：区间震荡指标（剔除趋势看震荡）。 |
| `madpo` | 数值(decimal) | DPO 的均线。 |
| `mass` | 数值(decimal) | MASS：梅斯线（看反转，`> 27` 即将反转）。 |
| `maMass` | 数值(decimal) | MASS 的均线。 |
| `mfi` | 数值(decimal) | MFI：资金流量指标（带量的 RSI，[0,100]）。`> 80` 超买，`< 20` 超卖。 |
| `xsiiTd1` | 数值(decimal) | XSII TD1：薛斯通道 II 第 1 线（强阻力位）。 |
| `xsiiTd2` | 数值(decimal) | XSII TD2：第 2 线（弱阻力位）。 |
| `xsiiTd3` | 数值(decimal) | XSII TD3：第 3 线（弱支撑位）。 |
| `xsiiTd4` | 数值(decimal) | XSII TD4：第 4 线（强支撑位）。 |

<a id="ep-stock-indicator-short-term"></a>

### `/openapi/v1/stock/indicator/short-term` — 19 个短线量化因子（动量、波动、量能、位置、情绪、盘中）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTechIndicatorForm`（分页） · **响应 data** `List<StockShortTermTechModel>`

19 个短线量化因子（动量、波动、量能、位置、情绪、盘中）。
不需要 adjType。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260301"`）。可空。<br>不传时取最近 60 个交易日（约 3 个月）窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>不传时取最新交易日。 |
| `adjType` | 字符串 |  | `ADJ_BFQ` | 复权类型：`"bfq"`（不复权，默认）/ `"hfq"`（后复权）/ `"qfq"`（前复权）。<br>**怎么选**：<br>- 看图 / 看趋势 → `"bfq"` 或 `"qfq"`<br>- 量化策略 / 跨除权日比较 → `"hfq"`（基准固定，最稳）<br>仅 `ma-channel` / `oscillator` / `trend-volume` 三个端点生效，其余端点忽略此字段。 |

**响应 `data`**：数组，每个元素为 `StockShortTermTechModel` — 短线技术因子模型（19 个量化因子）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀）。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `momentum5` | 数值(decimal) | 5 日动量（涨跌幅 %）。 |
| `momentum10` | 数值(decimal) | 10 日动量。 |
| `rateOfChange` | 数值(decimal) | 当日变动率（%）。 |
| `volatility10` | 数值(decimal) | 10 日波动率（标准差）。 |
| `volatility20` | 数值(decimal) | 20 日波动率。 |
| `historicalVol` | 数值(decimal) | 年化历史波动率（%）。 |
| `volumeMa5` | 数值(decimal) | 5 日成交量均量。 |
| `volumeMa20` | 数值(decimal) | 20 日成交量均量。 |
| `volumeBias` | 数值(decimal) | 量能乖离率：当日量 / 均量 − 1。`> 1` 显著放量。 |
| `accumulation` | 数值(decimal) | 累积分布（OBV 类）。 |
| `position20` | 数值(decimal) | 20 日价格位置：(close − low20) / (high20 − low20) × 100，[0,100]。`> 80` 高位。 |
| `position60` | 数值(decimal) | 60 日价格位置。 |
| `resistanceLevel` | 数值(decimal) | 阻力位估值（元）：基于近期高点测算。 |
| `supportLevel` | 数值(decimal) | 支撑位估值（元）：基于近期低点测算。 |
| `marketHeat` | 数值(decimal) | 市场热度评分（[0,100]）：综合换手 / 量比 / 涨幅。 |
| `attentionScore` | 数值(decimal) | 关注度评分（[0,100]）：股吧 / 新闻提及频次。 |
| `sentimentIndex` | 数值(decimal) | 情绪指数（[-100,100]）：负向 = 恐慌，正向 = 贪婪。 |
| `intradayAmplitude` | 数值(decimal) | 日内振幅（%）= (high − low) / preClose × 100。 |
| `morningStrength` | 数值(decimal) | 早盘强度（[0,100]）：开盘前 30 分钟表现。 |
| `afternoonTrend` | 数值(decimal) | 尾盘趋势（[-100,100]）：尾盘 30 分钟买卖压力。 |

<a id="ep-stock-indicator-valuation-history"></a>

### `/openapi/v1/stock/indicator/valuation/history` — 估值指标历史时间序列（PE / PB / 换手率 / 市值 等）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTechIndicatorForm`（分页） · **响应 data** `List<StockIndicatorModel>`

估值指标历史时间序列（PE / PB / 换手率 / 市值 等）。
与 `/openapi/v1/stock/indicator/latest` 区别：latest 只返回最新交易日，
此端点返回历史区间。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260301"`）。可空。<br>不传时取最近 60 个交易日（约 3 个月）窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>不传时取最新交易日。 |
| `adjType` | 字符串 |  | `ADJ_BFQ` | 复权类型：`"bfq"`（不复权，默认）/ `"hfq"`（后复权）/ `"qfq"`（前复权）。<br>**怎么选**：<br>- 看图 / 看趋势 → `"bfq"` 或 `"qfq"`<br>- 量化策略 / 跨除权日比较 → `"hfq"`（基准固定，最稳）<br>仅 `ma-channel` / `oscillator` / `trend-volume` 三个端点生效，其余端点忽略此字段。 |

**响应 `data`**：数组，每个元素为 `StockIndicatorModel` — 估值与市场指标快照（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `symbol` | 字符串 | 纯数字股票代码，如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `tradeDate` | 整数(int64) | 数据所属交易日。 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `turnoverRate` | 数值(decimal) | 换手率（%）= 当日成交量 / 流通股本 × 100。 |
| `turnoverRateF` | 数值(decimal) | 自由流通换手率（%）= 当日成交量 / 自由流通股本 × 100。一般比 `turnoverRate` 更高。 |
| `volumeRatio` | 数值(decimal) | 量比 = 当日成交量 / 近 5 日平均成交量。`> 1` 表示放量，`> 2` 显著放量。 |
| `pe` | 数值(decimal) | 静态市盈率：股价 / 上一年度 EPS。 |
| `peTtm` | 数值(decimal) | 滚动市盈率：股价 / 最近 4 个季度 EPS（最常用）。 |
| `pb` | 数值(decimal) | 市净率：股价 / 每股净资产。 |
| `ps` | 数值(decimal) | 静态市销率：股价 / 上一年度 EPS_revenue。 |
| `psTtm` | 数值(decimal) | 滚动市销率：股价 / 最近 4 个季度营收（更平滑）。 |
| `dvRatio` | 数值(decimal) | 静态股息率（%）= 上一年度每股分红 / 股价 × 100。 |
| `dvTtm` | 数值(decimal) | 滚动股息率（%）= 最近 4 个季度每股分红 / 股价 × 100。 |
| `totalShare` | 数值(decimal) | 总股本（万股）。 |
| `floatShare` | 数值(decimal) | 流通股本（万股）。 |
| `freeShare` | 数值(decimal) | 自由流通股本（万股）。剔除限售 / 高管 / 国资等长期不流通部分。 |
| `totalMv` | 数值(decimal) | 总市值（万元）= 总股本 × 当日收盘价。 |
| `circMv` | 数值(decimal) | 流通市值（万元）= 流通股本 × 当日收盘价。 |
| `limitStatus` | 整数 | 涨跌停状态。<br>- `0` —— 普通<br>- `1` —— 涨停<br>- `2` —— 跌停<br>- `3` —— 一字涨停（开盘即涨停）<br>- `4` —— 一字跌停<br>具体编码以后端 `com.common.enums.LimitStatus` 为准。 |
| `roe` | 数值(decimal) | 净资产收益率（%，最近一期）。`> 15%` 普遍认为是优秀。 |
| `chg` | 数值(decimal) | 涨跌额（元）= close - preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅（%）。 |
| `roeDate` | 整数(int64) | ROE 数据所属报告期日（季末日期，如 `2026-03-31`）。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-indicator-nine-turn"></a>

### `/openapi/v1/stock/indicator/nine-turn` — DeMark 九转序列信号（识别趋势衰竭与反转点）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTechIndicatorForm`（分页） · **响应 data** `List<StockNineTurnModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260301"`）。可空。<br>不传时取最近 60 个交易日（约 3 个月）窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>不传时取最新交易日。 |
| `adjType` | 字符串 |  | `ADJ_BFQ` | 复权类型：`"bfq"`（不复权，默认）/ `"hfq"`（后复权）/ `"qfq"`（前复权）。<br>**怎么选**：<br>- 看图 / 看趋势 → `"bfq"` 或 `"qfq"`<br>- 量化策略 / 跨除权日比较 → `"hfq"`（基准固定，最稳）<br>仅 `ma-channel` / `oscillator` / `trend-volume` 三个端点生效，其余端点忽略此字段。 |

**响应 `data`**：数组，每个元素为 `StockNineTurnModel` — 九转序列指标模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `freq` | 字符串 | 周期：D 日 / W 周 / M 月 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `upCount` | 整数 | 连续上涨计数 |
| `downCount` | 整数 | 连续下跌计数 |
| `nineUpTurn` | 字符串 | 九上转信号文本（如 "9-up" / null） |
| `nineDownTurn` | 字符串 | 九下转信号文本（如 "9-down" / null） |

> 其中 8 个字段源码未写注释，说明补自 Tushare 接口 `stk_nineturn` 的同名列。

<a id="ep-stock-indicator-last"></a>

### `/openapi/v1/stock/indicator/last` — 估值 / 资金面最新快照（按板块或行业拿全部成分股的当前 PE/PB/换手率/市值/量比/涨跌幅 等）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockIndicatorForm`（分页） · **响应 data** `List<StockIndicatorModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `id` | 整数 |  |  | 申万行业分类 ID（与 `level` 配合使用）。<br>由 `/openapi/v1/stock/basic/classify` 端点获得。 |
| `name` | 字符串 |  |  | 分类下的细类名称（可选）。一般不需要填，留 null 即可（id+level 已能唯一确定行业）。 |
| `level` | 整数 |  |  | 申万行业级别：`1`（一级，约 31 个）/ `2`（二级，约 134 个）/ `3`（三级，约 346 个）。 |

**响应 `data`**：数组，每个元素为 `StockIndicatorModel` — 估值与市场指标快照（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `symbol` | 字符串 | 纯数字股票代码，如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `tradeDate` | 整数(int64) | 数据所属交易日。 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `turnoverRate` | 数值(decimal) | 换手率（%）= 当日成交量 / 流通股本 × 100。 |
| `turnoverRateF` | 数值(decimal) | 自由流通换手率（%）= 当日成交量 / 自由流通股本 × 100。一般比 `turnoverRate` 更高。 |
| `volumeRatio` | 数值(decimal) | 量比 = 当日成交量 / 近 5 日平均成交量。`> 1` 表示放量，`> 2` 显著放量。 |
| `pe` | 数值(decimal) | 静态市盈率：股价 / 上一年度 EPS。 |
| `peTtm` | 数值(decimal) | 滚动市盈率：股价 / 最近 4 个季度 EPS（最常用）。 |
| `pb` | 数值(decimal) | 市净率：股价 / 每股净资产。 |
| `ps` | 数值(decimal) | 静态市销率：股价 / 上一年度 EPS_revenue。 |
| `psTtm` | 数值(decimal) | 滚动市销率：股价 / 最近 4 个季度营收（更平滑）。 |
| `dvRatio` | 数值(decimal) | 静态股息率（%）= 上一年度每股分红 / 股价 × 100。 |
| `dvTtm` | 数值(decimal) | 滚动股息率（%）= 最近 4 个季度每股分红 / 股价 × 100。 |
| `totalShare` | 数值(decimal) | 总股本（万股）。 |
| `floatShare` | 数值(decimal) | 流通股本（万股）。 |
| `freeShare` | 数值(decimal) | 自由流通股本（万股）。剔除限售 / 高管 / 国资等长期不流通部分。 |
| `totalMv` | 数值(decimal) | 总市值（万元）= 总股本 × 当日收盘价。 |
| `circMv` | 数值(decimal) | 流通市值（万元）= 流通股本 × 当日收盘价。 |
| `limitStatus` | 整数 | 涨跌停状态。<br>- `0` —— 普通<br>- `1` —— 涨停<br>- `2` —— 跌停<br>- `3` —— 一字涨停（开盘即涨停）<br>- `4` —— 一字跌停<br>具体编码以后端 `com.common.enums.LimitStatus` 为准。 |
| `roe` | 数值(decimal) | 净资产收益率（%，最近一期）。`> 15%` 普遍认为是优秀。 |
| `chg` | 数值(decimal) | 涨跌额（元）= close - preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅（%）。 |
| `roeDate` | 整数(int64) | ROE 数据所属报告期日（季末日期，如 `2026-03-31`）。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-indicator-last-by-codes"></a>

### `/openapi/v1/stock/indicator/last/by-codes` — 估值最新快照（按精确 tsCodes 列表批量查询，最多 100 只）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockTsCodeForm`（不分页） · **响应 data** `List<StockIndicatorModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tsCodes` | 数组<字符串> |  |  | 股票代码列表（带交易所后缀）。<br>**示例**：<br>```<br>["600519.SH", "000858.SZ", "300750.SZ"]<br>```<br>建议单次 ≤ 50 个；超出可能被截断。同一只票多次出现会被去重。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。<br>可选；不传时取数据库里最新交易日。多数批量查询接口默认就是最新一日，<br>只在用户明确说"看 X 月 Y 日"时才需要传。 |

**响应 `data`**：数组，每个元素为 `StockIndicatorModel` — 估值与市场指标快照（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `symbol` | 字符串 | 纯数字股票代码，如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `tradeDate` | 整数(int64) | 数据所属交易日。 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `turnoverRate` | 数值(decimal) | 换手率（%）= 当日成交量 / 流通股本 × 100。 |
| `turnoverRateF` | 数值(decimal) | 自由流通换手率（%）= 当日成交量 / 自由流通股本 × 100。一般比 `turnoverRate` 更高。 |
| `volumeRatio` | 数值(decimal) | 量比 = 当日成交量 / 近 5 日平均成交量。`> 1` 表示放量，`> 2` 显著放量。 |
| `pe` | 数值(decimal) | 静态市盈率：股价 / 上一年度 EPS。 |
| `peTtm` | 数值(decimal) | 滚动市盈率：股价 / 最近 4 个季度 EPS（最常用）。 |
| `pb` | 数值(decimal) | 市净率：股价 / 每股净资产。 |
| `ps` | 数值(decimal) | 静态市销率：股价 / 上一年度 EPS_revenue。 |
| `psTtm` | 数值(decimal) | 滚动市销率：股价 / 最近 4 个季度营收（更平滑）。 |
| `dvRatio` | 数值(decimal) | 静态股息率（%）= 上一年度每股分红 / 股价 × 100。 |
| `dvTtm` | 数值(decimal) | 滚动股息率（%）= 最近 4 个季度每股分红 / 股价 × 100。 |
| `totalShare` | 数值(decimal) | 总股本（万股）。 |
| `floatShare` | 数值(decimal) | 流通股本（万股）。 |
| `freeShare` | 数值(decimal) | 自由流通股本（万股）。剔除限售 / 高管 / 国资等长期不流通部分。 |
| `totalMv` | 数值(decimal) | 总市值（万元）= 总股本 × 当日收盘价。 |
| `circMv` | 数值(decimal) | 流通市值（万元）= 流通股本 × 当日收盘价。 |
| `limitStatus` | 整数 | 涨跌停状态。<br>- `0` —— 普通<br>- `1` —— 涨停<br>- `2` —— 跌停<br>- `3` —— 一字涨停（开盘即涨停）<br>- `4` —— 一字跌停<br>具体编码以后端 `com.common.enums.LimitStatus` 为准。 |
| `roe` | 数值(decimal) | 净资产收益率（%，最近一期）。`> 15%` 普遍认为是优秀。 |
| `chg` | 数值(decimal) | 涨跌额（元）= close - preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅（%）。 |
| `roeDate` | 整数(int64) | ROE 数据所属报告期日（季末日期，如 `2026-03-31`）。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-indicator-roe"></a>

### `/openapi/v1/stock/indicator/roe` — 单只股票 ROE 历史时间序列。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `StockCandlesDailyForm`（分页） · **响应 data** `List<RoeDataModel>`

单只股票 ROE 历史时间序列。复用 `StockCandlesDailyForm`（仅 tsCode + startDate + endDate 字段生效）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期（含），格式 `YYYYMMDD`（如 `"20260101"`）。<br>可空。不传时由 page/size 决定窗口（最近 N 个交易日往前）。 |
| `endDate` | 字符串 |  |  | 结束日期（含），格式 `YYYYMMDD`（如 `"20260430"`）。<br>可空。不传时取最新交易日。 |
| `type` | 整数 |  | `11（StockKLineType.DAY）` | K 线类型枚举值（来自 `com.common.enums.StockKLineType`）：<br>- `11` —— 日 K（默认）<br>- `12` —— 周 K<br>- `13` —— 月 K<br>带默认值 `11`（日 K）：调用方不传时按日 K 处理。<br>历史缺陷：此前无默认值，不传 type 时反序列化为 0，服务层查表 miss 静默返回空列表<br>且被 @Cacheable 缓存，调用方误判"无数据"。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |

**响应 `data`**：数组，每个元素为 `RoeDataModel` — ROE 历史数据点（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `period` | 字符串 | 季度标识：`"Q1"` / `"Q2"` / `"Q3"` / `"Q4"`。<br>例如 `"Q3"` 表示三季报。 |
| `roe` | 数值(decimal) | 净资产收益率（%，单期口径）。例如 `12.34` 表示 12.34%。<br>注：报告期内的 ROE 一般用累计口径（YTD），单季度可由相邻报告期相减得到。 |
| `endDate` | 整数(int64) | 报告期截止日期（季末日期，如 `2026-03-31` / `2026-06-30`）。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-indicator-idx-factor-pro"></a>

### `/openapi/v1/stock/indicator/idx-factor-pro` — 指数因子（专业版）—— 88 列宽表（OHLCV + 88 个技术指标，全部 BFQ 不复权）。

**方法** GET/POST · **scope** `stock.indicator`（free 起） · **请求 form** `IdxFactorProForm`（分页） · **响应 data** `List<IdxFactorProModel>`

指数因子（专业版）—— 88 列宽表（OHLCV + 88 个技术指标，全部 BFQ 不复权）。

对应 PG 表 `stock_idx_factor_pro`，含 MA/EMA/BOLL/KTN/TAQ 通道 +
MACD/KDJ/RSI/BIAS/CCI/WR/BRAR/CR 振荡 + DMI/ASI/ATR/TRIX/DPO/MASS 趋势 +
OBV/VR/MFI/MTM/ROC/EMV 量能 + PSY 心理 + XSII 薛斯通道 + updays/downdays/lowdays/topdays。

用途：指数级技术分析、量化因子回测。tsCode 必填（指数代码，如 `000001.SH`）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 指数 TS 代码（必填，如 `"000001.SH"`） |
| `startDate` | 字符串 |  |  | 起始日期，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，`YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `IdxFactorProModel` — 指数技术面因子（专业版，`idx_factor_pro`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 指数代码 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅 （未复权，如果是复权请用 通用行情接口 ） |
| `vol` | 数值(decimal) | 成交量 （手） |
| `amount` | 数值(decimal) | 成交额 （千元） |
| `asiBfq` | 数值(decimal) | 振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10 |
| `asitBfq` | 数值(decimal) | 振动升降指标-OPEN, CLOSE, HIGH, LOW, M1=26, M2=10 |
| `atrBfq` | 数值(decimal) | 真实波动N日平均值-CLOSE, HIGH, LOW, N=20 |
| `bbiBfq` | 数值(decimal) | BBI多空指标-CLOSE, M1=3, M2=6, M3=12, M4=20 |
| `bias1Bfq` | 数值(decimal) | BIAS乖离率-CLOSE, L1=6, L2=12, L3=24 |
| `bias2Bfq` | 数值(decimal) | BIAS乖离率-CLOSE, L1=6, L2=12, L3=24 |
| `bias3Bfq` | 数值(decimal) | BIAS乖离率-CLOSE, L1=6, L2=12, L3=24 |
| `bollUpperBfq` | 数值(decimal) | BOLL指标，布林带-CLOSE, N=20, P=2 |
| `bollMidBfq` | 数值(decimal) | BOLL指标，布林带-CLOSE, N=20, P=2 |
| `bollLowerBfq` | 数值(decimal) | BOLL指标，布林带-CLOSE, N=20, P=2 |
| `brarArBfq` | 数值(decimal) | BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26 |
| `brarBrBfq` | 数值(decimal) | BRAR情绪指标-OPEN, CLOSE, HIGH, LOW, M1=26 |
| `cciBfq` | 数值(decimal) | 顺势指标又叫CCI指标-CLOSE, HIGH, LOW, N=14 |
| `crBfq` | 数值(decimal) | CR价格动量指标-CLOSE, HIGH, LOW, N=20 |
| `dfmaDifBfq` | 数值(decimal) | 平行线差指标-CLOSE, N1=10, N2=50, M=10 |
| `dfmaDifmaBfq` | 数值(decimal) | 平行线差指标-CLOSE, N1=10, N2=50, M=10 |
| `dmiPdiBfq` | 数值(decimal) | 动向指标-CLOSE, HIGH, LOW, M1=14, M2=6 |
| `dmiMdiBfq` | 数值(decimal) | 动向指标-CLOSE, HIGH, LOW, M1=14, M2=6 |
| `dmiAdxBfq` | 数值(decimal) | 动向指标-CLOSE, HIGH, LOW, M1=14, M2=6 |
| `dmiAdxrBfq` | 数值(decimal) | 动向指标-CLOSE, HIGH, LOW, M1=14, M2=6 |
| `downdays` | 数值(decimal) | 连跌天数 |
| `updays` | 数值(decimal) | 连涨天数 |
| `dpoBfq` | 数值(decimal) | 区间震荡线-CLOSE, M1=20, M2=10, M3=6 |
| `madpoBfq` | 数值(decimal) | 区间震荡线-CLOSE, M1=20, M2=10, M3=6 |
| `emaBfq5` | 数值(decimal) | 指数移动平均-N=5 |
| `emaBfq10` | 数值(decimal) | 指数移动平均-N=10 |
| `emaBfq20` | 数值(decimal) | 指数移动平均-N=20 |
| `emaBfq30` | 数值(decimal) | 指数移动平均-N=30 |
| `emaBfq60` | 数值(decimal) | 指数移动平均-N=60 |
| `emaBfq90` | 数值(decimal) | 指数移动平均-N=90 |
| `emaBfq250` | 数值(decimal) | 指数移动平均-N=250 |
| `emvBfq` | 数值(decimal) | 简易波动指标-HIGH, LOW, VOL, N=14, M=9 |
| `maemvBfq` | 数值(decimal) | 简易波动指标-HIGH, LOW, VOL, N=14, M=9 |
| `expma12Bfq` | 数值(decimal) |  |
| `expma50Bfq` | 数值(decimal) |  |
| `kdjBfq` | 数值(decimal) | KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3 |
| `kdjKBfq` | 数值(decimal) | KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3 |
| `kdjDBfq` | 数值(decimal) | KDJ指标-CLOSE, HIGH, LOW, N=9, M1=3, M2=3 |
| `ktnUpperBfq` | 数值(decimal) | 肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10 |
| `ktnMidBfq` | 数值(decimal) | 肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10 |
| `ktnDownBfq` | 数值(decimal) | 肯特纳交易通道, N选20日，ATR选10日-CLOSE, HIGH, LOW, N=20, M=10 |
| `lowdays` | 数值(decimal) | LOWRANGE(LOW)表示当前最低价是近多少周期内最低价的最小值 |
| `topdays` | 数值(decimal) | TOPRANGE(HIGH)表示当前最高价是近多少周期内最高价的最大值 |
| `maBfq5` | 数值(decimal) | 简单移动平均-N=5 |
| `maBfq10` | 数值(decimal) | 简单移动平均-N=10 |
| `maBfq20` | 数值(decimal) | 简单移动平均-N=20 |
| `maBfq30` | 数值(decimal) | 简单移动平均-N=30 |
| `maBfq60` | 数值(decimal) | 简单移动平均-N=60 |
| `maBfq90` | 数值(decimal) | 简单移动平均-N=90 |
| `maBfq250` | 数值(decimal) | 简单移动平均-N=250 |
| `macdBfq` | 数值(decimal) | MACD指标-CLOSE, SHORT=12, LONG=26, M=9 |
| `macdDifBfq` | 数值(decimal) | MACD指标-CLOSE, SHORT=12, LONG=26, M=9 |
| `macdDeaBfq` | 数值(decimal) | MACD指标-CLOSE, SHORT=12, LONG=26, M=9 |
| `massBfq` | 数值(decimal) | 梅斯线-HIGH, LOW, N1=9, N2=25, M=6 |
| `maMassBfq` | 数值(decimal) | 梅斯线-HIGH, LOW, N1=9, N2=25, M=6 |
| `mfiBfq` | 数值(decimal) | MFI指标是成交量的RSI指标-CLOSE, HIGH, LOW, VOL, N=14 |
| `mtmBfq` | 数值(decimal) | 动量指标-CLOSE, N=12, M=6 |
| `mtmmaBfq` | 数值(decimal) | 动量指标-CLOSE, N=12, M=6 |
| `obvBfq` | 数值(decimal) | 能量潮指标-CLOSE, VOL |
| `psyBfq` | 数值(decimal) | 投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6 |
| `psymaBfq` | 数值(decimal) | 投资者对股市涨跌产生心理波动的情绪指标-CLOSE, N=12, M=6 |
| `rocBfq` | 数值(decimal) | 变动率指标-CLOSE, N=12, M=6 |
| `marocBfq` | 数值(decimal) | 变动率指标-CLOSE, N=12, M=6 |
| `rsiBfq6` | 数值(decimal) | RSI指标-CLOSE, N=6 |
| `rsiBfq12` | 数值(decimal) | RSI指标-CLOSE, N=12 |
| `rsiBfq24` | 数值(decimal) | RSI指标-CLOSE, N=24 |
| `taqUpBfq` | 数值(decimal) | 唐安奇通道(海龟)交易指标-HIGH, LOW, 20 |
| `taqMidBfq` | 数值(decimal) | 唐安奇通道(海龟)交易指标-HIGH, LOW, 20 |
| `taqDownBfq` | 数值(decimal) | 唐安奇通道(海龟)交易指标-HIGH, LOW, 20 |
| `trixBfq` | 数值(decimal) | 三重指数平滑平均线-CLOSE, M1=12, M2=20 |
| `trmaBfq` | 数值(decimal) | 三重指数平滑平均线-CLOSE, M1=12, M2=20 |
| `vrBfq` | 数值(decimal) | VR容量比率-CLOSE, VOL, M1=26 |
| `wrBfq` | 数值(decimal) | W&R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6 |
| `wr1Bfq` | 数值(decimal) | W&R 威廉指标-CLOSE, HIGH, LOW, N=10, N1=6 |
| `xsiiTd1Bfq` | 数值(decimal) | 薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7 |
| `xsiiTd2Bfq` | 数值(decimal) | 薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7 |
| `xsiiTd3Bfq` | 数值(decimal) | 薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7 |
| `xsiiTd4Bfq` | 数值(decimal) | 薛斯通道II-CLOSE, HIGH, LOW, N=102, M=7 |

> 其中 85 个字段源码未写注释，说明补自 Tushare 接口 `idx_factor_pro` 的同名列。

<a id="scope-stock-index"></a>

## `stock.index` — 指数 K 线、申万行业、指数估值、申万周月、权重、国际指数

> 最低套餐：🔵 **plus**（含更高档）· 12 个端点

<a id="ep-stock-index-list"></a>

### `/openapi/v1/stock/index/list` — 指数列表筛选（按代码 / 名称 / 市场 / 类型 / 发布机构）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `StockIndexInfoForm`（分页） · **响应 data** `List<StockIndexInfoModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 精确指数代码（带交易所后缀），如 `"000300.SH"`（沪深 300）/ `"399006.SZ"`（创业板指）。<br>传了就只返回该指数；用于"我知道代码，给我元信息"。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>**示例**：`"300"` 匹配沪深 300 / 中证 300 / 全指 300 等；`"新能源"` 匹配各种新能源指数。 |
| `market` | 字符串 |  |  | 市场来源。<br>- `"SSE"` —— 上交所<br>- `"SZSE"` —— 深交所<br>- `"CSI"` —— 中证<br>- `"SW"` —— 申万<br>- `"MSCI"` —— 摩根士丹利国际<br>- ...更多见 Tushare 字典 |
| `indexType` | 字符串 |  |  | 指数类型：`"综合"` / `"规模"` / `"行业"` / `"风格"` / `"主题"` / `"策略"`。 |
| `category` | 字符串 |  |  | 指数风格细分（在 indexType 之下进一步分类，如"价值" / "成长" / "高股息"）。 |
| `publisher` | 字符串 |  |  | 发布机构：`"中证"` / `"申万"` / `"国证"` / `"上证"` / `"深证"` 等。 |

**响应 `data`**：数组，每个元素为 `StockIndexInfoModel` — 指数基本信息模型（对应 stock_index_info）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `name` | 字符串 | 指数简称 |
| `fullname` | 字符串 | 指数全称 |
| `market` | 字符串 | 市场（SSE / SZSE / CSI / SW 等） |
| `publisher` | 字符串 | 发布机构 |
| `indexType` | 字符串 | 指数类型（综合 / 规模 / 行业 等） |
| `category` | 字符串 | 风格 |
| `baseDate` | 字符串 | 基期 YYYYMMDD |
| `basePoint` | 数值(decimal) | 基点 |
| `listDate` | 字符串 | 上市日期 |
| `weightRule` | 字符串 | 加权方式（市值加权 / 等权 / 自由流通市值加权 等） |
| `dsc` | 字符串 | 描述 |
| `expDate` | 字符串 | 终止日期 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `index_basic` 的同名列。

<a id="ep-stock-index-kline-daily"></a>

### `/openapi/v1/stock/index/kline/daily` — 指数日 K 线。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `StockIndexKlineForm`（分页） · **响应 data** `List<StockIndexCandlesDailyModel>`

指数日 K 线。tsCode 必填（如 000300.SH 沪深 300、000905.SH 中证 500、399006.SZ 创业板指）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 股票：`"600519.SH"` / `"000001.SZ"`<br>- 指数：`"000300.SH"`（沪深 300）/ `"000016.SH"`（上证 50）<br>- 申万行业：`"801080"`（一级"电子"）/ `"801120"`（一级"食品饮料"） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260101"`）。可空，不传时用默认窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `StockIndexCandlesDailyModel` — 指数日 K 线模型（对应 stock_index_candles_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 指数代码（带交易所后缀），如 `"000300.SH"`（沪深 300）/ `"399006.SZ"`（创业板指）。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘点位。 |
| `high` | 数值(decimal) | 最高点位。 |
| `low` | 数值(decimal) | 最低点位。 |
| `close` | 数值(decimal) | 收盘点位。 |
| `preClose` | 数值(decimal) | 前收盘点位。 |
| `chg` | 数值(decimal) | 涨跌点数 = close − preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅（%）。 |
| `vol` | 数值(decimal) | 成交量（手）。指数成交量 = 全部成分股成交量加权汇总。 |
| `amount` | 数值(decimal) | 成交额（千元）。 |

<a id="ep-stock-index-kline-minutes"></a>

### `/openapi/v1/stock/index/kline/minutes` — 指数分钟 K 线。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `StockIndexKlineForm`（分页） · **响应 data** `List<StockIndexCandlesMinuteModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 股票：`"600519.SH"` / `"000001.SZ"`<br>- 指数：`"000300.SH"`（沪深 300）/ `"000016.SH"`（上证 50）<br>- 申万行业：`"801080"`（一级"电子"）/ `"801120"`（一级"食品饮料"） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260101"`）。可空，不传时用默认窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `StockIndexCandlesMinuteModel` — 指数分钟 K 线模型（对应 stock_index_candles_minutes）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 指数代码（带交易所后缀），如 `"000300.SH"`。 |
| `tradeTime` | 整数(int64) | K 线时间点（精确到分钟）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘点位。 |
| `high` | 数值(decimal) | 最高点位。 |
| `low` | 数值(decimal) | 最低点位。 |
| `close` | 数值(decimal) | 收盘点位。 |
| `vol` | 数值(decimal) | 该 K 内成交量（手）。 |
| `amount` | 数值(decimal) | 该 K 内成交额（千元）。 |

<a id="ep-stock-index-sw-industry-quo"></a>

### `/openapi/v1/stock/index/sw-industry-quo` — 申万行业日 K 线 + 估值（pe/pb/total_mv/float_mv/weight）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `StockIndexKlineForm`（分页） · **响应 data** `List<SwIndustryQuoDailyModel>`

申万行业日 K 线 + 估值（pe/pb/total_mv/float_mv/weight）。
tsCode 是申万行业代码（如 801010.SI 农林牧渔）。
适合做行业横向估值对比。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 股票：`"600519.SH"` / `"000001.SZ"`<br>- 指数：`"000300.SH"`（沪深 300）/ `"000016.SH"`（上证 50）<br>- 申万行业：`"801080"`（一级"电子"）/ `"801120"`（一级"食品饮料"） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`（如 `"20260101"`）。可空，不传时用默认窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `SwIndustryQuoDailyModel` — 申万行业日 K 线 + 估值模型（对应 stock_sw_industry_classify_quo_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 申万行业代码（如 801010.SI） |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 指数名称 |
| `open` | 数值(decimal) | 开盘点位 |
| `low` | 数值(decimal) | 最低点位 |
| `high` | 数值(decimal) | 最高点位 |
| `close` | 数值(decimal) | 收盘点位 |
| `chg` | 数值(decimal) | 涨跌额（点）= close − 前收盘。 |
| `pctChg` | 数值(decimal) | 涨跌幅 |
| `vol` | 数值(decimal) | 成交量（万股） |
| `amount` | 数值(decimal) | 成交额（万元） |
| `pe` | 数值(decimal) | 市盈率 |
| `pb` | 数值(decimal) | 市净率 |
| `floatMv` | 数值(decimal) | 流通市值（万元） |
| `totalMv` | 数值(decimal) | 总市值（万元） |
| `weight` | 数值(decimal) | 权重 |

> 其中 14 个字段源码未写注释，说明补自 Tushare 接口 `sw_daily` 的同名列。

<a id="ep-stock-index-main-snapshot"></a>

### `/openapi/v1/stock/index/main/snapshot` — 主要指数最新行情快照（上证 / 深证 / 沪深 300 / 中证 500 / 创业板等约 8-10 个）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<StockIndexKLineModel>`

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：数组，每个元素为 `StockIndexKLineModel`

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 指数代码 ** |
| `name` | 字符串 | 股票名称 |
| `tradeDate` | 整数(int64) | 交易日期 ** |
| `close` | 数值 | 收盘价 ** |
| `open` | 数值 | 开盘价 ** |
| `high` | 数值 | 最高价 ** |
| `low` | 数值 | 最低价 ** |
| `preClose` | 数值 | 昨日收盘价 ** |
| `chg` | 数值 | 涨跌额 ** |
| `pctChg` | 数值 | 涨跌幅 ** |
| `vol` | 数值 | 成交量（手） ** |
| `amount` | 数值 | 成交额（千元） ** |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fut_index_daily` 的同名列。

<a id="ep-stock-index-main-history"></a>

### `/openapi/v1/stock/index/main/history` — 主要指数历史 K 线（外层 list 是不同指数，内层 list 是该指数的近期 K 线序列）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<List<StockIndexKLineModel>>`

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：二维数组，最内层元素为 `StockIndexKLineModel`

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 指数代码 ** |
| `name` | 字符串 | 股票名称 |
| `tradeDate` | 整数(int64) | 交易日期 ** |
| `close` | 数值 | 收盘价 ** |
| `open` | 数值 | 开盘价 ** |
| `high` | 数值 | 最高价 ** |
| `low` | 数值 | 最低价 ** |
| `preClose` | 数值 | 昨日收盘价 ** |
| `chg` | 数值 | 涨跌额 ** |
| `pctChg` | 数值 | 涨跌幅 ** |
| `vol` | 数值 | 成交量（手） ** |
| `amount` | 数值 | 成交额（千元） ** |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fut_index_daily` 的同名列。

<a id="ep-stock-index-sw-heatmap"></a>

### `/openapi/v1/stock/index/sw-heatmap` — 申万一级行业涨跌热力图（28 个一级行业，每个含名称 + 当日涨跌幅 + 资金净流入）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<StockSwClassifyHeatMapModel>`

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：数组，每个元素为 `StockSwClassifyHeatMapModel`

| 字段 | 类型 | 说明 |
|---|---|---|
| `swCode` | 字符串 | 申万行业代码 |
| `swName` | 字符串 | 申万行业名称 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 收盘价 |
| `pctChg` | 数值(decimal) | 涨跌幅百分比 |
| `totalMv` | 数值(decimal) | 总市值 |

<a id="ep-stock-index-dailybasic"></a>

### `/openapi/v1/stock/index/dailybasic` — 指数每日估值快照（`index_dailybasic`）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<IndexDailybasicModel>`

指数每日估值快照（`index_dailybasic`）。tsCode 必填。

含指数级 PE / PE-TTM / PB / 换手率 / 总市值 / 流通市值 / 总股本 / 流通股本 / 自由流通股本。
覆盖沪深主要宽基指数（沪深 300、中证 500、上证 50 等）与申万一级行业指数。

典型用途：宽基估值百分位（"沪深 300 当前 PE-TTM 在历史 N 年的分位"）、
行业相对估值横向对比。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `IndexDailybasicModel` — 指数每日估值快照（`index_dailybasic`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 指数 TS 代码 |
| `totalMv` | 数值(decimal) | 当日总市值（元） |
| `floatMv` | 数值(decimal) | 当日流通市值（元） |
| `totalShare` | 数值(decimal) | 当日总股本（股） |
| `floatShare` | 数值(decimal) | 当日流通股本（股） |
| `freeShare` | 数值(decimal) | 当日自由流通股本（股） |
| `turnoverRate` | 数值(decimal) | 换手率 |
| `turnoverRateF` | 数值(decimal) | 换手率（基于自由流通股本） |
| `pe` | 数值(decimal) | 市盈率 |
| `peTtm` | 数值(decimal) | 市盈率 TTM |
| `pb` | 数值(decimal) | 市净率 |

<a id="ep-stock-index-kline-weekly"></a>

### `/openapi/v1/stock/index/kline/weekly` — 指数周线行情（`index_weekly`）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<IndexWeeklyModel>`

指数周线行情（`index_weekly`）。tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `IndexWeeklyModel` — 指数周线行情（`index_weekly`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日（周线对应的最后一个交易日） （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 指数 TS 代码 |
| `open` | 数值(decimal) | 开盘点位 |
| `high` | 数值(decimal) | 最高点位 |
| `low` | 数值(decimal) | 最低点位 |
| `close` | 数值(decimal) | 收盘点位 |
| `preClose` | 数值(decimal) | 昨日收盘点 |
| `change` | 数值(decimal) | 涨跌点位 |
| `pctChg` | 数值(decimal) | 涨跌幅 |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（千元） |

> 其中 7 个字段源码未写注释，说明补自 Tushare 接口 `index_weekly` 的同名列。

<a id="ep-stock-index-kline-monthly"></a>

### `/openapi/v1/stock/index/kline/monthly` — 指数月线行情（`index_monthly`）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<IndexMonthlyModel>`

指数月线行情（`index_monthly`）。tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `IndexMonthlyModel` — 指数月线行情（`index_monthly`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日（月线对应的最后一个交易日） （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 指数 TS 代码 |
| `open` | 数值(decimal) | 开盘点位 |
| `high` | 数值(decimal) | 最高点位 |
| `low` | 数值(decimal) | 最低点位 |
| `close` | 数值(decimal) | 收盘点位 |
| `preClose` | 数值(decimal) | 昨日收盘点 |
| `change` | 数值(decimal) | 涨跌点位 |
| `pctChg` | 数值(decimal) | 涨跌幅 |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（千元） |

> 其中 7 个字段源码未写注释，说明补自 Tushare 接口 `index_monthly` 的同名列。

<a id="ep-stock-index-weight"></a>

### `/openapi/v1/stock/index/weight` — 指数成分股与权重（`index_weight`）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<IndexWeightModel>`

指数成分股与权重（`index_weight`）。月度数据，tsCode 必填（指数代码）。

可加 conCode（成分股代码）精确过滤。默认按 (trade_date DESC, weight DESC) 排序，
拿最新一期权重前 N 用 size 控制。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `IndexWeightModel` — 指数成分股与权重（`index_weight`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日（月度发布日） （JSON 为 Unix epoch 毫秒时间戳） |
| `indexCode` | 字符串 | 指数代码 |
| `conCode` | 字符串 | 成分代码 |
| `weight` | 数值(decimal) | 权重（%） |

<a id="ep-stock-index-global"></a>

### `/openapi/v1/stock/index/global` — 全球指数日 K 线（`index_global`）。

**方法** GET/POST · **scope** `stock.index`（plus 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<IndexGlobalModel>`

全球指数日 K 线（`index_global`）。tsCode 必填。

Tushare 国际主要指数（道琼斯 DJI / 纳斯达克 IXIC / 标普 SPX / 恒生 HSI /
日经 N225 / 富时 FTSE 等）日级行情。含振幅（swing）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `IndexGlobalModel` — 全球指数日 K 线（`index_global`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 指数代码 |
| `open` | 数值(decimal) | 开盘点位 |
| `close` | 数值(decimal) | 收盘点位 |
| `high` | 数值(decimal) | 最高点位 |
| `low` | 数值(decimal) | 最低点位 |
| `preClose` | 数值(decimal) | 昨日收盘点 |
| `change` | 数值(decimal) | 涨跌点位 |
| `pctChg` | 数值(decimal) | 涨跌幅 |
| `swing` | 数值(decimal) | 振幅 |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |

> 其中 9 个字段源码未写注释，说明补自 Tushare 接口 `index_global` 的同名列。

<a id="scope-stock-minute"></a>

## `stock.minute` — 分钟 K 线（实时 + 历史）、分钟成交快照、盘前数据、指数分钟

> 最低套餐：🔵 **plus**（含更高档）· 3 个端点

<a id="ep-stock-kline-minute-bars"></a>

### `/openapi/v1/stock/kline/minute-bars` — A 股 1 分钟历史 K 线（本地库 `stock_candles_minutes`，2016-08 起）。

**方法** GET/POST · **scope** `stock.minute`（plus 起） · **请求 form** `MinuteBarQueryForm`（不分页） · **响应 data** `MinuteBarPageVO`

A 股 1 分钟历史 K 线（本地库 `stock_candles_minutes`，2016-08 起）。

**scope**：`stock.minute`，Plus 套餐及以上。

时间为北京时间，区间左闭右开，单次最多 31 天、单页最多 500 根；用 `nextCursor` 翻页。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tsCode` | 字符串 | ✅ |  | 标的代码（必填），带交易所后缀，自动 trim 并转大写。<br>示例：股票 `600519.SH`；期货 `SC2806.INE`、`AU2606.SHF`；<br>期权 `10011425.SH`、`AG2612P12400.SHF`、`A2705-P-4300.DCE`。 |
| `date` | 字符串 |  |  | 单个自然日（北京时间），`yyyy-MM-dd` 或 `yyyyMMdd`，等价于 `[当日 00:00:00, 次日 00:00:00)`。<br>与 `startTime`/`endTime` **二选一**，同时给会报错。<br>期货夜盘在**前一自然日 21:00** 起，要拿某交易日（含夜盘）的全部分钟线请用 `startTime`（前一日 20:00）。 |
| `startTime` | 字符串 |  |  | 起始时间（含），北京时间 `yyyy-MM-dd HH:mm:ss`（也接受 `yyyy-MM-dd HH:mm`、`yyyy-MM-ddTHH:mm:ss`）。<br>只含日期（如 `2026-11-24`）会报错并提示改用 `date`。与 `date` 二选一。 |
| `endTime` | 字符串 |  |  | 结束时间（**不含**），格式同 `startTime`。缺省 = `startTime` 所在自然日的次日 00:00:00。<br>`endTime - startTime` 不得超过 31 天。 |
| `order` | 字符串 |  |  | 排序：`asc`（默认，时间升序）或 `desc`（时间倒序，取「最新 N 根」时用）。翻页时必须与首页一致。 |
| `limit` | 整数 |  |  | 本页最多返回根数，默认 240（约一个 A 股交易日），上限 500。超过上限返回 code=213，不会静默截断。 |
| `cursor` | 字符串 |  |  | 翻页游标：把上一页响应的 `nextCursor` **原样**传回。首页不传。<br>翻页时 `tsCode`/`startTime`/`endTime`/`order` 必须与首页一致，否则 code=214。 |
| `latest` | 整数 |  |  | 「最新 N 根」，整数 1–500。<br>服务端在「今天往前 10 个自然日」内取该标的最近 N 根分钟线，**按时间升序返回**（最新的在最后），<br>响应 `hasMore=false` 且没有 `nextCursor`。适合「刚开盘现在什么价」「最近一小时怎么走的」这类<br>无需知道具体日期的问题。<br>**互斥**：与 `date` / `startTime` / `endTime` / `cursor` / `order` / `limit`<br>互斥，同时提供会报 code=2 并在消息里点出冲突的参数名。`latest > 500` 报 code=213，`latest < 1` 报 code=2。<br>回看范围内没有数据（长假 / 未上市 / 期权盘中）时返回空的 `bars`，并由 `freshness.note` 说明原因。 |

**响应 `data`**：对象 `MinuteBarPageVO` — 一页 1 分钟 K 线（keyset 分页）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 标的代码（已规范化：trim + 大写）。 |
| `assetType` | 字符串 | 标的类型：`stock` / `futures` / `option`。 |
| `timezone` | 字符串 | 时区，固定 `Asia/Shanghai`；本页所有时间都是该时区的墙钟时间。 |
| `startTime` | 字符串 | 生效的起始时间（含），`yyyy-MM-dd HH:mm:ss`。缺省补全后的值，能看出服务端实际按什么窗口查的。 |
| `endTime` | 字符串 | 生效的结束时间（不含），`yyyy-MM-dd HH:mm:ss`。 |
| `order` | 字符串 | 生效的排序：`asc` / `desc`。 |
| `limit` | 整数 | 生效的单页上限。 |
| `count` | 整数 | 本页实际返回的根数。 |
| `hasMore` | 布尔 | 是否还有下一页。 |
| `nextCursor` | 字符串 | 下一页游标：`hasMore=true` 时有值，原样作为下一次请求的 `cursor`；否则不输出。 |
| `cache` | 字符串 | 缓存状态：`HIT`（命中）/ `MISS`（未命中，已查库）/ `BYPASS`（窗口太老或缓存不可用，直接查库）。仅用于排障。 |
| `bars` | 数组<[MinuteBarVO](#model-MinuteBarVO)> | K 线列表，按 `order` 排序。区间内没有数据时为空数组。 |
| `freshness` | [MinuteBarFreshness](#model-MinuteBarFreshness) | 数据新鲜度，每次请求现算，不进缓存；为空时不输出。 |

<a id="ep-stock-kline-minute"></a>

### `/openapi/v1/stock/kline/minute` — 分钟 K 线（1min / 5min / 15min / 30min / 60min）。

**方法** GET/POST · **scope** `stock.minute`（plus 起） · **请求 form** `StockCandlesMinutesForm`（分页） · **响应 data** `List<StockCandlesMinutesModel>`

分钟 K 线（1min / 5min / 15min / 30min / 60min）。

⚠ 走 Tushare 实时转发，会消耗 Tushare API 额度；窗口务必 ≤ 1 个月。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"`。**必填**。 |
| `freq` | 字符串 | ✅ |  | 分钟级别。**必填**。<br>- `"1min"` —— 1 分钟<br>- `"5min"` —— 5 分钟（最常用）<br>- `"15min"` —— 15 分钟<br>- `"30min"` —— 30 分钟<br>- `"60min"` —— 60 分钟 |
| `startDate` | 字符串 |  |  | 起始时间，格式 `YYYYMMDD` 或 `YYYYMMDDHHmm`。可空。 |
| `endDate` | 字符串 |  |  | 结束时间，格式 `YYYYMMDD` 或 `YYYYMMDDHHmm`。可空，不传时取最新。 |

**响应 `data`**：数组，每个元素为 `StockCandlesMinutesModel` — 分钟 K 线响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | 整数(int64) | 内部主键，调用方一般忽略。 |
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `freq` | 字符串 | 分钟级别：`"1min"` / `"5min"` / `"15min"` / `"30min"` / `"60min"`。 |
| `tradeTime` | 整数(int64) | K 线时间点（精确到分钟）。例如 `"2026-04-30 10:30:00"` 表示该 5min K 是 10:25-10:30 的结果。 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `vol` | 数值(decimal) | 该 K 内成交量（手）。 |
| `amount` | 数值(decimal) | 该 K 内成交额（千元）。 |

<a id="ep-stock-kline-index-minute"></a>

### `/openapi/v1/stock/kline/index-minute` — 指数历史分钟 K 线（PG `index-minute`，上游 Tushare `idx_mins`）—— 10 核心指数，2026-06-05 起逐日积累（更早历史暂缺）。

**方法** GET/POST · **scope** `stock.minute`（plus 起） · **请求 form** `KlineIndexExtQueryForm`（分页） · **响应 data** `List<IdxMinsModel>`

指数历史分钟 K 线（PG `index-minute`，上游 Tushare `idx_mins`）—— 10 核心指数，2026-06-05 起逐日积累（更早历史暂缺）。tsCode 必填，freq 可选
（1min/5min/15min/30min/60min，默认全频率）。

与 `/openapi/v1/stock/kline/minute` 端点区别：那个走 Tushare 实时转发（消耗 Tushare 额度），
这个直接读 PG 库。如果想要更长历史窗口的指数分钟数据，走这个端点。

归 stock.minute scope（与个股分钟同档）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | TS 代码（指数 / 个股 / 权重端点的指数代码）。可空（必填时返回空）。 |
| `conCode` | 字符串 |  |  | 成分代码（仅 index_weight 端点用，可空 → 拉全部成分）。 |
| `tradeDate` | 字符串 |  |  | 单日交易日 `YYYYMMDD`。可空。 |
| `startDate` | 字符串 |  |  | 起始交易日 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 频率：weekly_monthly / week_month_adj = {week,month}；idx_mins = {1min,5min,15min,30min,60min}。可空。 |

**响应 `data`**：数组，每个元素为 `IdxMinsModel` — 指数分钟 K 线，上游 Tushare `idx_mins`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 指数 TS 代码 |
| `tradeTime` | 整数(int64) | 分钟级时间戳 （JSON 为 Unix epoch 毫秒时间戳） |
| `freq` | 字符串 | 频率：1min / 5min / 15min / 30min / 60min |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `preClose` | 数值(decimal) | 昨收价 |

> 其中 7 个字段源码未写注释，说明补自 Tushare 接口 `idx_mins` 的同名列。

<a id="scope-stock-financial"></a>

## `stock.financial` — 利润表 / 资产负债表 / 现金流 / 财务指标 / 分红 / 回购 / 质押

> 最低套餐：🔵 **plus**（含更高档）· 12 个端点

<a id="ep-stock-financial-income-statement"></a>

### `/openapi/v1/stock/financial/income-statement` — 利润表（22 列）：基本/稀释 EPS + 收入 + 三项费用 + 研发 + 营业利润 + 净利润 + EBIT/EBITDA。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<IncomeStatementModel>`

利润表（22 列）：基本/稀释 EPS + 收入 + 三项费用 + 研发 + 营业利润 + 净利润 + EBIT/EBITDA。
报告类型 reportType 可选：1 合并报表（默认推荐）/ 2 母公司 / 3 调整合并 / etc。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `IncomeStatementModel` — 利润表模型（对应 stock_company_financial_reports，65 列中精选 22 项）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `annDate` | 整数(int64) | 公告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期（季末） （JSON 为 Unix epoch 毫秒时间戳） |
| `reportType` | 字符串 | 报告类型：1 合并 / 2 母公司 / etc. |
| `basicEps` | 数值(decimal) | 基本每股收益 |
| `dilutedEps` | 数值(decimal) | 稀释每股收益 |
| `totalRevenue` | 数值(decimal) | 营业总收入 |
| `revenue` | 数值(decimal) | 营业收入 |
| `totalCogs` | 数值(decimal) | 营业总成本 |
| `operCost` | 数值(decimal) | 营业成本 |
| `bizTaxSurchg` | 数值(decimal) | 营业税金及附加 |
| `sellExp` | 数值(decimal) | 销售费用 |
| `adminExp` | 数值(decimal) | 管理费用 |
| `finExp` | 数值(decimal) | 财务费用 |
| `rdExp` | 数值(decimal) | 研发费用 |
| `operateProfit` | 数值(decimal) | 营业利润 |
| `investIncome` | 数值(decimal) | 投资收益 |
| `fvValueChgGain` | 数值(decimal) | 公允价值变动收益 |
| `nonOperIncome` | 数值(decimal) | 营业外收入 |
| `nonOperExp` | 数值(decimal) | 营业外支出 |
| `totalProfit` | 数值(decimal) | 利润总额 |
| `nIncome` | 数值(decimal) | 净利润 |
| `nIncomeAttrP` | 数值(decimal) | 归母净利润 |
| `ebit` | 数值(decimal) | EBIT |
| `ebitda` | 数值(decimal) | EBITDA |

> 其中 3 个字段源码未写注释，说明补自 Tushare 接口 `income` 的同名列。

<a id="ep-stock-financial-balance-sheet"></a>

### `/openapi/v1/stock/financial/balance-sheet` — 资产负债表（28 列）：流动资产 / 非流动资产 / 总资产 / 流动负债 / 非流动负债 / 总负债 / 股本 / 公积金 / 未分配利润 / 股东权益。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<BalanceSheetModel>`

资产负债表（28 列）：流动资产 / 非流动资产 / 总资产 / 流动负债 / 非流动负债 / 总负债 /
股本 / 公积金 / 未分配利润 / 股东权益。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `BalanceSheetModel` — 资产负债表模型（对应 stock_company_balance_sheet_full，321 列中精选 28 项）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS股票代码 |
| `annDate` | 整数(int64) | 公告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `reportType` | 字符串 | 报表类型 |
| `moneyCap` | 数值(decimal) | 货币资金 |
| `tradAsset` | 数值(decimal) | 交易性金融资产 |
| `notesReceiv` | 数值(decimal) | 应收票据 |
| `accountsReceiv` | 数值(decimal) | 应收账款 |
| `inventories` | 数值(decimal) | 存货 |
| `totalCurAssets` | 数值(decimal) | 流动资产合计 |
| `fixAssets` | 数值(decimal) | 固定资产 |
| `intanAssets` | 数值(decimal) | 无形资产 |
| `goodwill` | 数值(decimal) | 商誉 |
| `totalNca` | 数值(decimal) | 非流动资产合计 |
| `totalAssets` | 数值(decimal) | 资产总计 |
| `stBorr` | 数值(decimal) | 短期借款 |
| `notesPayable` | 数值(decimal) | 应付票据 |
| `acctPayable` | 数值(decimal) | 应付账款 |
| `payrollPayable` | 数值(decimal) | 应付职工薪酬 |
| `taxesPayable` | 数值(decimal) | 应交税费 |
| `totalCurLiab` | 数值(decimal) | 流动负债合计 |
| `ltBorr` | 数值(decimal) | 长期借款 |
| `bondPayable` | 数值(decimal) | 应付债券 |
| `totalLiab` | 数值(decimal) | 负债合计 |
| `totalShare` | 数值(decimal) | 股本 |
| `capRese` | 数值(decimal) | 资本公积 |
| `surplusRese` | 数值(decimal) | 盈余公积 |
| `undistrPorfit` | 数值(decimal) | 未分配利润 |
| `totalHldrEqyExcMinInt` | 数值(decimal) | 归母股东权益 |
| `totalHldrEqyIncMinInt` | 数值(decimal) | 股东权益合计（含少数股东） |
| `totalLiabHldrEqy` | 数值(decimal) | 负债 + 所有者权益（验证表平衡） |

> 其中 4 个字段源码未写注释，说明补自 Tushare 接口 `balancesheet` 的同名列。

<a id="ep-stock-financial-cash-flow"></a>

### `/openapi/v1/stock/financial/cash-flow` — 现金流量表（20 列）：经营 / 投资 / 筹资 三大活动现金流 + 期初 / 期末现金 + 自由现金流。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<CashFlowStatementModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `CashFlowStatementModel` — 现金流量表模型（对应 stock_cash_flow_statement，201 列中精选 20 项）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `annDate` | 整数(int64) | 公告日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期截止日（季末日，如 `2026-03-31`）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `reportType` | 字符串 | 报告类型：`"1"` 合并 / `"2"` 母公司 / etc.（详见 `StockFinancialForm.reportType`）。 |
| `cFrSaleSg` | 数值(decimal) | 销售商品、提供劳务收到的现金（元）。经营活动现金流入主项。 |
| `cPaidGoodsS` | 数值(decimal) | 购买商品、接受劳务支付的现金（元）。经营活动现金流出主项。 |
| `cPaidToForEmpl` | 数值(decimal) | 支付给职工以及为职工支付的现金（元）。 |
| `cPaidForTaxes` | 数值(decimal) | 支付的各项税费（元）。 |
| `nCashflowAct` | 数值(decimal) | 经营活动产生的现金流量净额（元）。<br>`> 0` 主营造血能力强；`< 0` 经营性失血需警惕。 |
| `cPayAcqConstFiolta` | 数值(decimal) | 购建固定资产、无形资产和其他长期资产支付的现金（CapEx，元）。 |
| `cRecpReturnInvest` | 数值(decimal) | 收回投资收到的现金（元）。 |
| `cPaidInvest` | 数值(decimal) | 投资支付的现金（元）。 |
| `nCashflowInvAct` | 数值(decimal) | 投资活动产生的现金流量净额（元）。<br>成长期公司一般为负（持续投入扩张），成熟期可能转正。 |
| `cRecpBorrow` | 数值(decimal) | 取得借款收到的现金（元）。 |
| `cRecpCapContrib` | 数值(decimal) | 吸收投资收到的现金（增发 / 配股，元）。 |
| `cPayDistDpcpIntExp` | 数值(decimal) | 分配股利、利润或偿付利息支付的现金（元）。 |
| `nCashFlowsFncAct` | 数值(decimal) | 筹资活动产生的现金流量净额（元）。<br>融资型 vs 还债型 → 正负反映融资节奏。 |
| `cCashEquBegPeriod` | 数值(decimal) | 期初现金及现金等价物余额（元）。 |
| `cCashEquEndPeriod` | 数值(decimal) | 期末现金及现金等价物余额（元）。三大活动净额之和反映在此。 |
| `freeCashflow` | 数值(decimal) | 自由现金流（FCF，元）= 经营活动现金流净额 − CapEx。<br>衡量公司分红 / 还债 / 再投资的真实弹性。FCF 持续为正且增长 = 高质量成长。 |
| `provDeprAssets` | 数值(decimal) | 固定资产折旧、油气资产折耗、生产性生物资产折旧（元）。会计上记账，无现金流出。 |

<a id="ep-stock-financial-indicator"></a>

### `/openapi/v1/stock/financial/indicator` — 综合财务指标（26 列）：每股 / 盈利能力 / 现金流质量 / 增长 / 单季度。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<FinancialIndicatorDetailModel>`

综合财务指标（26 列）：每股 / 盈利能力 / 现金流质量 / 增长 / 单季度。
与 stock.indicator 的"估值快照"区分（那个是 PE/PB/换手）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `FinancialIndicatorDetailModel` — 综合财务指标模型（对应 stock_financial_indicator，341 列中精选 26 项）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `annDate` | 整数(int64) | 公告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `eps` | 数值(decimal) | 基本每股收益 |
| `bps` | 数值(decimal) | 每股净资产 |
| `ocfps` | 数值(decimal) | 每股经营现金流 |
| `roe` | 数值(decimal) | 净资产收益率 |
| `roa` | 数值(decimal) | 总资产报酬率 |
| `roic` | 数值(decimal) | 投入资本回报率 |
| `grossprofitMargin` | 数值(decimal) | 毛利率 % |
| `netprofitMargin` | 数值(decimal) | 净利率 % |
| `ocfToOr` | 数值(decimal) | 经营现金流 / 营业收入 |
| `ocfToProfit` | 数值(decimal) | 经营现金流 / 净利润 |
| `ocfToDebt` | 数值(decimal) | 经营现金流 / 总负债 |
| `ocfToShortdebt` | 数值(decimal) | 经营现金流 / 流动负债 |
| `fcff` | 数值(decimal) | 企业自由现金流 |
| `fcfe` | 数值(decimal) | 股权自由现金流 |
| `basicEpsYoy` | 数值(decimal) | 基本 EPS 同比增速 % |
| `netprofitYoy` | 数值(decimal) | 净利润同比 % |
| `dtNetprofitYoy` | 数值(decimal) | 扣非净利润同比 % |
| `trYoy` | 数值(decimal) | 营业总收入同比 % |
| `orYoy` | 数值(decimal) | 营业收入同比 % |
| `qEps` | 数值(decimal) | 单季度 EPS |
| `qRoe` | 数值(decimal) | 单季度 ROE |
| `qNetprofitMargin` | 数值(decimal) | 单季度净利率 |
| `qNetprofitYoy` | 数值(decimal) | 单季度净利同比 |
| `qOcfToOr` | 数值(decimal) | 单季度经营现金流 / 营业收入 |

> 其中 8 个字段源码未写注释，说明补自 Tushare 接口 `fina_indicator` 的同名列。

<a id="ep-stock-financial-business-segment"></a>

### `/openapi/v1/stock/financial/business-segment` — 分业务营收（按报告期切片，每个业务一行）。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<BusinessSegmentModel>`

分业务营收（按报告期切片，每个业务一行）。
适合分析"主营业务集中度 / 多业务转型趋势"。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `BusinessSegmentModel` — 分业务营收模型（对应 stock_financial_data）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `endDate` | 字符串 | 报告期 YYYYMMDD |
| `bzItem` | 字符串 | 业务名称 |
| `bzCode` | 字符串 | 业务代码 |
| `bzSales` | 数值(decimal) | 业务收入 |
| `bzProfit` | 数值(decimal) | 业务利润 |
| `bzCost` | 数值(decimal) | 业务成本 |
| `currType` | 字符串 | 货币类型 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fina_mainbz` 的同名列。

<a id="ep-stock-financial-repurchase"></a>

### `/openapi/v1/stock/financial/repurchase` — 股票回购记录（按公告日倒序）。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<RepurchaseModel>`

股票回购记录（按公告日倒序）。
字段含 vol / amount / high_limit / low_limit / proc 进度。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `RepurchaseModel` — 股票回购模型（对应 stock_repurchase）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `annDate` | 整数(int64) | 公告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `proc` | 字符串 | 进度（如 "实施"、"完成"、"预案"） |
| `expDate` | 整数(int64) | 过期日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `vol` | 数值(decimal) | 回购数量（股） |
| `amount` | 数值(decimal) | 回购金额（元） |
| `highLimit` | 数值(decimal) | 回购价格上限 |
| `lowLimit` | 数值(decimal) | 回购价格下限 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `repurchase` 的同名列。

<a id="ep-stock-financial-pledge"></a>

### `/openapi/v1/stock/financial/pledge` — 股权质押统计（pledge_ratio 高 → 平仓风险，重要风控信号）。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<PledgeStatModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `PledgeStatModel` — 股权质押统计模型（对应 stock_pledge_stat）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `endDate` | 字符串 | 截止日期 YYYYMMDD |
| `pledgeCount` | 整数 | 质押次数 |
| `unrestPledge` | 数值(decimal) | 无限售股质押（万股） |
| `restPledge` | 数值(decimal) | 限售股质押（万股） |
| `totalShare` | 数值(decimal) | 总股本（万股） |
| `pledgeRatio` | 数值(decimal) | 质押比例（%） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `pledge_stat` 的同名列。

<a id="ep-stock-financial-core"></a>

### `/openapi/v1/stock/financial/core` — 核心财务数据精简版（最近 N 期，仅 26 列摘要：EPS/BPS/ROE/毛利/净利等核心指标）。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockCoreFinancialsForm`（分页） · **响应 data** `List<StockCoreFinancialsModel>`

核心财务数据精简版（最近 N 期，仅 26 列摘要：EPS/BPS/ROE/毛利/净利等核心指标）。
与 indicator 端点的全 341 列不同，这是给"快速概览"场景用的。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |

**响应 `data`**：数组，每个元素为 `StockCoreFinancialsModel` — 核心财务数据响应模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `endDate` | 字符串 | 报告期 yyyyMMdd |
| `eps` | 数值(decimal) | 基本每股收益 |
| `dtEps` | 数值(decimal) | 稀释每股收益 |
| `bps` | 数值(decimal) | 每股净资产 |
| `ocfps` | 数值(decimal) | 每股经营现金流 |
| `roe` | 数值(decimal) | ROE(%) |
| `roeDt` | 数值(decimal) | 扣非ROE(%) |
| `roa` | 数值(decimal) | ROA(%) |
| `grossprofitMargin` | 数值(decimal) | 毛利率(%) |
| `netprofitMargin` | 数值(decimal) | 净利率(%) |
| `revenueYoy` | 数值(decimal) | 营收同比(%) |
| `netprofitYoy` | 数值(decimal) | 净利同比(%) |
| `dtNetprofitYoy` | 数值(decimal) | 扣非净利同比(%) |
| `currentRatio` | 数值(decimal) | 流动比率 |
| `quickRatio` | 数值(decimal) | 速动比率 |
| `debtToAssets` | 数值(decimal) | 资产负债率(%) |
| `assetsTurn` | 数值(decimal) | 总资产周转率 |
| `arTurn` | 数值(decimal) | 应收账款周转率 |
| `ocfToOr` | 数值(decimal) | 经营现金流/营收比 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fina_indicator` 的同名列。

<a id="ep-stock-financial-dividend"></a>

### `/openapi/v1/stock/financial/dividend` — 分红派息历史（送股 / 转股 / 现金分红 / 除权除息日 / 分红税）。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockDividendForm`（分页） · **响应 data** `List<StockDividendModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |

**响应 `data`**：数组，每个元素为 `StockDividendModel` — 分红数据响应模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `endDate` | 字符串 | 分红年度 yyyyMMdd |
| `annDate` | 字符串 | 公告日期 |
| `divProc` | 字符串 | 实施进度 |
| `stkDiv` | 数值(decimal) | 每股送股(股) |
| `stkBoRate` | 数值(decimal) | 每股转增(股) |
| `stkCoRate` | 数值(decimal) | 每股配股(股) |
| `cashDiv` | 数值(decimal) | 每股分红(税前)(元) |
| `cashDivTax` | 数值(decimal) | 每股分红(税后)(元) |
| `recordDate` | 字符串 | 股权登记日 |
| `exDate` | 字符串 | 除权除息日 |
| `payDate` | 字符串 | 派息日 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `dividend` 的同名列。

<a id="ep-stock-financial-disclosure-date"></a>

### `/openapi/v1/stock/financial/disclosure-date` — 业绩披露日历（stock_disclosure_date）—— 财报披露时间预判。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<DisclosureDateModel>`

业绩披露日历（stock_disclosure_date）—— 财报披露时间预判。

**用途**：判断"本周/本月有哪些公司即将披露财报"，做事件驱动策略基础。

关键字段：preDate（预计披露日）、actualDate（实际披露日）、modifyDate（修改日）。

默认按 end_date DESC 返回最近的报告期。tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `DisclosureDateModel` — 业绩披露日历模型（对应 PG 表 `stock_disclosure_date`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀，如 600519.SH）。 |
| `annDate` | 整数(int64) | 公告日期（最近一次公告日）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期（如 2026-03-31 表示一季报，2026-06-30 表示半年报）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `preDate` | 整数(int64) | 预计披露日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `actualDate` | 整数(int64) | 实际披露日期（披露后才填充）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `modifyDate` | 整数(int64) | 披露日期修改时间。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-financial-express"></a>

### `/openapi/v1/stock/financial/express` — 业绩快报（stock_express）—— 正式财报前的预披露数据。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<ExpressModel>`

业绩快报（stock_express）—— 正式财报前的预披露数据。

**用途**：超预期/不及预期早期信号源。含核心业绩 14 列：
revenue / operate_profit / total_profit / n_income / total_assets / total_hldr_eqy /
diluted_eps / diluted_roe / yoy_net_profit / bps / yoy_sales 等。

tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `ExpressModel` — 业绩快报模型（对应 PG 表 `stock_express`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码。 |
| `annDate` | 整数(int64) | 公告日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `revenue` | 数值(decimal) | 营业收入（元）。 |
| `operateProfit` | 数值(decimal) | 营业利润（元）。 |
| `totalProfit` | 数值(decimal) | 利润总额（元）。 |
| `nIncome` | 数值(decimal) | 净利润（归母）。 |
| `totalAssets` | 数值(decimal) | 总资产（期末）。 |
| `totalHldrEqyExcMinInt` | 数值(decimal) | 股东权益（不含少数股东）。 |
| `dilutedEps` | 数值(decimal) | 每股收益（稀释，元）。 |
| `dilutedRoe` | 数值(decimal) | 净资产收益率（稀释，%）。 |
| `yoyNetProfit` | 数值(decimal) | 净利润同比增长（%）。 |
| `bps` | 数值(decimal) | 每股净资产（元）。 |
| `yoySales` | 数值(decimal) | 营收同比增长（%）。 |

<a id="ep-stock-financial-forecast"></a>

### `/openapi/v1/stock/financial/forecast` — 业绩预告（stock_forecast）—— 未来 1 个报告期业绩预测。

**方法** GET/POST · **scope** `stock.financial`（plus 起） · **请求 form** `StockFinancialForm`（分页） · **响应 data** `List<ForecastModel>`

业绩预告（stock_forecast）—— 未来 1 个报告期业绩预测。

**用途**：事件驱动量化策略的高频信号源。关键字段 type（预增/略增/续盈/扭亏/预减/略减/续亏/首亏/不确定 9 类）+
pChangeMin/Max（净利润变动区间 %）+ 业绩变动原因摘要。

同一报告期可能多版本（首次 + 修正），返回时按 end_date DESC, ann_date DESC 排序。tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |
| `startDate` | 字符串 |  |  | 起始报告期，格式 `YYYYMMDD`（季末日，如 `"20240331"`）。可空。<br>不传时由 page/size 决定窗口（最近 N 期往前）。 |
| `endDate` | 字符串 |  |  | 结束报告期，格式 `YYYYMMDD`。可空。不传时取最新报告期。 |
| `reportType` | 字符串 |  |  | 报告类型。<br>- `"1"` —— 合并报表（默认 / 推荐，多数研究场景）<br>- `"2"` —— 母公司报表<br>- `"3"` —— 调整合并报表<br>- `"4"` —— 调整母公司报表<br>- ...更多详见 Tushare 字典<br>可空 = 不限报表类型（同一报告期可能多行）。LLM 一般传 `"1"`。 |

**响应 `data`**：数组，每个元素为 `ForecastModel` — 业绩预告模型（对应 PG 表 `stock_forecast`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码。 |
| `annDate` | 整数(int64) | 公告日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 报告期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `type` | 字符串 | 业绩预告类型：<br>- "预增"、"略增"、"续盈"、"扭亏"<br>- "预减"、"略减"、"续亏"、"首亏"<br>- "不确定" |
| `pChangeMin` | 数值(decimal) | 预告净利润变动幅度下限（%，可为负）。 |
| `pChangeMax` | 数值(decimal) | 预告净利润变动幅度上限（%）。 |
| `netProfitMin` | 数值(decimal) | 预告净利润下限（万元）。 |
| `netProfitMax` | 数值(decimal) | 预告净利润上限（万元）。 |
| `lastParentNet` | 数值(decimal) | 上年同期归母净利润（万元，对比基准）。 |
| `firstAnnDate` | 整数(int64) | 首次公告日（如本条是修正公告，原始公告日期）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `summary` | 字符串 | 业绩变动原因摘要（短句）。 |
| `changeReason` | 字符串 | 业绩变动原因（详细，可能为长文本）。 |

<a id="scope-stock-research"></a>

## `stock.research` — 券商研报 + 卖方评级 + 月度推荐

> 最低套餐：🔵 **plus**（含更高档）· 3 个端点

<a id="ep-stock-research-report"></a>

### `/openapi/v1/stock/research/report` — 券商研究报告（`stock_research_report`）。

**方法** GET/POST · **scope** `stock.research`（plus 起） · **请求 form** `ResearchQueryForm`（分页） · **响应 data** `List<ResearchReportModel>`

券商研究报告（`stock_research_report`）。

**用途**：跟踪机构覆盖情况、研报主题热度。`tsCode` 可空，
行业级 / 策略级研报的 `tsCode` 为空串（可按 `org`/日期范围检索）。

按 `trade_date DESC` 返回最新研报在前。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>三端点均可空（不传则按日期范围 / 月度返回）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `org` | 字符串 |  |  | 研究机构 / 券商名称过滤。可空。<br>report-rc 对应 `org_name`，broker-recommend 对应 `broker`，research/report 对应 `inst_csname`。 |
| `rating` | 字符串 |  |  | 评级过滤，仅 report-rc 端点使用：如 `"买入"` / `"增持"` / `"中性"`。可空。 |

**响应 `data`**：数组，每个元素为 `ResearchReportModel` — 券商研究报告 OpenAPI 模型（对应 PG 表 `stock_research_report`，Tushare `research_report` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 报告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 股票代码（行业研报可能为空字符串） |
| `title` | 字符串 | 报告标题 |
| `abstr` | 字符串 | 报告摘要 |
| `reportType` | 字符串 | 报告类型（如 公司研究 / 行业研究 / 策略报告） |
| `author` | 字符串 | 作者 |
| `name` | 字符串 | 股票 / 行业名称 |
| `instCsname` | 字符串 | 研究机构中文名 |
| `indName` | 字符串 | 行业名称 |
| `url` | 字符串 | 报告 URL（可点击查看 PDF / 详情） |

<a id="ep-stock-research-report-rc"></a>

### `/openapi/v1/stock/research/report-rc` — 券商盈利预测 + 评级 + 目标价（`stock_report_rc`）。

**方法** GET/POST · **scope** `stock.research`（plus 起） · **请求 form** `ResearchQueryForm`（分页） · **响应 data** `List<ReportRcModel>`

券商盈利预测 + 评级 + 目标价（`stock_report_rc`）。

**用途**：卖方一致预期跟踪，可做"卖方共识 vs 实际财报"对比、
"评级升降事件驱动策略"等。`rating` 可选过滤（如 `"买入"`）。

关键字段：`eps / pe / roe / maxPrice / minPrice / rating`。

按 `report_date DESC` 返回最近预测在前。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>三端点均可空（不传则按日期范围 / 月度返回）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `org` | 字符串 |  |  | 研究机构 / 券商名称过滤。可空。<br>report-rc 对应 `org_name`，broker-recommend 对应 `broker`，research/report 对应 `inst_csname`。 |
| `rating` | 字符串 |  |  | 评级过滤，仅 report-rc 端点使用：如 `"买入"` / `"增持"` / `"中性"`。可空。 |

**响应 `data`**：数组，每个元素为 `ReportRcModel` — 券商盈利预测 OpenAPI 模型（对应 PG 表 `stock_report_rc`，Tushare `report_rc` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `reportDate` | 整数(int64) | 报告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 股票名称 |
| `reportTitle` | 字符串 | 报告标题 |
| `reportType` | 字符串 | 报告类型 |
| `classify` | 字符串 | 分类 |
| `orgName` | 字符串 | 研究机构 |
| `authorName` | 字符串 | 作者 |
| `quarter` | 字符串 | 预测季度（如 `"2024Q4"`） |
| `opRt` | 数值(decimal) | 营业收入预测（亿元） |
| `opPr` | 数值(decimal) | 营业利润预测（亿元） |
| `tp` | 数值(decimal) | 利润总额预测（亿元） |
| `np` | 数值(decimal) | 净利润预测（亿元） |
| `eps` | 数值(decimal) | 每股收益预测（元） |
| `pe` | 数值(decimal) | 预测市盈率 |
| `rd` | 数值(decimal) | 股息率预测（%） |
| `roe` | 数值(decimal) | 预测 ROE（%） |
| `evEbitda` | 数值(decimal) | EV/EBITDA 估值倍数 |
| `rating` | 字符串 | 评级（买入 / 增持 / 中性 / 减持 / 卖出） |
| `maxPrice` | 数值(decimal) | 目标价上限 |
| `minPrice` | 数值(decimal) | 目标价下限 |
| `impDg` | 字符串 | 重要程度（A / B / C） |
| `createTime` | 字符串 | 发布时间字符串（Tushare 原样返回） |

<a id="ep-stock-research-broker-recommend"></a>

### `/openapi/v1/stock/research/broker-recommend` — 券商月度金股推荐（`stock_broker_recommend`）。

**方法** GET/POST · **scope** `stock.research`（plus 起） · **请求 form** `ResearchQueryForm`（分页） · **响应 data** `List<BrokerRecommendModel>`

券商月度金股推荐（`stock_broker_recommend`）。

**用途**：跟踪各大券商每月推荐的"金股"组合，做"金股共识度"分析
（同一月份多家券商共推的票）或回测"金股池"超额收益。

`startDate` / `endDate` 自动截取前 6 位转 YYYYMM 与 DB 的 `month` 列比对。

`org` 用于按券商名称过滤。按 `month DESC` 返回最近月份在前。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>三端点均可空（不传则按日期范围 / 月度返回）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `org` | 字符串 |  |  | 研究机构 / 券商名称过滤。可空。<br>report-rc 对应 `org_name`，broker-recommend 对应 `broker`，research/report 对应 `inst_csname`。 |
| `rating` | 字符串 |  |  | 评级过滤，仅 report-rc 端点使用：如 `"买入"` / `"增持"` / `"中性"`。可空。 |

**响应 `data`**：数组，每个元素为 `BrokerRecommendModel` — 券商月度金股 OpenAPI 模型（对应 PG 表 `stock_broker_recommend`，Tushare `broker_recommend` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 推荐月度 YYYYMM |
| `broker` | 字符串 | 推荐券商 |
| `tsCode` | 字符串 | 推荐股票代码（带交易所后缀） |
| `name` | 字符串 | 股票名称 |

<a id="scope-stock-shareholder"></a>

## `stock.shareholder` — 股东持仓、机构持仓、流通股东、增减持、港股通持股

> 最低套餐：🔵 **plus**（含更高档）· 9 个端点

<a id="ep-stock-shareholder-holder-find-stocks"></a>

### `/openapi/v1/stock/shareholder/holder/find-stocks` — 通过股东名反查持仓股票列表（支持多名联合查询）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `FindStocksByHoldersForm`（不分页） · **响应 data** `List<StockBaseInfoModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `holders` | 数组<字符串> | ✅ |  | 股东名列表（中文）。**必填**。<br>**多名是交集**：返回"每个股东都持有"的票（不是并集）。<br>**LIKE 模糊匹配**：可写简称（如 `"中央汇金"` 可命中全称）。<br>**示例**：<br>```<br>["社保基金"]                  // 单名模糊：所有名字含"社保基金"的组合<br>["社保基金", "中央汇金"]      // 交集：两类股东共同持有的票<br>``` |
| `endDate` | 字符串 | ✅ |  | 报告期**下界**，格式 `YYYYMMDD`（容错 `YYYY-MM-DD`）。**必填**。<br>语义是 `end_date >= endDate`（**不是**"截止日"）：查最新持仓传最近季末日<br>（如 `"20260331"`）；想看更久历史传更早日期。缺失/格式错 → code=2 参数异常。 |

**响应 `data`**：数组，每个元素为 `StockBaseInfoModel` — 股票公司基本信息（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"` / `"000001.SZ"` / `"832149.BJ"`。 |
| `symbol` | 字符串 | 纯数字股票代码（不带交易所后缀），如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"` / `"中国平安"`。 |
| `area` | 字符串 | 注册地（省 / 直辖市），如 `"贵州"` / `"北京"` / `"广东"`。 |
| `industry` | 字符串 | 所属行业（口径同申万），如 `"白酒"` / `"保险"` / `"半导体"`。 |
| `cnSpell` | 字符串 | 公司名称拼音首字母，如贵州茅台 = `"GZMT"`。可用于按拼音搜索。 |
| `market` | 字符串 | 市场板块名：`"主板"` / `"创业板"` / `"科创板"` / `"北交所"`。 |
| `listDate` | 整数(int64) | 上市日期（Date 对象，JSON 序列化为时间戳）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `listDateStr` | 字符串 | 上市日期格式化字符串 `"YYYYMMDD"`（如 `"19990601"` = 1999 年 6 月 1 日）。<br>给前端展示用，比 `listDate` 更易读。 |
| `actName` | 字符串 | 实际控制人姓名 / 机构名（如 `"国资委"` / `"马化腾"`）。可能为空。 |
| `actEntType` | 字符串 | 实控人类型：`"G"`（国企）/ `"P"`（私企）/ `"F"`（外资）等。可能为空。 |
| `exchange` | 字符串 | 交易所代码：`"SSE"`（上交所）/ `"SZSE"`（深交所）/ `"BSE"`（北交所）。 |
| `currType` | 字符串 | 计价币种：`"CNY"`（人民币）/ `"HKD"`（港币）/ `"USD"`（美元）等。 |
| `listStatus` | 字符串 | 上市状态：`"L"`（在市）/ `"D"`（已退市）/ `"P"`（暂停上市）。 |
| `delistDate` | 整数(int64) | 退市日期（Date 对象）。在市股票为 null。 （JSON 为 Unix epoch 毫秒时间戳） |
| `delistDateStr` | 字符串 | 退市日期格式化字符串 `"YYYYMMDD"`。在市股票为 null。 |
| `isHs` | 字符串 | 是否沪深港通标的：`"H"`（沪股通）/ `"S"`（深股通）/ `"N"`（不是）。 |
| `enName` | 字符串 | 公司英文名（如有）。 |
| `fullName` | 字符串 | 公司中文全称，如 `"贵州茅台酒股份有限公司"`。 |

<a id="ep-stock-shareholder-holder-holdings"></a>

### `/openapi/v1/stock/shareholder/holder/holdings` — 某股东在指定报告期的全量持仓明细（个股 + 持股数 + 比例）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `SelectShareholderByHolderForm`（不分页） · **响应 data** `List<StockShareholderHoldingModel>`

某股东在指定报告期的全量持仓明细（个股 + 持股数 + 比例）。
`calAvgPrice=1` 时附加均价计算。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `holder` | 字符串 | ✅ |  | 股东名（中文，**精确匹配全称**，与 find-stocks 的模糊匹配不同）。**必填**。<br>支持英文逗号分隔多个（并集 IN 查询）。<br>例如 `"中央汇金资产管理有限责任公司"` / `"社保基金一零一组合,社保基金一零八组合"`。<br>全称可从 find-stocks 结果或 `classify/list` 字典获得。 |
| `endDate` | 字符串 | ✅ |  | 报告期**下界**，格式 `YYYYMMDD`（容错 `YYYY-MM-DD`）。**必填**。<br>语义是 `end_date >= endDate`（**不是**"截止日"）。缺失/格式错 → code=2 参数异常。 |
| `calAvgPrice` | 整数 |  |  | 是否计算均价。<br>- `0` —— 不计算均价（默认，速度快）<br>- `1` —— 计算均价（基于报告期内 K 线，耗时增加） |

**响应 `data`**：数组，每个元素为 `StockShareholderHoldingModel` — 股东持仓明细响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tsCodeName` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `annDate` | 整数(int64) | 公告日期。 （输出格式 `yyyy-MM-dd`） |
| `endDate` | 整数(int64) | 报告期截止日（季末日）。 （输出格式 `yyyy-MM-dd`） |
| `holderName` | 字符串 | 股东中文名（如 `"中央汇金资产管理有限责任公司"` / `"社保基金一零一组合"`）。 |
| `holdAmount` | 字符串 | 持股数量（万股，字符串以避免精度问题）。 |
| `holdRatio` | 字符串 | 占总股本比例（%）。`"5.00"` 表示 5%。 |
| `holdFloatRatio` | 字符串 | 占流通股本比例（%）。一般比 `holdRatio` 更高。 |
| `holdChange` | 字符串 | 持股变动数量（万股）。<br>- 正数 —— 增持<br>- 负数 —— 减持<br>- `"0"` —— 持仓未变<br>- 空 —— 新进 / 退出（与上一报告期对比） |
| `holderType` | 字符串 | 股东类型代码。<br>- `"G"` —— 国资<br>- `"P"` —— 个人<br>- `"C"` —— 公司<br>- `"F"` —— 境外 |
| `holderCategory` | 字符串 | 股东类别（中文细分）。<br>例如 `"社保"` / `"汇金"` / `"公募基金"` / `"私募基金"` / `"QFII"` / `"险资"` / `"信托"`。 |
| `averagePrice` | 字符串 | 报告期内平均买入成本估算（元，字符串）。<br>仅当请求 `calAvgPrice=1` 时才有值；基于该报告期内 K 线均价反推。 |

<a id="ep-stock-shareholder-classify-list"></a>

### `/openapi/v1/stock/shareholder/classify/list` — 股东类别分组目录（用于 holder filter 字典）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<StockShareholderClassifyGroupedModel>`

股东类别分组目录（用于 holder filter 字典）。无入参。

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：数组，每个元素为 `StockShareholderClassifyGroupedModel` — 股东类别字典（按一级类别分组）：一级类别 → 其下二级类别集合。

| 字段 | 类型 | 说明 |
|---|---|---|
| `firstClassify` | 字符串 | 股东一级类别（如 "基金" / "券商" / "保险"）。 |
| `secondClassifyList` | 数组<字符串> | 该一级类别下的二级类别名称集合。 |

<a id="ep-stock-shareholder-ccass-hold"></a>

### `/openapi/v1/stock/shareholder/ccass-hold` — CCASS 持股统计（按股票汇总）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `HkConnectQueryForm`（分页） · **响应 data** `List<CcassHoldModel>`

CCASS 持股统计（按股票汇总）。

对应 PG 表 `stock_ccass_hold`，反映港资 / 国际机构对单只港股的整体集中度。

tsCode 必填（带 .HK 后缀）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"00700.HK"`。<br>ccass-hold / ccass-detail / hk-hold 必填；其他端点可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `type` | 字符串 |  |  | 类型过滤，仅 hsgt-list 端点使用：`HK_SZ`（深港通入港）/ `SZ_HK`（港通入深）/ `HK_SH` / `SH_HK`。可空。 |
| `exchange` | 字符串 |  |  | 交易所过滤，仅 hk-hold 端点使用：`SH` / `SZ` / `HK`。可空。 |

**响应 `data`**：数组，每个元素为 `CcassHoldModel` — CCASS 持股统计（中央结算系统按股票汇总）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码（带 .HK 后缀） |
| `name` | 字符串 | 股票名称 |
| `shareholding` | 数值(decimal) | CCASS 总持股量（股） |
| `holdNums` | 整数 | 参与持股的 CCASS 机构数量 |
| `holdRatio` | 数值(decimal) | 占已发行股份 / A+H 股百分比（%） |

<a id="ep-stock-shareholder-ccass-detail"></a>

### `/openapi/v1/stock/shareholder/ccass-detail` — CCASS 持股明细（按机构维度展开）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `HkConnectQueryForm`（分页） · **响应 data** `List<CcassHoldDetailModel>`

CCASS 持股明细（按机构维度展开）。

对应 PG 表 `stock_ccass_hold_detail`。同 (tradeDate, tsCode) 多行，每行一个机构。

tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"00700.HK"`。<br>ccass-hold / ccass-detail / hk-hold 必填；其他端点可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `type` | 字符串 |  |  | 类型过滤，仅 hsgt-list 端点使用：`HK_SZ`（深港通入港）/ `SZ_HK`（港通入深）/ `HK_SH` / `SH_HK`。可空。 |
| `exchange` | 字符串 |  |  | 交易所过滤，仅 hk-hold 端点使用：`SH` / `SZ` / `HK`。可空。 |

**响应 `data`**：数组，每个元素为 `CcassHoldDetailModel` — CCASS 持股明细（按机构维度展开）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `name` | 字符串 | 股票名称 |
| `colParticipantId` | 字符串 | 参与者编号（CCASS 内部唯一 ID） |
| `colParticipantName` | 字符串 | 参与者名称（机构名，如 "HSBC NOMINEES (HONG KONG) LIMITED"） |
| `colShareholding` | 数值(decimal) | 该机构持股量（股） |
| `colShareholdingPercent` | 数值(decimal) | 该机构占已发行股份百分比（%） |

<a id="ep-stock-shareholder-hk-hold"></a>

### `/openapi/v1/stock/shareholder/hk-hold` — 沪深港通持股明细（北向 / 南向资金对个股的持仓）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `HkConnectQueryForm`（分页） · **响应 data** `List<HkHoldModel>`

沪深港通持股明细（北向 / 南向资金对个股的持仓）。

对应 PG 表 `stock_hk_hold`。exchange = SH/SZ 时为北向持 A 股；exchange = HK 时为南向持港股。

tsCode 必填，可选 exchange 过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"00700.HK"`。<br>ccass-hold / ccass-detail / hk-hold 必填；其他端点可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `type` | 字符串 |  |  | 类型过滤，仅 hsgt-list 端点使用：`HK_SZ`（深港通入港）/ `SZ_HK`（港通入深）/ `HK_SH` / `SH_HK`。可空。 |
| `exchange` | 字符串 |  |  | 交易所过滤，仅 hk-hold 端点使用：`SH` / `SZ` / `HK`。可空。 |

**响应 `data`**：数组，每个元素为 `HkHoldModel` — 沪深港通持股明细（北向 / 南向资金对 A 股或港股的持仓）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `code` | 字符串 | 原始代码（无后缀） |
| `name` | 字符串 | 股票名称 |
| `vol` | 数值(decimal) | 持股数量（股） |
| `ratio` | 数值(decimal) | 持股占总股本比例（%） |
| `exchange` | 字符串 | 交易所类型：`SH` / `SZ` / `HK` |

<a id="ep-stock-shareholder-hsgt-list"></a>

### `/openapi/v1/stock/shareholder/hsgt-list` — 沪深港通可交易股票名单（4 通道：HK_SH/HK_SZ/SH_HK/SZ_HK）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `HkConnectQueryForm`（分页） · **响应 data** `List<HsgtListModel>`

沪深港通可交易股票名单（4 通道：HK_SH/HK_SZ/SH_HK/SZ_HK）。

对应 PG 表 `stock_hsgt_list`。判断"该股是否被纳入沪股通 / 深股通 / 港股通"。

tsCode 可选；可选 type 过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"00700.HK"`。<br>ccass-hold / ccass-detail / hk-hold 必填；其他端点可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `type` | 字符串 |  |  | 类型过滤，仅 hsgt-list 端点使用：`HK_SZ`（深港通入港）/ `SZ_HK`（港通入深）/ `HK_SH` / `SH_HK`。可空。 |
| `exchange` | 字符串 |  |  | 交易所过滤，仅 hk-hold 端点使用：`SH` / `SZ` / `HK`。可空。 |

**响应 `data`**：数组，每个元素为 `HsgtListModel` — 沪深港通可交易股票名单 —— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日（名单更新日期） （JSON 为 Unix epoch 毫秒时间戳） |
| `type` | 字符串 | 类型：HK_SZ / SZ_HK / HK_SH / SH_HK |
| `name` | 字符串 | 股票名称 |
| `typeName` | 字符串 | 类型中文名（如"深股通"/"港股通"） |

<a id="ep-stock-shareholder-ggt-daily"></a>

### `/openapi/v1/stock/shareholder/ggt-daily` — 港股通每日成交统计（市场级，无 tsCode）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `HkConnectQueryForm`（分页） · **响应 data** `List<GgtDailyModel>`

港股通每日成交统计（市场级，无 tsCode）。

对应 PG 表 `stock_ggt_daily`。`buyAmount - sellAmount` = 当日南向净流入。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"00700.HK"`。<br>ccass-hold / ccass-detail / hk-hold 必填；其他端点可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `type` | 字符串 |  |  | 类型过滤，仅 hsgt-list 端点使用：`HK_SZ`（深港通入港）/ `SZ_HK`（港通入深）/ `HK_SH` / `SH_HK`。可空。 |
| `exchange` | 字符串 |  |  | 交易所过滤，仅 hk-hold 端点使用：`SH` / `SZ` / `HK`。可空。 |

**响应 `data`**：数组，每个元素为 `GgtDailyModel` — 港股通每日成交统计（市场级聚合）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `buyAmount` | 数值(decimal) | 当日总买入成交金额（亿元） |
| `buyVolume` | 数值(decimal) | 当日总买入成交笔数 |
| `sellAmount` | 数值(decimal) | 当日总卖出成交金额（亿元） |
| `sellVolume` | 数值(decimal) | 当日总卖出成交笔数 |

<a id="ep-stock-shareholder-ggt-monthly"></a>

### `/openapi/v1/stock/shareholder/ggt-monthly` — 港股通每月成交统计（市场级，无 tsCode）。

**方法** GET/POST · **scope** `stock.shareholder`（plus 起） · **请求 form** `HkConnectQueryForm`（分页） · **响应 data** `List<GgtMonthlyModel>`

港股通每月成交统计（市场级，无 tsCode）。

对应 PG 表 `stock_ggt_monthly`。`startDate`/`endDate` 自动取前 6 位转 YYYYMM。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"` / `"00700.HK"`。<br>ccass-hold / ccass-detail / hk-hold 必填；其他端点可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `type` | 字符串 |  |  | 类型过滤，仅 hsgt-list 端点使用：`HK_SZ`（深港通入港）/ `SZ_HK`（港通入深）/ `HK_SH` / `SH_HK`。可空。 |
| `exchange` | 字符串 |  |  | 交易所过滤，仅 hk-hold 端点使用：`SH` / `SZ` / `HK`。可空。 |

**响应 `data`**：数组，每个元素为 `GgtMonthlyModel` — 港股通每月成交统计（市场级聚合）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 月份，`YYYYMM` 字符串 |
| `dayBuyAmt` | 数值(decimal) | 当月日均买入成交金额 |
| `dayBuyVol` | 数值(decimal) | 当月日均买入成交笔数 |
| `daySellAmt` | 数值(decimal) | 当月日均卖出成交金额 |
| `daySellVol` | 数值(decimal) | 当月日均卖出成交笔数 |
| `totalBuyAmt` | 数值(decimal) | 当月总买入金额 |
| `totalBuyVol` | 数值(decimal) | 当月总买入笔数 |
| `totalSellAmt` | 数值(decimal) | 当月总卖出金额 |
| `totalSellVol` | 数值(decimal) | 当月总卖出笔数 |

<a id="scope-stock-plate"></a>

## `stock.plate` — 板块/概念/行业分类（东财 DC / 申万 SW / 同花顺 THS / 通达信 TDX / 中信 CI / 开盘啦 KPL）+ 成分股 + 板块行情

> 最低套餐：🟣 **pro**（含更高档）· 15 个端点

<a id="ep-stock-market-hot-rank"></a>

### `/openapi/v1/stock/market/hot-rank` — 东财热榜（dc_hot）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<HotRankModel>`

东财热榜（dc_hot）。data_type 区分股票 / 板块 / 概念热榜。
tradeDate 或 tsCode 至少传一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `HotRankModel` — 东财热榜（对应 stock_dc_hot）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `dataType` | 字符串 | 数据类型：`"1"` 股票热榜 / `"2"` 板块热榜 / `"3"` 概念热榜。 |
| `tsCode` | 字符串 | 标的代码（股票为 ts_code，板块 / 概念为各自代码）。 |
| `tsName` | 字符串 | 标的中文名（股票名 / 板块名 / 概念名）。 |
| `rankNum` | 整数 | 当日热榜排名，从 1 起（1 = 最热）。 |
| `pctChange` | 数值(decimal) | 当日涨跌幅（%）。 |
| `currentPrice` | 数值(decimal) | 当前价（股票为收盘价，板块 / 概念为指数）。 |
| `concept` | 字符串 | 概念标签（如热门 AI 个股可能标 `"ChatGPT,人工智能"`）。 |
| `rankReason` | 字符串 | 上榜原因（中文，如 `"连续涨停"` / `"成交活跃"`）。 |
| `hot` | 数值(decimal) | 热度值（数值越大热度越高，是排名依据）。 |
| `rankTime` | 字符串 | 排名时间（精确到分钟，如 `"2026-04-30 14:30:00"`）。 |

<a id="ep-stock-market-ths-concept"></a>

### `/openapi/v1/stock/market/ths-concept` — 同花顺概念成分股。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<ThsMemberModel>`

同花顺概念成分股。tsCode 是概念代码（如 885589.TI），dataType 字段承载 code（成分股代码）。
两者至少传一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `ThsMemberModel` — 同花顺概念成分股模型（对应 stock_ths_member）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 概念代码 |
| `code` | 字符串 | 成分股代码 |
| `name` | 字符串 | 成分股名称 |
| `weight` | 数值(decimal) | 权重 % |
| `inDate` | 字符串 | 入选日期 |
| `outDate` | 字符串 | 退出日期（在板内为空） |
| `isNew` | 字符串 | 是否新进 Y/N |

<a id="ep-stock-market-plate"></a>

### `/openapi/v1/stock/market/plate` — 板块列表（涨跌幅 / 资金净流入）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求参数** 无 · **响应 data** `List<StockDcPlateInfoModel>`

板块列表（涨跌幅 / 资金净流入）。
不带筛选参数；返回当前活跃板块快照。

**响应 `data`**：数组，每个元素为 `StockDcPlateInfoModel`

| 字段 | 类型 | 说明 |
|---|---|---|
| `leadingName` | 字符串 | 领涨股票名称 |
| `leadingCode` | 字符串 | 领涨股票代码 |
| `leadingPct` | 数值(decimal) | 领涨股涨跌幅 |
| `totalMv` | 数值(decimal) | 板块总市值 |
| `turnoverRate` | 数值(decimal) | 换手率 |
| `upNum` | 整数 | 上涨家数 |
| `downNum` | 整数 | 下跌家数 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `contentType` | 字符串 | 内容类型 |
| `tsCode` | 字符串 | 股票代码 |
| `name` | 字符串 | 股票名称 |
| `pctChange` | 数值(decimal) | 涨跌幅 |
| `close` | 数值(decimal) | 收盘价 |
| `netAmount` | 数值(decimal) | 主力（特大单与大单合计）净额（元）。正数表示净流入，负数表示净流出。 |
| `netAmountRate` | 数值(decimal) | 主力（特大单与大单合计）净流入占比（%）。 |
| `buyElgAmount` | 数值(decimal) | 特大单净额（元）。正数表示净流入，负数表示净流出。 |
| `buyElgAmountRate` | 数值(decimal) | 特大单净流入占比（%）。 |
| `buyLgAmount` | 数值(decimal) | 大单净额（元）。正数表示净流入，负数表示净流出。 |
| `buyLgAmountRate` | 数值(decimal) | 大单净流入占比（%）。 |
| `buyMdAmount` | 数值(decimal) | 中单净额（元）。正数表示净流入，负数表示净流出。 |
| `buyMdAmountRate` | 数值(decimal) | 中单净流入占比（%）。 |
| `buySmAmount` | 数值(decimal) | 小单净额（元）。正数表示净流入，负数表示净流出。 |
| `buySmAmountRate` | 数值(decimal) | 小单净流入占比（%）。 |
| `buySmAmountStock` | 字符串 | 小单买入股票 |
| `rankNum` | 整数 | 排名 |

<a id="ep-stock-market-plate-list"></a>

### `/openapi/v1/stock/market/plate/list` — 板块详情时间序列（按日期 + 类型）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `StockDcPlateListForm`（分页） · **响应 data** `List<StockDcPlateModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `type` | 字符串 |  |  | 板块类型（东财分类）。<br>- `"概念"` —— 概念板块（如新能源车 / AI）<br>- `"行业"` —— 行业板块（如半导体 / 银行）<br>- `"地域"` —— 地域板块（如广东 / 江苏） |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。<br>可空。不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `StockDcPlateModel` — 板块行情聚合数据响应模型（东财口径）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `totalMv` | 数值(decimal) | 板块总市值（万元）。 |
| `turnoverRate` | 数值(decimal) | 板块换手率（%）。 |
| `upNum` | 整数 | 板块成分股中当日上涨的家数。 |
| `downNum` | 整数 | 板块成分股中当日下跌的家数。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `contentType` | 字符串 | 板块类型：`"概念"` / `"行业"` / `"地域"`。 |
| `tsCode` | 字符串 | 板块代码（东财口径），如 `"BK0475.DC"`（带 .DC 后缀）（半导体）。 |
| `name` | 字符串 | 板块中文名，如 `"半导体"` / `"新能源车"`。 |
| `pctChange` | 数值(decimal) | 板块当日涨跌幅（%）。 |
| `close` | 数值(decimal) | 板块当日收盘指数。 |
| `netAmount` | 数值(decimal) | 主力（特大单与大单合计）净额（元）。正数表示净流入，负数表示净流出。 |
| `netAmountRate` | 数值(decimal) | 板块净流入率（%）= netAmount / 板块总成交额 × 100。 |
| `rankNum` | 整数 | 当日板块排名（按 pctChange 降序，1 = 涨幅最大）。 |

<a id="ep-stock-market-plate-stocks-indicator"></a>

### `/openapi/v1/stock/market/plate/stocks-indicator` — 板块成分股估值快照。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `StockDcPlateForm`（不分页） · **响应 data** `List<StockIndicatorModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `code` | 字符串 |  |  | 板块代码（东财口径）。<br>**示例**：<br>- `"BK0475.DC"` —— 半导体板块（⚠️ 必须带 `.DC` 后缀，与 plate/list 返回的 tsCode 一致；裸 BK0475 查不到）<br>- `"BK0420.DC"` —— 新能源车板块<br>由 `/openapi/v1/stock/market/plate/list` 返回的 `code` 字段提供。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。<br>可空。不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `StockIndicatorModel` — 估值与市场指标快照（响应模型）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `symbol` | 字符串 | 纯数字股票代码，如 `"600519"`。 |
| `name` | 字符串 | 股票中文简称，如 `"贵州茅台"`。 |
| `tradeDate` | 整数(int64) | 数据所属交易日。 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `turnoverRate` | 数值(decimal) | 换手率（%）= 当日成交量 / 流通股本 × 100。 |
| `turnoverRateF` | 数值(decimal) | 自由流通换手率（%）= 当日成交量 / 自由流通股本 × 100。一般比 `turnoverRate` 更高。 |
| `volumeRatio` | 数值(decimal) | 量比 = 当日成交量 / 近 5 日平均成交量。`> 1` 表示放量，`> 2` 显著放量。 |
| `pe` | 数值(decimal) | 静态市盈率：股价 / 上一年度 EPS。 |
| `peTtm` | 数值(decimal) | 滚动市盈率：股价 / 最近 4 个季度 EPS（最常用）。 |
| `pb` | 数值(decimal) | 市净率：股价 / 每股净资产。 |
| `ps` | 数值(decimal) | 静态市销率：股价 / 上一年度 EPS_revenue。 |
| `psTtm` | 数值(decimal) | 滚动市销率：股价 / 最近 4 个季度营收（更平滑）。 |
| `dvRatio` | 数值(decimal) | 静态股息率（%）= 上一年度每股分红 / 股价 × 100。 |
| `dvTtm` | 数值(decimal) | 滚动股息率（%）= 最近 4 个季度每股分红 / 股价 × 100。 |
| `totalShare` | 数值(decimal) | 总股本（万股）。 |
| `floatShare` | 数值(decimal) | 流通股本（万股）。 |
| `freeShare` | 数值(decimal) | 自由流通股本（万股）。剔除限售 / 高管 / 国资等长期不流通部分。 |
| `totalMv` | 数值(decimal) | 总市值（万元）= 总股本 × 当日收盘价。 |
| `circMv` | 数值(decimal) | 流通市值（万元）= 流通股本 × 当日收盘价。 |
| `limitStatus` | 整数 | 涨跌停状态。<br>- `0` —— 普通<br>- `1` —— 涨停<br>- `2` —— 跌停<br>- `3` —— 一字涨停（开盘即涨停）<br>- `4` —— 一字跌停<br>具体编码以后端 `com.common.enums.LimitStatus` 为准。 |
| `roe` | 数值(decimal) | 净资产收益率（%，最近一期）。`> 15%` 普遍认为是优秀。 |
| `chg` | 数值(decimal) | 涨跌额（元）= close - preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅（%）。 |
| `roeDate` | 整数(int64) | ROE 数据所属报告期日（季末日期，如 `2026-03-31`）。 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-market-plates-by-stock"></a>

### `/openapi/v1/stock/market/plates-by-stock` — 个股所属板块反查（一只股票挂在哪些板块 / 概念下）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `StockPlatesByStockForm`（不分页） · **响应 data** `List<StockPlateOfStockModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `conCode` | 字符串 | ✅ |  | 成分股代码（带交易所后缀），如 `"600519.SH"`。**必填**。<br>注意字段名是 `conCode`（constituent code，成分股代码）而不是 `tsCode`。 |

**响应 `data`**：数组，每个元素为 `StockPlateOfStockModel` — 个股所属板块响应模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `plateCode` | 字符串 | 板块代码 |
| `plateName` | 字符串 | 板块名称 |
| `contentType` | 字符串 | 板块类型：行业/概念/地域 |
| `pctChange` | 数值(decimal) | 板块涨跌幅(%) |
| `close` | 数值(decimal) | 板块收盘价 |
| `totalMv` | 数值(decimal) | 板块总市值(万) |
| `turnoverRate` | 数值(decimal) | 板块换手率(%) |
| `upNum` | 整数 | 板块上涨个股数 |
| `downNum` | 整数 | 板块下跌个股数 |

<a id="ep-stock-market-ths-index"></a>

### `/openapi/v1/stock/market/ths-index` — 同花顺行业 / 概念板块列表（`stock_ths_index`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<ThsIndexModel>`

同花顺行业 / 概念板块列表（`stock_ths_index`）。无 trade_date 字段，可按 type / nameKeyword 过滤。
类型枚举：N=概念 / I=行业 / R=地域 / S=同花顺特色 / ST=风格 / TH=主题 / BB=宽基。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `ThsIndexModel` — 同花顺行业概念板块（ths_index）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 板块代码（如 885589.TI） |
| `name` | 字符串 | 板块名称 |
| `count` | 整数 | 成分股数量 |
| `exchange` | 字符串 | 交易所（A=A股 / HK=港股 / US=美股） |
| `listDate` | 整数(int64) | 上市日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `type` | 字符串 | 类型（N=概念 / I=行业 / R=地域 / S=同花顺特色 / ST=风格 / TH=主题 / BB=宽基） |

<a id="ep-stock-market-ths-daily"></a>

### `/openapi/v1/stock/market/ths-daily` — 同花顺板块日行情（`stock_ths_daily`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<ThsDailyModel>`

同花顺板块日行情（`stock_ths_daily`）。可按 tsCode（板块代码）+ 日期范围过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `ThsDailyModel` — 同花顺概念 / 行业指数日行情（ths_daily）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 板块代码 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `avgPrice` | 数值(decimal) | 平均价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅(%) |
| `vol` | 数值(decimal) | 成交量 |
| `turnoverRate` | 数值(decimal) | 换手率(%) |
| `totalMv` | 数值(decimal) | 总市值（万元） |
| `floatMv` | 数值(decimal) | 流通市值（万元） |

<a id="ep-stock-market-ths-hot"></a>

### `/openapi/v1/stock/market/ths-hot` — 同花顺 App 热榜（`stock_ths_hot`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<ThsHotModel>`

同花顺 App 热榜（`stock_ths_hot`）。dataType 区分热股 / 概念 / 热基。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `ThsHotModel` — 同花顺 App 热榜（ths_hot）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `dataType` | 字符串 | 数据类型（热股 / 概念 / 热基 ...） |
| `tsCode` | 字符串 | 股票 / 概念代码 |
| `tsName` | 字符串 | 股票 / 概念名称 |
| `rank` | 整数 | 排名 |
| `pctChange` | 数值(decimal) | 涨跌幅(%) |
| `currentPrice` | 数值(decimal) | 最新价格 |
| `concept` | 字符串 | 关联概念 |
| `rankReason` | 字符串 | 上榜解读 |
| `hot` | 数值(decimal) | 热度值 |
| `rankTime` | 字符串 | 排行榜时间 |

<a id="ep-stock-market-tdx-index"></a>

### `/openapi/v1/stock/market/tdx-index` — 通达信板块基础信息（`stock_tdx_index`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<TdxIndexModel>`

通达信板块基础信息（`stock_tdx_index`）。dataType 承载 idx_type 板块类型。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `TdxIndexModel` — 通达信板块基础信息（tdx_index）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 板块代码 |
| `name` | 字符串 | 板块名称 |
| `idxType` | 字符串 | 板块类型 |
| `idxCount` | 整数 | 成分股数量 |
| `totalShare` | 数值(decimal) | 总股本 |
| `floatShare` | 数值(decimal) | 流通股本 |
| `totalMv` | 数值(decimal) | 总市值 |
| `floatMv` | 数值(decimal) | 流通市值 |

<a id="ep-stock-market-tdx-daily"></a>

### `/openapi/v1/stock/market/tdx-daily` — 通达信板块日行情（`stock_tdx_daily`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<TdxDailyModel>`

通达信板块日行情（`stock_tdx_daily`）。约 36 列宽表，含价量 / 涨跌停 / 区间动量 / 北向资金。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `TdxDailyModel` — 通达信板块日行情（tdx_daily）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 板块代码 |
| `close` | 数值(decimal) | 收盘价 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅(%) |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `volRatio` | 数值(decimal) | 量比 |
| `turnoverRate` | 数值(decimal) | 换手率(%) |
| `swing` | 数值(decimal) | 振幅(%) |
| `upNum` | 整数 | 上涨家数 |
| `downNum` | 整数 | 下跌家数 |
| `limitUpNum` | 整数 | 涨停家数 |
| `limitDownNum` | 整数 | 跌停家数 |
| `luDays` | 整数 | 连板天数 |
| `return3Day` | 数值(decimal) | 3 日涨幅(%) |
| `return5Day` | 数值(decimal) | 5 日涨幅(%) |
| `return10Day` | 数值(decimal) | 10 日涨幅(%) |
| `return20Day` | 数值(decimal) | 20 日涨幅(%) |
| `return60Day` | 数值(decimal) | 60 日涨幅(%) |
| `mtd` | 数值(decimal) | 月初至今涨幅(%) |
| `ytd` | 数值(decimal) | 年初至今涨幅(%) |
| `return1Year` | 数值(decimal) | 一年涨幅(%) |
| `floatMv` | 数值(decimal) | 流通市值 |
| `abTotalMv` | 数值(decimal) | AB 股总市值 |
| `floatShare` | 数值(decimal) | 流通股本 |
| `totalShare` | 数值(decimal) | 总股本 |
| `bmBuyNet` | 数值(decimal) | 北向资金净买入额 |
| `bmBuyRatio` | 数值(decimal) | 北向资金买入占比(%) |
| `bmNet` | 数值(decimal) | 北向资金净流入 |
| `bmRatio` | 数值(decimal) | 北向资金流入占比(%) |

<a id="ep-stock-market-tdx-member"></a>

### `/openapi/v1/stock/market/tdx-member` — 通达信板块成分股（`stock_tdx_member`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<TdxMemberModel>`

通达信板块成分股（`stock_tdx_member`）。tsCode 是板块代码。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `TdxMemberModel` — 通达信板块成分（tdx_member）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 板块代码 |
| `conCode` | 字符串 | 成分股代码 |
| `conName` | 字符串 | 成分股名称 |

<a id="ep-stock-market-ci-daily"></a>

### `/openapi/v1/stock/market/ci-daily` — 中信行业指数日行情（`stock_ci_daily`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<CiDailyModel>`

中信行业指数日行情（`stock_ci_daily`）。中信一级 / 二级 / 三级行业指数共用此表。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `CiDailyModel` — 中信行业指数日行情（ci_daily）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 中信行业指数代码 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅(%) |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |

<a id="ep-stock-market-ci-index-member"></a>

### `/openapi/v1/stock/market/ci-index-member` — 中信行业成分（`stock_ci_index_member`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<CiIndexMemberModel>`

中信行业成分（`stock_ci_index_member`）。tsCode 个股代码反查三级行业归属；dataType 承载 isNew 过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `CiIndexMemberModel` — 中信行业成分（ci_index_member）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `l1Code` | 字符串 | 一级行业代码 |
| `l1Name` | 字符串 | 一级行业名称 |
| `l2Code` | 字符串 | 二级行业代码 |
| `l2Name` | 字符串 | 二级行业名称 |
| `l3Code` | 字符串 | 三级行业代码 |
| `l3Name` | 字符串 | 三级行业名称 |
| `tsCode` | 字符串 | 股票代码 |
| `name` | 字符串 | 股票名称 |
| `inDate` | 整数(int64) | 纳入日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `outDate` | 整数(int64) | 剔除日期（可空） （JSON 为 Unix epoch 毫秒时间戳） |
| `isNew` | 字符串 | 是否最新成份（Y/N） |

<a id="ep-stock-market-kpl-concept-cons"></a>

### `/openapi/v1/stock/market/kpl-concept-cons` — 开盘啦题材成分（`stock_kpl_concept_cons`）。

**方法** GET/POST · **scope** `stock.plate`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<KplConceptConsModel>`

开盘啦题材成分（`stock_kpl_concept_cons`）。tsCode 题材代码，nameKeyword 承载个股代码反查。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `KplConceptConsModel` — 开盘啦题材成分（kpl_concept_cons）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 题材代码 |
| `name` | 字符串 | 题材名称 |
| `conCode` | 字符串 | 个股代码 |
| `conName` | 字符串 | 个股名称 |
| `description` | 字符串 | 题材描述 |
| `hotNum` | 整数 | 人气值 |

<a id="scope-stock-lhb"></a>

## `stock.lhb` — 龙虎榜（上榜清单/单股详情）+ 机构席位 + 券商营业部 + 游资名录/明细 + 开盘啦榜单

> 最低套餐：🟣 **pro**（含更高档）· 8 个端点

<a id="ep-stock-market-hm-list"></a>

### `/openapi/v1/stock/market/hm-list` — 游资名录（hm_list）。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<HmListModel>`

游资名录（hm_list）。仅按 nameKeyword 模糊搜索。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `HmListModel` — 游资名录模型（对应 stock_hm_list）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | 字符串 | 游资名称 |
| `description` | 字符串 | 描述 |
| `orgs` | 字符串 | 关联机构 |

<a id="ep-stock-market-kpl-list"></a>

### `/openapi/v1/stock/market/kpl-list` — 开盘啦榜单（kpl_list）。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<KplListModel>`

开盘啦榜单（kpl_list）。dataType 字段承载 tag（榜单类型）。
tradeDate 或 tsCode 至少传一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `KplListModel` — 开盘啦榜单模型（对应 stock_kpl_list）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `name` | 字符串 | 股票中文简称。 |
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `luTime` | 字符串 | 首次涨停时间，格式 `HH:mm:ss`（如 `"09:32:15"`）。 |
| `ldTime` | 字符串 | 跌停时间 |
| `openTime` | 字符串 | 开板时间 |
| `lastTime` | 字符串 | 最后封板时间 |
| `luDesc` | 字符串 | 涨停原因 |
| `tag` | 字符串 | 榜单类型（涨停 / 炸板 / 连板 等） |
| `theme` | 字符串 | 题材 |
| `netChange` | 数值(decimal) | 净额 |
| `bidAmount` | 数值(decimal) | 封单金额 |
| `status` | 字符串 | 状态 |
| `upDays` | 整数 | 连板天数 |

<a id="ep-stock-market-institution-trading"></a>

### `/openapi/v1/stock/market/institution-trading` — 龙虎榜机构席位明细（与 kpl/lhb 互补）。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<InstitutionTradingModel>`

龙虎榜机构席位明细（与 kpl/lhb 互补）。tsCode 或 tradeDate 至少一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `InstitutionTradingModel` — 龙虎榜机构席位明细（stock_institution_trading_list_records）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `tsCode` | 字符串 | TS代码 |
| `buy` | 数值(decimal) | 买入额（元） |
| `buyRate` | 数值(decimal) | 买额占比（%） |
| `sell` | 数值(decimal) | 卖出额（元） |
| `sellRate` | 数值(decimal) | 卖出占总成交比例 |
| `netBuy` | 数值(decimal) | 净成交额（元） |
| `side` | 整数 | 1=买方机构 / 2=卖方机构 |
| `reason` | 字符串 | 上榜原因（如 "日涨幅偏离值达 7%"） |

> 其中 6 个字段源码未写注释，说明补自 Tushare 接口 `top_inst` 的同名列。

<a id="ep-stock-market-broker-trade"></a>

### `/openapi/v1/stock/market/broker-trade` — 龙虎榜券商营业部明细。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<BrokerTradeModel>`

龙虎榜券商营业部明细。tsCode 或 tradeDate 至少一个；nameKeyword 用于按营业部模糊匹配。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `BrokerTradeModel` — 龙虎榜券商营业部明细（stock_broker_trade_detail）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `tsCode` | 字符串 | TS代码 |
| `exalter` | 字符串 | 营业部名称 |
| `buy` | 数值(decimal) | 买入额（元） |
| `buyRate` | 数值(decimal) | 买入占总成交比例 |
| `sell` | 数值(decimal) | 卖出额（元） |
| `sellRate` | 数值(decimal) | 卖出占总成交比例 |
| `netBuy` | 数值(decimal) | 净成交额（元） |
| `side` | 整数 | 1=买方 / 2=卖方 |
| `reason` | 字符串 | 上榜理由 |

> 其中 8 个字段源码未写注释，说明补自 Tushare 接口 `top_inst` 的同名列。

<a id="ep-stock-market-lhb-latest-dates"></a>

### `/openapi/v1/stock/market/lhb/latest-dates` — 龙虎榜最新可用日期列表。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `OpenApiBaseForm`（不分页） · **响应 data** `List<String>`

**请求参数**：无（body 传 `{}` 或不传）

**响应 `data`**：`List<String>`（字符串数组）

<a id="ep-stock-market-lhb-list"></a>

### `/openapi/v1/stock/market/lhb/list` — 按日期拉龙虎榜上榜股票清单。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `StockLhbStockListForm`（不分页） · **响应 data** `List<StockLhbStockModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tradeDate` | 字符串 | ✅ |  | 龙虎榜交易日，格式 `YYYYMMDD`（如 `"20260430"`）。**必填**。<br>用 `/openapi/v1/stock/market/lhb/latest-dates` 获取近期 LHB 日期列表（不一定每天都有 LHB）。 |

**响应 `data`**：数组，每个元素为 `StockLhbStockModel` — 龙虎榜股票模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `name` | 字符串 | 股票名称 |
| `pctChange` | 数值(decimal) | 涨跌幅 |

<a id="ep-stock-market-lhb-details"></a>

### `/openapi/v1/stock/market/lhb/details` — 龙虎榜单股详情（按日期 + 股票代码）。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `StockLhbDateForm`（不分页） · **响应 data** `List<StockLhbDetailModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tradeDate` | 字符串 | ✅ |  | 龙虎榜交易日，格式 `YYYYMMDD`（如 `"20260430"`）。**必填**。<br>用 `/openapi/v1/stock/market/lhb/latest-dates` 获取近期 LHB 日期列表。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |

**响应 `data`**：数组，每个元素为 `StockLhbDetailModel` — 龙虎榜席位明细响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | 整数(int64) | 内部主键，调用方一般忽略。 |
| `tradeDate` | 整数(int64) | 龙虎榜交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `exalter` | 字符串 | 席位名称。<br>**常见类型**：<br>- 机构：`"机构专用"`<br>- 游资营业部：`"中信证券股份有限公司北京呼家楼营业部"`（赵老哥常用）/ `"国泰君安证券股份有限公司上海江苏路营业部"`（章建平常用）<br>- 沪深港通：`"深股通专用"` / `"沪股通专用"`<br>可与 `/openapi/v1/stock/market/hm-list` 的游资名录交叉匹配识别游资身份。 |
| `buy` | 数值(decimal) | 买入金额（元）。 |
| `buyRate` | 数值(decimal) | 买入金额占当日成交额比例（%）。 |
| `sell` | 数值(decimal) | 卖出金额（元）。 |
| `sellRate` | 数值(decimal) | 卖出金额占当日成交额比例（%）。 |
| `netBuy` | 数值(decimal) | 净买入额（元）= buy − sell。<br>`> 0` 净买入，`< 0` 净卖出。绝对值越大主力意图越明确。 |
| `side` | 字符串 | 买卖方向：`"B"`（买方）/ `"S"`（卖方）。<br>表示该席位主要在买还是在卖（虽然 buy/sell 都可能 > 0）。 |
| `reason` | 字符串 | 上榜原因（中文，由交易所披露）。<br>**常见原因**：<br>- `"日涨幅偏离值达7%的证券"` —— 涨幅触发<br>- `"日跌幅偏离值达-7%的证券"` —— 跌幅触发<br>- `"日换手率达20%的证券"` —— 换手率触发<br>- `"连续三个交易日内，涨幅偏离值累计达20%的证券"` —— 连板触发 |

<a id="ep-stock-market-hm-detail"></a>

### `/openapi/v1/stock/market/hm-detail` — 游资交易明细（`stock_hm_detail`）。

**方法** GET/POST · **scope** `stock.lhb`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<HmDetailModel>`

游资交易明细（`stock_hm_detail`）。nameKeyword 模糊匹配 hm_name（游资名）。
与 /hm-list（仅游资名册）互补。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `HmDetailModel` — 游资交易每日明细（hm_detail）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `tsName` | 字符串 | 股票名称 |
| `buyAmount` | 数值(decimal) | 买入金额 |
| `sellAmount` | 数值(decimal) | 卖出金额 |
| `netAmount` | 数值(decimal) | 净买卖额 |
| `hmName` | 字符串 | 游资名称 |
| `hmOrgs` | 字符串 | 关联机构（营业部 / 席位） |
| `tag` | 字符串 | 游资标签 |

<a id="scope-stock-moneyflow"></a>

## `stock.moneyflow` — 个股资金流（东财/Tushare 多口径）+ 板块资金流 + 板块连续净流入 + 北向/沪深港通资金

> 最低套餐：🟣 **pro**（含更高档）· 7 个端点

<a id="ep-stock-market-hsgt-top10"></a>

### `/openapi/v1/stock/market/hsgt-top10` — 沪深股通十大成交股。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<HsgtTop10Model>`

沪深股通十大成交股。dataType 字段承载 marketType（1 沪股通 / 3 深股通 / 2 港股通沪 / 4 港股通深）。
tradeDate 或 tsCode 至少传一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `HsgtTop10Model` — 沪深股通十大成交股模型（对应 stock_hsgt_top10）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `name` | 字符串 | 股票中文简称。 |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `chg` | 数值(decimal) | 当日涨跌幅（%）。 |
| `rankNum` | 整数 | 当日 top10 中的排名，1~10。 |
| `marketType` | 字符串 | 市场类型：<br>- `"1"` —— 沪股通（北向，外资买 A 股沪市）<br>- `"3"` —— 深股通（北向，外资买 A 股深市）<br>- `"2"` —— 港股通（沪，南向，A 股资金买港股）<br>- `"4"` —— 港股通（深，南向） |
| `amount` | 数值(decimal) | 当日通过通道的总成交额（元）= buy + sell。 |
| `netAmount` | 数值(decimal) | 净流入额（元）= buy − sell。`> 0` 净买入（外资看好），`< 0` 净卖出。 |
| `buy` | 数值(decimal) | 通过通道买入额（元）。 |
| `sell` | 数值(decimal) | 通过通道卖出额（元）。 |

<a id="ep-stock-market-hsgt-moneyflow"></a>

### `/openapi/v1/stock/market/hsgt-moneyflow` — 沪深港通资金流向汇总（北向 / 南向每日总额）。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<HsgtMoneyflowModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `HsgtMoneyflowModel` — 沪深港通资金流向汇总模型（对应 stock_moneyflow_hsgt）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `ggtSs` | 数值(decimal) | 港股通（沪） |
| `ggtSz` | 数值(decimal) | 港股通（深） |
| `hgt` | 数值(decimal) | 沪股通 |
| `sgt` | 数值(decimal) | 深股通 |
| `northMoney` | 数值(decimal) | 北向资金净流入 |
| `southMoney` | 数值(decimal) | 南向资金净流入 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `moneyflow_hsgt` 的同名列。

<a id="ep-stock-market-moneyflow-dc"></a>

### `/openapi/v1/stock/market/moneyflow-dc` — 个股资金流（东方财富口径）。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<MoneyflowDcModel>`

个股资金流（东方财富口径）。tsCode 必填；按金额分超大单 / 大单 / 中单 / 小单。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `MoneyflowDcModel` — 个股资金流向（东方财富口径，stock_moneyflow_dc）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `name` | 字符串 | 股票中文简称。 |
| `pctChange` | 数值(decimal) | 涨跌幅（%）。 |
| `close` | 数值(decimal) | 当日收盘价（元）。 |
| `netAmount` | 数值(decimal) | 主力净流入金额（万元）。`> 0` 主力净买入。 |
| `netAmountRate` | 数值(decimal) | 主力净流入占当日总成交比例（%）。 |
| `buyElgAmount` | 数值(decimal) | 超大单（订单 ≥ 100 万）净流入（万元）。 |
| `buyElgAmountRate` | 数值(decimal) | 超大单净流入占比（%）。 |
| `buyLgAmount` | 数值(decimal) | 大单（20~100 万）净流入（万元）。 |
| `buyLgAmountRate` | 数值(decimal) | 大单净流入占比（%）。 |
| `buyMdAmount` | 数值(decimal) | 中单（4~20 万）净流入（万元）。 |
| `buyMdAmountRate` | 数值(decimal) | 中单净流入占比（%）。 |
| `buySmAmount` | 数值(decimal) | 小单（< 4 万）净流入（万元）。 |
| `buySmAmountRate` | 数值(decimal) | 小单净流入占比（%）。 |

<a id="ep-stock-market-mainboard"></a>

### `/openapi/v1/stock/market/mainboard` — 大盘整体行情 + 资金流（沪深合并）。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<MainboardMarketDataModel>`

大盘整体行情 + 资金流（沪深合并）。需 tradeDate 或 startDate/endDate 至少一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `MainboardMarketDataModel` — 大盘整体行情 + 资金流（stock_dc_mainboard_market_data）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `closeSh` | 数值(decimal) | 上证综指收盘点位。 |
| `pctChangeSh` | 数值(decimal) | 上证综指当日涨跌幅（%）。 |
| `closeSz` | 数值(decimal) | 深证成指收盘点位。 |
| `pctChangeSz` | 数值(decimal) | 深证成指当日涨跌幅（%）。 |
| `netAmount` | 数值(decimal) | 全市场主力净流入（亿元）。`> 0` 主力净买入。 |
| `netAmountRate` | 数值(decimal) | 主力净流入占当日总成交比例（%）。 |
| `buyElgAmount` | 数值(decimal) | 超大单（订单 ≥ 100 万）净买入（亿元）。 |
| `buyElgAmountRate` | 数值(decimal) | 超大单占比（%）。 |
| `buyLgAmount` | 数值(decimal) | 大单（20~100 万）净买入（亿元）。 |
| `buyLgAmountRate` | 数值(decimal) | 大单占比（%）。 |
| `buyMdAmount` | 数值(decimal) | 中单（4~20 万）净买入（亿元）。 |
| `buyMdAmountRate` | 数值(decimal) | 中单占比（%）。 |
| `buySmAmount` | 数值(decimal) | 小单（< 4 万）净买入（亿元）。 |
| `buySmAmountRate` | 数值(decimal) | 小单占比（%）。 |

<a id="ep-stock-market-moneyflow"></a>

### `/openapi/v1/stock/market/moneyflow` — 个股资金流向（近 N 天，按金额分大单 / 中单 / 小单）。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockMoneyFlowForm`（分页） · **响应 data** `List<StockMoneyFlowModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 股票代码（带交易所后缀），如 `"600519.SH"`。**必填**。 |

**响应 `data`**：数组，每个元素为 `StockMoneyFlowModel` — 个股资金流向响应模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `tradeDate` | 字符串 | 交易日期 yyyyMMdd |
| `buySmAmount` | 数值(decimal) | 小单买入金额(万) |
| `sellSmAmount` | 数值(decimal) | 小单卖出金额(万) |
| `buyMdAmount` | 数值(decimal) | 中单买入金额(万) |
| `sellMdAmount` | 数值(decimal) | 中单卖出金额(万) |
| `buyLgAmount` | 数值(decimal) | 大单买入金额(万) |
| `sellLgAmount` | 数值(decimal) | 大单卖出金额(万) |
| `buyElgAmount` | 数值(decimal) | 超大单买入金额(万) |
| `sellElgAmount` | 数值(decimal) | 超大单卖出金额(万) |
| `netMfAmount` | 数值(decimal) | 净流入金额(万) |
| `tradeCount` | 整数(int64) | 成交笔数 |
| `mainForceNetInflow` | 数值(decimal) | 主力净流入(大单+超大单)(万) |
| `retailNetInflow` | 数值(decimal) | 散户净流入(小单+中单)(万) |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `moneyflow` 的同名列。

<a id="ep-stock-market-plate-cash-flow"></a>

### `/openapi/v1/stock/market/plate/cash-flow` — 板块资金流（按内容类型 + 排序）。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockDcPlateMarketCashFlowForm`（分页） · **响应 data** `List<StockDcPlateMarketCashFlowModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 板块代码（可选）。传了就只返回这个板块当日资金流；不传则按 `contentType` 全榜。<br>**示例**：`"BK0475.DC"`（半导体，⚠️ 带 `.DC` 后缀）。取 `/openapi/v1/stock/market/plate/list` 返回的 `tsCode` 字段原样传。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空，不传时取最新交易日。 |
| `contentType` | 字符串 |  |  | 内容类型：`"概念"` / `"行业"` / `"地域"`。<br>不传时默认 `"概念"`。 |
| `netInflowAndPctChangeGtZero` | 布尔 |  |  | 是否仅返回"净流入 且 涨跌幅 > 0"的板块（量价齐升的强势板块）。<br>`true` = 过滤；`false` 或 null = 不过滤，返回全部。 |

**响应 `data`**：数组，每个元素为 `StockDcPlateMarketCashFlowModel` — 东财板块资金流（按四档订单拆分净额）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | 整数(int64) | 内部主键，调用方一般忽略。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `contentType` | 字符串 | 板块类型：`"概念"` / `"行业"` / `"地域"`。 |
| `tsCode` | 字符串 | 板块代码（东财口径），如 `"BK0475.DC"`（带 .DC 后缀）。 |
| `name` | 字符串 | 板块中文名，如 `"半导体"`。 |
| `pctChange` | 数值(decimal) | 板块当日涨跌幅（%）。 |
| `close` | 数值(decimal) | 板块当日收盘指数。 |
| `netAmount` | 数值(decimal) | 主力（特大单与大单合计）净额（元）。正数表示净流入，负数表示净流出。 |
| `netAmountRate` | 数值(decimal) | 净流入占比（%）= netAmount / 当日总成交额 × 100。 |
| `buyElgAmount` | 数值(decimal) | 特大单净额（元）。正数表示净流入，负数表示净流出。订单金额 ≥ 100 万。 |
| `buyElgAmountRate` | 数值(decimal) | 特大单净流入占比（%）。 |
| `buyLgAmount` | 数值(decimal) | 大单净额（元）。正数表示净流入，负数表示净流出。订单金额 20 万 ~ 100 万。 |
| `buyLgAmountRate` | 数值(decimal) | 大单净流入占比（%）。 |
| `buyMdAmount` | 数值(decimal) | 中单净额（元）。正数表示净流入，负数表示净流出。订单金额 4 万 ~ 20 万。 |
| `buyMdAmountRate` | 数值(decimal) | 中单净流入占比（%）。 |
| `buySmAmount` | 数值(decimal) | 小单净额（元）。正数表示净流入，负数表示净流出。订单金额 < 4 万。 |
| `buySmAmountRate` | 数值(decimal) | 小单净流入占比（%）。 |
| `buySmAmountStock` | 字符串 | 板块龙头股代码（小单跟风最热的成分股，可能为 ts_code 或简称）。 |
| `rankNum` | 整数 | 当日板块排名（1 = 净流入最大）。 |

<a id="ep-stock-market-plate-continue-net"></a>

### `/openapi/v1/stock/market/plate/continue-net` — 板块连续净流入榜（lastDate 持续天数 + 累计净流入 + 日均流入）。

**方法** GET/POST · **scope** `stock.moneyflow`（pro 起） · **请求 form** `StockDcPlateContinueNetAmountForm`（不分页） · **响应 data** `List<StockDcPlateContinueNetAmountModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `continueNum` | 整数 |  |  | 连续天数。例如 `5` = 找近 5 个交易日**每日都净流入**的板块。<br>常用 `3` / `5` / `10`。 |
| `type` | 字符串 |  |  | 板块类型：`"概念"` / `"行业"` / `"地域"`。 |

**响应 `data`**：数组，每个元素为 `StockDcPlateContinueNetAmountModel` — 板块连续净流入响应模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 板块代码（东财口径），如 `"BK0475.DC"`（带 .DC 后缀）。 |
| `name` | 字符串 | 板块中文名，如 `"半导体"` / `"新能源车"`。 |
| `lastDate` | 整数(int64) | 最新一个净流入日（连续段的右端点）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `amount` | 数值(decimal) | 连续 N 日累计净流入总额（万元）。 |
| `avgAmount` | 数值(decimal) | 连续 N 日的日均净流入额（万元）= amount / N。 |

<a id="scope-stock-sentiment"></a>

## `stock.sentiment` — 热度榜/股吧排名/新闻情绪 + 筹码 cyq + 涨跌停连板天梯 + ST 警示 + 集合竞价 + 大宗交易 + 备用行情 + 放量突破

> 最低套餐：🟣 **pro**（含更高档）· 15 个端点

<a id="ep-stock-market-limit-analysis"></a>

### `/openapi/v1/stock/market/limit-analysis` — 涨跌停分析。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<LimitAnalysisModel>`

涨跌停分析。limitStat（U 涨停 / D 跌停 / Z 炸板）+ limit_times（连板天数）+ open_times（开板次数）。
tradeDate 或 tsCode 至少传一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `LimitAnalysisModel` — 涨跌停分析模型（对应 stock_limit_analysis）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `name` | 字符串 | 股票中文简称。 |
| `industry` | 字符串 | 所属申万行业，如 `"白酒"` / `"半导体"`。 |
| `close` | 数值(decimal) | 当日收盘价（元）。涨停时 close = preClose × (1 + 涨停幅度)。 |
| `pctChg` | 数值(decimal) | 当日涨跌幅（%）。涨停一般为 +10% / +20%（创 / 科创板）/ +30%（北交所）。 |
| `swing` | 数值(decimal) | 振幅（%）= (high − low) / preClose × 100。 |
| `amount` | 数值(decimal) | 成交额 |
| `limitAmount` | 数值(decimal) | 涨停成交额 |
| `floatMv` | 数值(decimal) | 流通市值 |
| `totalMv` | 数值(decimal) | 总市值 |
| `turnoverRatio` | 数值(decimal) | 换手率 |
| `fdAmount` | 数值(decimal) | 封单金额 |
| `firstTime` | 字符串 | 首次涨停时间 |
| `lastTime` | 字符串 | 最后涨停时间 |
| `openTimes` | 整数 | 开板次数 |
| `upStat` | 字符串 | N天N板（如 "3天3板"） |
| `limitTimes` | 整数 | 连板次数 |
| `limitStat` | 字符串 | 涨跌停状态：U / D / Z |

<a id="ep-stock-market-block-trade"></a>

### `/openapi/v1/stock/market/block-trade` — 大宗交易（block trade）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<BlockTradeModel>`

大宗交易（block trade）。tsCode 必填；按交易日范围过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `BlockTradeModel` — 大宗交易模型（对应 stock_block_trade）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `tradeDate` | 字符串 | 交易日历 |
| `price` | 数值(decimal) | 成交价格 |
| `vol` | 数值(decimal) | 成交量（万股） |
| `amount` | 数值(decimal) | 成交金额（万元） |
| `buyer` | 字符串 | 买方机构 |
| `seller` | 字符串 | 卖方机构 |

> 其中 2 个字段源码未写注释，说明补自 Tushare 接口 `block_trade` 的同名列。

<a id="ep-stock-market-auction-open"></a>

### `/openapi/v1/stock/market/auction-open` — 开盘集合竞价（盘前情绪）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<AuctionOpenModel>`

开盘集合竞价（盘前情绪）。tsCode / tradeDate / 日期范围至少一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `AuctionOpenModel` — 开盘集合竞价模型（对应 stock_auction_open）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `name` | 字符串 | 股票中文简称。 |
| `openPrice` | 数值(decimal) | 开盘价（元，9:25 开盘集合竞价决定）。 |
| `preClose` | 数值(decimal) | 昨收价 |
| `pctChange` | 数值(decimal) | 较昨收涨跌幅 % |
| `vol` | 数值(decimal) | 开盘成交量 |
| `amount` | 数值(decimal) | 开盘成交额 |
| `preVol` | 数值(decimal) | 昨日成交量（用于对比量比） |

<a id="ep-stock-market-cyq-perf"></a>

### `/openapi/v1/stock/market/cyq-perf` — 每日筹码胜率（cyq）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<CyqPerfModel>`

每日筹码胜率（cyq）。winner_rate / 5%~95% 分位成本 / 加权均价。
tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `CyqPerfModel` — 每日筹码胜率模型（对应 stock_cyq_perf）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `tradeDate` | 字符串 | 交易日期 |
| `hisLow` | 数值(decimal) | 历史最低价 |
| `hisHigh` | 数值(decimal) | 历史最高价 |
| `cost5pct` | 数值(decimal) | 5% 分位成本 |
| `cost15pct` | 数值(decimal) | 15% 分位成本 |
| `cost50pct` | 数值(decimal) | 50% 分位成本（中位数） |
| `cost85pct` | 数值(decimal) | 85% 分位成本 |
| `cost95pct` | 数值(decimal) | 95% 分位成本 |
| `weightAvg` | 数值(decimal) | 加权平均成本 |
| `winnerRate` | 数值(decimal) | 胜率（盈利筹码占比 %） |

<a id="ep-stock-market-auction-close"></a>

### `/openapi/v1/stock/market/auction-close` — 收盘集合竞价（15:00）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<AuctionCloseModel>`

收盘集合竞价（15:00）。tsCode 或 tradeDate 至少一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `AuctionCloseModel` — 收盘集合竞价（stock_auction_close）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `tradeDate` | 字符串 | 交易日期，格式 `YYYYMMDD`。 |
| `name` | 字符串 | 股票中文简称。 |
| `closePrice` | 数值(decimal) | 收盘竞价决定的收盘价（元）。 |
| `preClose` | 数值(decimal) | 昨日收盘价（元）。 |
| `pctChange` | 数值(decimal) | 较昨收涨跌幅（%）。 |
| `vol` | 数值(decimal) | 集合竞价成交量（手）。 |
| `amount` | 数值(decimal) | 集合竞价成交额（千元）。 |

<a id="ep-stock-market-guba-rank"></a>

### `/openapi/v1/stock/market/guba-rank` — 东财股吧排名（关注度榜单 / 个股历史）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<GubaRankModel>`

东财股吧排名（关注度榜单 / 个股历史）。tsCode 或 tradeDate 至少一个。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `GubaRankModel` — 东方财富股吧人气排名（stock_dc_guba_rank）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `tsCode` | 字符串 | 股票代码 |
| `currentRank` | 整数 | 当日排名（数字越小越靠前） |
| `rankChange` | 整数 | 排名变动（正值 = 上升） |

<a id="ep-stock-market-news-sentiment"></a>

### `/openapi/v1/stock/market/news-sentiment` — 新闻日度情绪聚合（全市场）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `StockMarketQueryForm`（分页） · **响应 data** `List<NewsSentimentModel>`

新闻日度情绪聚合（全市场）。startDate/endDate 区间筛选。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票代码（带交易所后缀），如 `"600519.SH"`。<br>cyq-perf / block-trade / auction-open / auction-close / ths-concept / moneyflow-dc 等"针对单只票"的端点使用。 |
| `tradeDate` | 字符串 |  |  | 交易日期，格式 `YYYYMMDD`（如 `"20260430"`）。可空。<br>hot-rank / limit-analysis / hsgt-top10 / kpl-list / mainboard / guba-rank 等"按日切片"端点使用。<br>不传时取最新交易日。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。<br>block-trade / hsgt-moneyflow / moneyflow-dc 等"按时间序列"端点使用。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。<br>同 `startDate`，配套使用。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配关键字（中文）。<br>hm-list（游资名录搜索，如 `"宁波派"` / `"赵老哥"`）/ kpl-list（按概念名搜）使用。 |
| `dataType` | 字符串 |  |  | 子分类标识（含义因端点而异）：<br>- **hot-rank（dc_hot）**：`"1"` 股票热榜 / `"2"` 板块热榜<br>- **hsgt-top10**：`"1"` 沪股通 / `"2"` 深股通 / `"3"` 港股通<br>- **cyq-perf**：`"D"` 日 / `"W"` 周 / `"M"` 月 |
| `limitStat` | 字符串 |  |  | 涨跌停状态过滤（仅 limit-analysis 端点用）。<br>- `"U"` —— 涨停<br>- `"D"` —— 跌停<br>- 空 —— 不过滤 |

**响应 `data`**：数组，每个元素为 `NewsSentimentModel` — 新闻日度情绪聚合（stock_news_daily_sentiment）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `totalNewsCount` | 整数 | 当日新闻总数 |
| `positiveCount` | 整数 | 正面新闻数 |
| `negativeCount` | 整数 | 负面新闻数 |
| `avgSentimentScore` | 数值(decimal) | 平均情绪分（-1 ~ 1） |
| `newsVolumeMa5` | 数值(decimal) | 5 日平均新闻量 |
| `newsSurgeRatio` | 数值(decimal) | 新闻激增比（当日 / MA5） |
| `srcDiversity` | 整数 | 来源多样性 |

<a id="ep-stock-market-volume-breakout"></a>

### `/openapi/v1/stock/market/volume-breakout` — 实时放量上涨突破信号。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求参数** 无 · **响应 data** `List<VolumeBreakoutSignal>`

实时放量上涨突破信号。
注意是 GET 端点（无 body）。

**响应 `data`**：数组，每个元素为 `VolumeBreakoutSignal` — 放量上涨信号

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 (tsCode格式，如600000.SH) |
| `name` | 字符串 | 股票名称 |
| `price` | 数值(decimal) | 最新价 |
| `pctChange` | 数值(decimal) | 涨跌幅(%) |
| `deltaVol` | 数值(decimal) | 本分钟增量成交量(股) |
| `avgVol` | 数值 | 历史同期平均成交量(股) |
| `deltaAmount` | 数值(decimal) | 本分钟增量成交额(元) |
| `avgAmount` | 数值 | 历史同期平均成交额(元) |
| `volumeRatio` | 数值 | 量比 (deltaVol / avgVol) |
| `time` | 字符串 | 信号时间 |

<a id="ep-stock-market-limit-step"></a>

### `/openapi/v1/stock/market/limit-step` — 涨停股票连板天梯（`stock_limit_step`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<LimitStepModel>`

涨停股票连板天梯（`stock_limit_step`）。nums 为连扳数（字符串 "2"/"3"/...）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `LimitStepModel` — 涨停股票连板天梯（limit_step）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `name` | 字符串 | 股票名称 |
| `nums` | 字符串 | 连扳数 |

<a id="ep-stock-market-limit-cpt-list"></a>

### `/openapi/v1/stock/market/limit-cpt-list` — 涨停最强板块统计（`stock_limit_cpt_list`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<LimitCptListModel>`

涨停最强板块统计（`stock_limit_cpt_list`）。upStat 是连涨梯队（如 "5/3/2"）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `LimitCptListModel` — 涨停最强板块统计（limit_cpt_list）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | 板块代码 |
| `name` | 字符串 | 板块名称 |
| `days` | 整数 | 上榜天数 |
| `upStat` | 字符串 | 连涨梯队（如 "5/3/2"） |
| `consNums` | 整数 | 连扳数量 |
| `upNums` | 整数 | 涨停数量 |
| `pctChg` | 数值(decimal) | 涨跌幅(%) |
| `rank` | 字符串 | 板块热度排名 |

<a id="ep-stock-market-cyq-chips"></a>

### `/openapi/v1/stock/market/cyq-chips` — 每日筹码分布明细（`stock_cyq_chips`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<CyqChipsModel>`

每日筹码分布明细（`stock_cyq_chips`）。tsCode 必填，缺失返回空。
与 /cyq-perf（性能聚合指标）互补。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `CyqChipsModel` — 每日筹码分布明细（cyq_chips）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `price` | 数值(decimal) | 价格档位 |
| `percent` | 数值(decimal) | 价位占比(%) |

<a id="ep-stock-market-st-daily"></a>

### `/openapi/v1/stock/market/st-daily` — ST 股票每日列表（`stock_st_daily`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<StDailyModel>`

ST 股票每日列表（`stock_st_daily`）。dataType 承载 type 过滤（*ST / ST / NST 等）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `StDailyModel` — ST 股票每日列表（stock_st）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `name` | 字符串 | 股票名称 |
| `type` | 字符串 | ST 类型 |
| `typeName` | 字符串 | ST 类型名称 |

<a id="ep-stock-market-st-warning"></a>

### `/openapi/v1/stock/market/st-warning` — ST 风险警示事件（`stock_st_warning`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<StWarningModel>`

ST 风险警示事件（`stock_st_warning`）。事件型（pubDate 公告 / impDate 实施）。
dataType 承载 stType；startDate/endDate 按公告日期过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `StWarningModel` — ST 风险警示事件（st）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `name` | 字符串 | 证券名称 |
| `pubDate` | 整数(int64) | 公告日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `impDate` | 整数(int64) | 实施日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `stType` | 字符串 | ST 类型 |
| `stReason` | 字符串 | ST 原因 |
| `stExplain` | 字符串 | ST 说明 |

<a id="ep-stock-market-bak-basic"></a>

### `/openapi/v1/stock/market/bak-basic` — 备用基础数据（`stock_bak_basic`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<BakBasicModel>`

备用基础数据（`stock_bak_basic`）。每日股票基础快照（含估值 / 财务 / 股本 / 股东户数）。
dataType 承载 industry 过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `BakBasicModel` — 备用基础数据（bak_basic）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `tsCode` | 字符串 | TS 代码 |
| `name` | 字符串 | 股票名称 |
| `industry` | 字符串 | 所属行业 |
| `area` | 字符串 | 所属区域 |
| `pe` | 数值(decimal) | 市盈率 |
| `floatShare` | 数值(decimal) | 流通股本（万股） |
| `totalShare` | 数值(decimal) | 总股本（万股） |
| `totalAssets` | 数值(decimal) | 总资产（万元） |
| `liquidAssets` | 数值(decimal) | 流动资产（万元） |
| `fixedAssets` | 数值(decimal) | 固定资产（万元） |
| `reserved` | 数值(decimal) | 公积金（万元） |
| `reservedPershare` | 数值(decimal) | 每股公积金 |
| `eps` | 数值(decimal) | 每股收益 |
| `bvps` | 数值(decimal) | 每股净资产 |
| `pb` | 数值(decimal) | 市净率 |
| `listDate` | 整数(int64) | 上市日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `undp` | 数值(decimal) | 未分配利润（万元） |
| `perUndp` | 数值(decimal) | 每股未分配利润 |
| `revYoy` | 数值(decimal) | 营收同比(%) |
| `profitYoy` | 数值(decimal) | 净利润同比(%) |
| `gpr` | 数值(decimal) | 毛利率 |
| `npr` | 数值(decimal) | 净利率 |
| `holderNum` | 整数 | 股东户数 |

<a id="ep-stock-market-bak-daily"></a>

### `/openapi/v1/stock/market/bak-daily` — 备用行情（`stock_bak_daily`）。

**方法** GET/POST · **scope** `stock.sentiment`（pro 起） · **请求 form** `MarketExtQueryForm`（分页） · **响应 data** `List<BakDailyModel>`

备用行情（`stock_bak_daily`）。扩展字段：振幅 / 活跃度 / 区间动量 / 平均换手。
dataType 承载 industry 过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 股票 / 板块 / 概念代码，如 `"600519.SH"` / `"885589.TI"`。可空。 |
| `tradeDate` | 字符串 |  |  | 单日交易日，`YYYYMMDD`。可空（与 startDate/endDate 互斥优先）。 |
| `startDate` | 字符串 |  |  | 起始交易日，`YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束交易日，`YYYYMMDD`。可空。 |
| `dataType` | 字符串 |  |  | 数据类型 / 板块类型（如 ths-hot 的 data_type、tdx-index 的 idx_type、st-daily 的 type、bak-basic 的 industry）。可空。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊关键字（如 hm-name 游资名、ths-index/tdx-index name 模糊匹配、ci 一级行业名 l1Name 等）。可空。 |

**响应 `data`**：数组，每个元素为 `BakDailyModel` — 备用行情（bak_daily）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 股票名称 |
| `pctChange` | 数值(decimal) | 涨跌幅(%) |
| `close` | 数值(decimal) | 收盘价 |
| `change` | 数值(decimal) | 涨跌额 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `volRatio` | 数值(decimal) | 量比 |
| `turnOver` | 数值(decimal) | 换手率(%) |
| `swing` | 数值(decimal) | 振幅(%) |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `selling` | 数值(decimal) | 内盘成交额 |
| `buying` | 数值(decimal) | 外盘成交额 |
| `totalShare` | 数值(decimal) | 总股本（万股） |
| `floatShare` | 数值(decimal) | 流通股本（万股） |
| `pe` | 数值(decimal) | 市盈率 |
| `industry` | 字符串 | 所属行业 |
| `area` | 字符串 | 所属区域 |
| `floatMv` | 数值(decimal) | 流通市值 |
| `totalMv` | 数值(decimal) | 总市值 |
| `avgPrice` | 数值(decimal) | 均价 |
| `strength` | 数值(decimal) | 强弱度 |
| `activity` | 数值(decimal) | 活跃度 |
| `avgTurnover` | 数值(decimal) | 平均换手率 |
| `attack` | 数值(decimal) | 攻击波(%) |
| `interval3` | 数值(decimal) | 近 3 月涨幅(%) |
| `interval6` | 数值(decimal) | 近 6 月涨幅(%) |

<a id="scope-stock-hk"></a>

## `stock.hk` — 港股基础 / 日线 / 复权 / 财务 / 指标 / AH 比价

> 最低套餐：🟡 **max**（含更高档）· 10 个端点

<a id="ep-stock-hk-basic"></a>

### `/openapi/v1/stock/hk/basic` — 港股基础信息（`stock_hk_basic`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkBasicModel>`

港股基础信息（`stock_hk_basic`）。

`tsCode` 可空（列全市场），可选 `listStatus` 过滤（`L` 上市 / `D` 退市）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkBasicModel` — 港股基础信息 OpenAPI 模型（对应 PG 表 `stock_hk_basic`，Tushare `hk_basic` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码（如 `00700.HK`） |
| `name` | 字符串 | 股票简称 |
| `fullname` | 字符串 | 公司全称 |
| `enname` | 字符串 | 英文名称 |
| `cnSpell` | 字符串 | 拼音简称 |
| `market` | 字符串 | 市场类别（主板 / 创业板） |
| `listStatus` | 字符串 | 上市状态 `L` 上市 / `D` 退市 / `P` 暂停 |
| `listDate` | 整数(int64) | 上市日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `delistDate` | 整数(int64) | 退市日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `tradeUnit` | 数值(decimal) | 交易单位（手） |
| `isin` | 字符串 | ISIN 代码 |
| `currType` | 字符串 | 货币代码（`HKD` / `USD` 等） |

<a id="ep-stock-hk-tradecal"></a>

### `/openapi/v1/stock/hk/tradecal` — 港股交易日历（`stock_hk_tradecal`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkTradecalModel>`

港股交易日历（`stock_hk_tradecal`）。

用途：判断港股是否交易日、计算上一/下一交易日。`startDate` / `endDate` 可空。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkTradecalModel` — 港股交易日历 OpenAPI 模型（对应 PG 表 `stock_hk_tradecal`，Tushare `hk_tradecal` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `calDate` | 整数(int64) | 日历日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `isOpen` | 整数 | 是否交易：0 休市 / 1 交易 |
| `pretradeDate` | 整数(int64) | 上一个交易日 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-hk-kline"></a>

### `/openapi/v1/stock/hk/kline` — 港股日 K 线（不复权，`stock_hk_daily`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkDailyModel>`

港股日 K 线（不复权，`stock_hk_daily`）。`tsCode` 必填。

跨除权日比较股价时建议改用 `/kline-adj`（含复权）或配合 `/adj-factor` 自行换算。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkDailyModel` — 港股日 K 线（不复权）OpenAPI 模型（对应 PG 表 `stock_hk_daily`，Tushare `hk_daily` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChg` | 数值(decimal) | 涨跌幅（%） |
| `vol` | 数值(decimal) | 成交量（股） |
| `amount` | 数值(decimal) | 成交额（港元） |

<a id="ep-stock-hk-kline-adj"></a>

### `/openapi/v1/stock/hk/kline-adj` — 港股日 K 线（复权 + 估值快照，`stock_hk_daily_adj`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkDailyAdjModel>`

港股日 K 线（复权 + 估值快照，`stock_hk_daily_adj`）。`tsCode` 必填。

一站式港股数据：OHLCV + vwap + adj_factor + turnover_ratio + 流通/总股本 + 流通/总市值。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkDailyAdjModel` — 港股日 K 线（复权 + 估值快照）OpenAPI 模型 （对应 PG 表 `stock_hk_daily_adj`，Tushare `hk_daily_adj` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 收盘价 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅（%） |
| `vol` | 数值(decimal) | 成交量（股） |
| `amount` | 数值(decimal) | 成交额（港元） |
| `vwap` | 数值(decimal) | 成交均价 |
| `adjFactor` | 数值(decimal) | 复权因子 |
| `turnoverRatio` | 数值(decimal) | 换手率（%） |
| `freeShare` | 数值(decimal) | 流通股本（股） |
| `totalShare` | 数值(decimal) | 总股本（股） |
| `freeMv` | 数值(decimal) | 流通市值 |
| `totalMv` | 数值(decimal) | 总市值 |

<a id="ep-stock-hk-adj-factor"></a>

### `/openapi/v1/stock/hk/adj-factor` — 港股复权因子（`stock_hk_adjfactor`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkAdjFactorModel>`

港股复权因子（`stock_hk_adjfactor`）。`tsCode` 必填。

用法：HFQ_price = BFQ_price × cum_adjfactor / 当日最新 cum_adjfactor。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkAdjFactorModel` — 港股复权因子 OpenAPI 模型（对应 PG 表 `stock_hk_adjfactor`，Tushare `hk_adjfactor` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `cumAdjfactor` | 数值(decimal) | 累计复权因子 |
| `closePrice` | 数值(decimal) | 当日收盘价 |

<a id="ep-stock-hk-minute"></a>

### `/openapi/v1/stock/hk/minute` — 港股分钟 K 线（`stock_hk_mins`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkMinuteModel>`

港股分钟 K 线（`stock_hk_mins`）。`tsCode` 必填。

`freq` 默认 `60min`（可选 `1min` / `5min` / `15min` / `30min`）。
时间范围用 `startTime` / `endTime`（`YYYY-MM-DD HH:mm:ss` 格式）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkMinuteModel` — 港股分钟 K 线 OpenAPI 模型（对应 PG 表 `stock_hk_mins`，Tushare `hk_mins` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeTime` | 整数(int64) | 分钟级时间戳 （JSON 为 Unix epoch 毫秒时间戳） |
| `freq` | 字符串 | 频率（`1min` / `5min` / `15min` / `30min` / `60min`） |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `preClose` | 数值(decimal) | 昨收价 |

<a id="ep-stock-hk-income"></a>

### `/openapi/v1/stock/hk/income` — 港股利润表（long format，`stock_hk_income`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkFinanceItemModel>`

港股利润表（long format，`stock_hk_income`）。`tsCode` 必填。

每行一个 `indName` → `indValue` 键值对。需在客户端做透视成宽表。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkFinanceItemModel` — 港股财务报表 long-format 公用模型（`hk_income` / `hk_balancesheet` / `hk_cashflow`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 股票名称 |
| `indName` | 字符串 | 指标名称 |
| `indValue` | 数值(decimal) | 指标值 |

<a id="ep-stock-hk-balance-sheet"></a>

### `/openapi/v1/stock/hk/balance-sheet` — 港股资产负债表（long format，`stock_hk_balancesheet`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkFinanceItemModel>`

港股资产负债表（long format，`stock_hk_balancesheet`）。`tsCode` 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkFinanceItemModel` — 港股财务报表 long-format 公用模型（`hk_income` / `hk_balancesheet` / `hk_cashflow`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 股票名称 |
| `indName` | 字符串 | 指标名称 |
| `indValue` | 数值(decimal) | 指标值 |

<a id="ep-stock-hk-cash-flow"></a>

### `/openapi/v1/stock/hk/cash-flow` — 港股现金流量表（long format，`stock_hk_cashflow`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkFinanceItemModel>`

港股现金流量表（long format，`stock_hk_cashflow`）。`tsCode` 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkFinanceItemModel` — 港股财务报表 long-format 公用模型（`hk_income` / `hk_balancesheet` / `hk_cashflow`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 股票名称 |
| `indName` | 字符串 | 指标名称 |
| `indValue` | 数值(decimal) | 指标值 |

<a id="ep-stock-hk-fina-indicator"></a>

### `/openapi/v1/stock/hk/fina-indicator` — 港股财务指标（精简 30 核心列，`stock_hk_fina_indicator`）。

**方法** GET/POST · **scope** `stock.hk`（max 起） · **请求 form** `HkQueryForm`（分页） · **响应 data** `List<HkFinaIndicatorModel>`

港股财务指标（精简 30 核心列，`stock_hk_fina_indicator`）。`tsCode` 必填。

每股 / 盈利能力 / 现金流 / 偿债 / 估值 / 增长。`reportType` 可选过滤（年报 / 中报 / 季报）。

表共 ~85 列，本端点只暴露 30 个高频字段；银行保险特有指标不在此暴露。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 港股 TS 代码，如 `"00700.HK"`。<br>K 线 / 分钟 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `startTime` | 字符串 |  |  | 分钟级起始时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `endTime` | 字符串 |  |  | 分钟级结束时间，格式 `YYYY-MM-DD HH:mm:ss`。仅 minute 端点用。 |
| `freq` | 字符串 |  |  | 分钟频率：`1min` / `5min` / `15min` / `30min` / `60min`。<br>仅 minute 端点用，默认 `60min`。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是带年份的完整报告期串**，<br>如 `"2024年中报"` / `"2023年年报"`（港股只有年报 / 中报，无季报）。<br>**不要**传 `"中报"`/`"年报"` 这种不带年份的——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再按年份/期别筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。 |

**响应 `data`**：数组，每个元素为 `HkFinaIndicatorModel` — 港股财务指标精简版 OpenAPI 模型 （对应 PG 表 `stock_hk_fina_indicator`，Tushare `hk_fina_indicator` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `name` | 字符串 | 股票名称 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `reportType` | 字符串 | 报告类型（年报 / 中报 / 季报） |
| `orgType` | 字符串 | 行业分类 |
| `currency` | 字符串 | 货币 |
| `bps` | 数值(decimal) | 每股净资产 |
| `basicEps` | 数值(decimal) | 基本每股收益 |
| `dilutedEps` | 数值(decimal) | 稀释每股收益 |
| `perOi` | 数值(decimal) | 每股营业收入 |
| `perNetcashOperate` | 数值(decimal) | 每股经营现金流 |
| `epsTtm` | 数值(decimal) | TTM 每股收益 |
| `operateIncome` | 数值(decimal) | 营业收入 |
| `operateIncomeYoy` | 数值(decimal) | 营业收入同比 |
| `grossProfit` | 数值(decimal) | 毛利润 |
| `grossProfitRatio` | 数值(decimal) | 毛利率 |
| `netProfitRatio` | 数值(decimal) | 净利率 |
| `holderProfit` | 数值(decimal) | 归母净利润 |
| `holderProfitYoy` | 数值(decimal) | 归母净利润同比 |
| `roeAvg` | 数值(decimal) | 平均 ROE |
| `roeYearly` | 数值(decimal) | 年化 ROE |
| `roicYearly` | 数值(decimal) | 年化 ROIC |
| `roa` | 数值(decimal) | ROA |
| `netcashOperate` | 数值(decimal) | 经营活动现金流净额 |
| `netcashInvest` | 数值(decimal) | 投资活动现金流净额 |
| `netcashFinance` | 数值(decimal) | 筹资活动现金流净额 |
| `endCash` | 数值(decimal) | 期末现金 |
| `totalAssets` | 数值(decimal) | 总资产 |
| `totalLiabilities` | 数值(decimal) | 总负债 |
| `debtAssetRatio` | 数值(decimal) | 资产负债率 |
| `currentRatio` | 数值(decimal) | 流动比率 |
| `diviRatio` | 数值(decimal) | 派息比率 |
| `dividendRate` | 数值(decimal) | 股息率 |
| `totalMarketCap` | 数值(decimal) | 总市值 |
| `peTtm` | 数值(decimal) | 市盈率 TTM |
| `pbTtm` | 数值(decimal) | 市净率 TTM |

<a id="scope-stock-us"></a>

## `stock.us` — 美股基础 / 日线 / 复权 / 财务 / 指标

> 最低套餐：🟡 **max**（含更高档）· 9 个端点

<a id="ep-stock-us-basic"></a>

### `/openapi/v1/stock/us/basic` — 美股基础信息（`stock_us_basic`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsBasicModel>`

美股基础信息（`stock_us_basic`）。

`tsCode` 可空（列全市场），可选 `classify` 过滤（`ADR` / `GDR` / `EQ`）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsBasicModel` — 美股基础信息 OpenAPI 模型（对应 PG 表 `stock_us_basic`，Tushare `us_basic` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码（如 `AAPL.O` / `MSFT.O` / `JPM.N`） |
| `name` | 字符串 | 股票简称 |
| `enname` | 字符串 | 英文名称 |
| `classify` | 字符串 | 分类（`ADR` / `GDR` / `EQ`） |
| `listDate` | 整数(int64) | 上市日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `delistDate` | 整数(int64) | 退市日期 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-us-tradecal"></a>

### `/openapi/v1/stock/us/tradecal` — 美股交易日历（`stock_us_tradecal`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsTradecalModel>`

美股交易日历（`stock_us_tradecal`）。

用途：判断美股是否交易日、计算上一/下一交易日。`startDate` / `endDate` 可空。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsTradecalModel` — 美股交易日历 OpenAPI 模型（对应 PG 表 `stock_us_tradecal`，Tushare `us_tradecal` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `calDate` | 整数(int64) | 日历日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `isOpen` | 整数 | 是否交易：0 休市 / 1 交易 |
| `pretradeDate` | 整数(int64) | 上一个交易日 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-stock-us-kline"></a>

### `/openapi/v1/stock/us/kline` — 美股日 K 线（不复权 + 估值快照，`stock_us_daily`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsDailyModel>`

美股日 K 线（不复权 + 估值快照，`stock_us_daily`）。`tsCode` 必填。

一站式美股数据：OHLCV + vwap + turnover_ratio + total_mv + pe + pb。
跨除权日比较股价时建议改用 `/kline-adj`（含复权）或配合 `/adj-factor` 自行换算。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsDailyModel` — 美股日 K 线（不复权）OpenAPI 模型 （对应 PG 表 `stock_us_daily`，Tushare `us_daily` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅（%） |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `vwap` | 数值(decimal) | 成交均价 |
| `turnoverRatio` | 数值(decimal) | 换手率（%） |
| `totalMv` | 数值(decimal) | 总市值 |
| `pe` | 数值(decimal) | 市盈率 |
| `pb` | 数值(decimal) | 市净率 |

<a id="ep-stock-us-kline-adj"></a>

### `/openapi/v1/stock/us/kline-adj` — 美股日 K 线（复权 + 估值快照，`stock_us_daily_adj`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsDailyAdjModel>`

美股日 K 线（复权 + 估值快照，`stock_us_daily_adj`）。`tsCode` 必填。

含 vwap + adj_factor + turnover_ratio + 流通/总股本 + 流通/总市值 + exchange。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsDailyAdjModel` — 美股日 K 线（复权 + 估值快照）OpenAPI 模型 （对应 PG 表 `stock_us_daily_adj`，Tushare `us_daily_adj` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 收盘价 |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `preClose` | 数值(decimal) | 昨收价 |
| `change` | 数值(decimal) | 涨跌额 |
| `pctChange` | 数值(decimal) | 涨跌幅（%） |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `vwap` | 数值(decimal) | 成交均价 |
| `adjFactor` | 数值(decimal) | 复权因子 |
| `turnoverRatio` | 数值(decimal) | 换手率（%） |
| `freeShare` | 数值(decimal) | 流通股本 |
| `totalShare` | 数值(decimal) | 总股本 |
| `freeMv` | 数值(decimal) | 流通市值 |
| `totalMv` | 数值(decimal) | 总市值 |
| `exchange` | 字符串 | 交易所（`NAS` 纳斯达克 / `NYS` 纽交所 / `OTC`） |

<a id="ep-stock-us-adj-factor"></a>

### `/openapi/v1/stock/us/adj-factor` — 美股复权因子（`stock_us_adjfactor`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsAdjFactorModel>`

美股复权因子（`stock_us_adjfactor`）。`tsCode` 必填。

用法：HFQ_price = BFQ_price × cum_adjfactor / 当日最新 cum_adjfactor。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsAdjFactorModel` — 美股复权因子 OpenAPI 模型（对应 PG 表 `stock_us_adjfactor`，Tushare `us_adjfactor` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `exchange` | 字符串 | 交易所（`NAS` / `NYS` / `OTC`） |
| `cumAdjfactor` | 数值(decimal) | 累计复权因子 |
| `closePrice` | 数值(decimal) | 当日收盘价 |

<a id="ep-stock-us-income"></a>

### `/openapi/v1/stock/us/income` — 美股利润表（long format，`stock_us_income`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsFinanceItemModel>`

美股利润表（long format，`stock_us_income`）。`tsCode` 必填。

每行一个 `(indType, indName)` → `indValue` 键值对。需在客户端做透视成宽表。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsFinanceItemModel` — 美股财务报表 long-format 公用模型（`us_income` / `us_balancesheet` / `us_cashflow`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `indType` | 字符串 | 报告类型（`Q1` / `Q2` / `Q3` / `Q4` / `A` 年报 等） |
| `name` | 字符串 | 股票名称 |
| `indName` | 字符串 | 指标名称 |
| `indValue` | 数值(decimal) | 指标值 |
| `reportType` | 字符串 | 报告类型 |

<a id="ep-stock-us-balance-sheet"></a>

### `/openapi/v1/stock/us/balance-sheet` — 美股资产负债表（long format，`stock_us_balancesheet`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsFinanceItemModel>`

美股资产负债表（long format，`stock_us_balancesheet`）。`tsCode` 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsFinanceItemModel` — 美股财务报表 long-format 公用模型（`us_income` / `us_balancesheet` / `us_cashflow`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `indType` | 字符串 | 报告类型（`Q1` / `Q2` / `Q3` / `Q4` / `A` 年报 等） |
| `name` | 字符串 | 股票名称 |
| `indName` | 字符串 | 指标名称 |
| `indValue` | 数值(decimal) | 指标值 |
| `reportType` | 字符串 | 报告类型 |

<a id="ep-stock-us-cash-flow"></a>

### `/openapi/v1/stock/us/cash-flow` — 美股现金流量表（long format，`stock_us_cashflow`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsFinanceItemModel>`

美股现金流量表（long format，`stock_us_cashflow`）。`tsCode` 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsFinanceItemModel` — 美股财务报表 long-format 公用模型（`us_income` / `us_balancesheet` / `us_cashflow`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `indType` | 字符串 | 报告类型（`Q1` / `Q2` / `Q3` / `Q4` / `A` 年报 等） |
| `name` | 字符串 | 股票名称 |
| `indName` | 字符串 | 指标名称 |
| `indValue` | 数值(decimal) | 指标值 |
| `reportType` | 字符串 | 报告类型 |

<a id="ep-stock-us-fina-indicator"></a>

### `/openapi/v1/stock/us/fina-indicator` — 美股财务指标（精简 22 核心列，`stock_us_fina_indicator`）。

**方法** GET/POST · **scope** `stock.us`（max 起） · **请求 form** `UsQueryForm`（分页） · **响应 data** `List<UsFinaIndicatorModel>`

美股财务指标（精简 22 核心列，`stock_us_fina_indicator`）。`tsCode` 必填。

每股 / 盈利能力 / 偿债 / 周转 / 同比。`reportType` 可选过滤（年报 / 季报 / 半年报）。

上游表共 ~66 列，本端点只暴露 22 个高频字段；银行保险特有指标（保费 / 利息 / 贷款）不在此暴露。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 美股 TS 代码，如 `"AAPL.O"`（纳斯达克）/ `"MSFT.O"` / `"JPM.N"`（纽交所）。<br>K 线 / 复权因子 / 三大表 / 财务指标必填；basic / tradecal 可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `reportType` | 字符串 |  |  | 报告期（仅 fina-indicator 端点用，精确等值匹配 report_type 列）。**值是完整报告期串**，<br>形如 `"2025/Q1"` / `"2023/FY"`（东财口径，`FY`=年报、`Q1/Q2/...`=季度累计）。<br>**不要**传 `"A"`/`"S1"`/`"Q1"` 这种纯代码——匹配不到、返回空。<br>**不确定就别传**（返回全部报告期，自己再筛）。可空。 |
| `listStatus` | 字符串 |  |  | 上市状态（仅 basic 端点用）：`L` 上市 / `D` 退市 / `P` 暂停。可空。<br>注：美股 us_basic 表无该列；该字段保留以维持 form 一致性，basic 端点忽略。 |
| `classify` | 字符串 |  |  | 分类（仅 basic 端点用）：`"ADR"` / `"GDR"` / `"EQ"`。可空。 |

**响应 `data`**：数组，每个元素为 `UsFinaIndicatorModel` — 美股财务指标精简版 OpenAPI 模型 （对应 PG 表 `stock_us_fina_indicator`，Tushare `us_fina_indicator` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS 代码 |
| `securityNameAbbr` | 字符串 | 证券简称 |
| `endDate` | 整数(int64) | 报告期 （JSON 为 Unix epoch 毫秒时间戳） |
| `reportType` | 字符串 | 报告类型 |
| `indType` | 字符串 | 报告类型/口径（同 ind_type） |
| `accountingStandards` | 字符串 | 会计准则 |
| `currency` | 字符串 | 币种 |
| `operateIncome` | 数值(decimal) | 营业收入 |
| `operateIncomeYoy` | 数值(decimal) | 营业收入同比 |
| `grossProfit` | 数值(decimal) | 毛利润 |
| `grossProfitYoy` | 数值(decimal) | 毛利润同比 |
| `parentHolderNetprofit` | 数值(decimal) | 归母净利润 |
| `parentHolderNetprofitYoy` | 数值(decimal) | 归母净利润同比 |
| `basicEps` | 数值(decimal) | 基本每股收益 |
| `dilutedEps` | 数值(decimal) | 稀释每股收益 |
| `basicEpsYoy` | 数值(decimal) | 基本 EPS 同比 |
| `grossProfitRatio` | 数值(decimal) | 毛利率 |
| `netProfitRatio` | 数值(decimal) | 净利率 |
| `roeAvg` | 数值(decimal) | 平均 ROE |
| `roa` | 数值(decimal) | ROA |
| `debtAssetRatio` | 数值(decimal) | 资产负债率 |
| `currentRatio` | 数值(decimal) | 流动比率 |
| `speedRatio` | 数值(decimal) | 速动比率 |
| `equityRatio` | 数值(decimal) | 权益比率 |
| `totalAssetsTr` | 数值(decimal) | 总资产周转率 |
| `inventoryTr` | 数值(decimal) | 存货周转率 |
| `accountsReceTr` | 数值(decimal) | 应收账款周转率 |
| `totalIncome` | 数值(decimal) | 总收入 |
| `payoutRatio` | 数值(decimal) | 派息比率 |

<a id="scope-stock-selection"></a>

## `stock.selection` — ML 智能选股 / 价值选股 / 动量选股 / 回测摘要（内部）

> 最低套餐：🔒 **ultra**（含更高档）· 6 个端点

<a id="ep-stock-selection-ml-execute"></a>

### `/openapi/v1/stock/selection/ml/execute` — 触发 Python ML 服务执行选股（异步）。

**方法** GET/POST · **scope** `stock.selection`（ultra 起） · **请求 form** `MlSelectionForm`（分页） · **响应 data** `Void`

触发 Python ML 服务执行选股（异步）。tradeDate 为 yyyyMMdd。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 选股交易日，格式 `YYYYMMDD`（如 `"20260430"`）。<br>查询结果时必填；不传不会自动推断最新日期。 |
| `horizon` | 字符串 |  |  | 投资周期过滤：`short`/`medium`/`long`/`legacy`。<br>可空；不传时返回该交易日所有周期，调用方应使用返回对象中的 horizon 区分。 |
| `includeShadow` | 布尔 |  |  | 是否包含仅用于评估的影子模型结果。默认 `false`，避免影子信号进入交易决策。 |
| `minScore` | 数值(decimal) |  |  | 最低 ML 得分阈值（`0.0` ~ `1.0`）。可选过滤。<br>`0.6` = 高质量门槛；`0.8` = 强信号。分数越高代表上涨概率越大。 |
| `signalType` | 字符串 |  |  | 信号类型过滤。<br>- `"BUY"` —— 买入信号（最常用）<br>- `"HOLD"` —— 持有 / 观望<br>- `"WATCH"` —— 关注（边缘信号）<br>可空 = 不过滤，三种都返回。 |

**响应 `data`**：`Void`（无返回体，看 `code` 即可）

<a id="ep-stock-selection-ml-results"></a>

### `/openapi/v1/stock/selection/ml/results` — 拉取 ML 选股结果。

**方法** GET/POST · **scope** `stock.selection`（ultra 起） · **请求 form** `MlSelectionForm`（分页） · **响应 data** `List<StockMlSelectionResultModel>`

拉取 ML 选股结果。可按日期 / 信号类型（BUY/HOLD/WATCH）/ 最低 ML 得分过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 选股交易日，格式 `YYYYMMDD`（如 `"20260430"`）。<br>查询结果时必填；不传不会自动推断最新日期。 |
| `horizon` | 字符串 |  |  | 投资周期过滤：`short`/`medium`/`long`/`legacy`。<br>可空；不传时返回该交易日所有周期，调用方应使用返回对象中的 horizon 区分。 |
| `includeShadow` | 布尔 |  |  | 是否包含仅用于评估的影子模型结果。默认 `false`，避免影子信号进入交易决策。 |
| `minScore` | 数值(decimal) |  |  | 最低 ML 得分阈值（`0.0` ~ `1.0`）。可选过滤。<br>`0.6` = 高质量门槛；`0.8` = 强信号。分数越高代表上涨概率越大。 |
| `signalType` | 字符串 |  |  | 信号类型过滤。<br>- `"BUY"` —— 买入信号（最常用）<br>- `"HOLD"` —— 持有 / 观望<br>- `"WATCH"` —— 关注（边缘信号）<br>可空 = 不过滤，三种都返回。 |

**响应 `data`**：数组，每个元素为 `StockMlSelectionResultModel` — ML智能选股结果模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日期 |
| `horizon` | 字符串 | 投资周期: short/medium/long/legacy |
| `tsCode` | 字符串 | 股票代码 |
| `name` | 字符串 | 股票名称 |
| `mlScore` | 数值(decimal) | ML综合得分 (0~1) |
| `mlRank` | 整数 | 当日排名 |
| `signalType` | 字符串 | 信号类型: BUY/HOLD/WATCH |
| `ma20Dev` | 数值(decimal) | MA20乖离率 |
| `rsi6` | 数值(decimal) | RSI(6) |
| `macdHist` | 数值(decimal) | MACD柱状图 |
| `mainForceNetRatio` | 数值(decimal) | 主力净流入比 |
| `momentum5d` | 数值(decimal) | 5日动量 |
| `volatility20d` | 数值(decimal) | 20日波动率 |
| `peTtm` | 数值(decimal) | 滚动市盈率 |
| `pb` | 数值(decimal) | 市净率 |
| `totalMv` | 数值(decimal) | 总市值(万元) |
| `turnoverRate` | 数值(decimal) | 换手率(%) |
| `modelVersion` | 字符串 | 模型版本 |
| `rebalanceDue` | 布尔 | 本交易日是否允许该周期再平衡 |
| `decisionEligible` | 布尔 | 是否可用于生产交易决策；影子模型结果为 false |

<a id="ep-stock-selection-momentum-execute"></a>

### `/openapi/v1/stock/selection/momentum/execute` — 触发动量博弈选股。

**方法** GET/POST · **scope** `stock.selection`（ultra 起） · **请求 form** `MomentumSelectionForm`（分页） · **响应 data** `Void`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 选股交易日，格式 `YYYYMMDD`。可空，不传时取最新一日。 |
| `minScore` | 数值(decimal) |  |  | 最低综合得分阈值。可选过滤。`0.6` 高质量门槛。 |
| `minConceptCount` | 整数 |  |  | 最少概念叠加数（可选过滤）。<br>例如 `3` 表示"至少叠加 3 个热门概念"——既有 AI 又有华为又有车的票更易爆炒。 |

**响应 `data`**：`Void`（无返回体，看 `code` 即可）

<a id="ep-stock-selection-momentum-results"></a>

### `/openapi/v1/stock/selection/momentum/results` — 拉取动量选股结果。

**方法** GET/POST · **scope** `stock.selection`（ultra 起） · **请求 form** `MomentumSelectionForm`（分页） · **响应 data** `List<StockMomentumSelectionResultModel>`

拉取动量选股结果。可按最低综合得分 / 最少概念叠加数过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 选股交易日，格式 `YYYYMMDD`。可空，不传时取最新一日。 |
| `minScore` | 数值(decimal) |  |  | 最低综合得分阈值。可选过滤。`0.6` 高质量门槛。 |
| `minConceptCount` | 整数 |  |  | 最少概念叠加数（可选过滤）。<br>例如 `3` 表示"至少叠加 3 个热门概念"——既有 AI 又有华为又有车的票更易爆炒。 |

**响应 `data`**：数组，每个元素为 `StockMomentumSelectionResultModel` — 中短期博弈选股结果响应模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码（带交易所后缀），如 `"600519.SH"`。 |
| `name` | 字符串 | 股票中文简称。 |
| `tradeDate` | 字符串 | 选股日期，格式 `YYYYMMDD`。 |
| `topPlateCode` | 字符串 | 最强所属板块（东财板块）代码。 |
| `topPlateName` | 字符串 | 最强所属板块名称。 |
| `plateNetAmount` | 数值(decimal) | 该板块连续净流入合计金额（万元）。 |
| `platePctChange` | 数值(decimal) | 该板块当日涨跌幅（%）。 |
| `conceptCount` | 整数 | 命中的概念板块个数（多概念叠加）。 |
| `conceptNames` | 字符串 | 命中的概念板块名称，多个用逗号分隔。 |
| `macdSignal` | 字符串 | MACD 信号文本（金叉 / 多头 / 死叉 等）。 |
| `priceVsMa20` | 数值(decimal) | 收盘价相对 20 日均线（BOLL 中轨）的偏离（%）= (close − MA20) / MA20 × 100。 |
| `stockPct5d` | 数值(decimal) | 个股近 5 日涨跌幅（%）。 |
| `platePct5d` | 数值(decimal) | 所属板块近 5 日平均涨跌幅（%）。 |
| `mainNetInflow` | 数值(decimal) | 主力净流入（大单 + 特大单，万元）。 |
| `mainForceSignal` | 字符串 | 主力信号文本（如 "主力强势买入" / "主力大幅出逃"）。 |
| `closePrice` | 数值(decimal) | 当日收盘价（元）。 |
| `pctChange` | 数值(decimal) | 当日涨跌幅（%）。 |
| `turnoverRate` | 数值(decimal) | 换手率（%）。 |
| `totalMv` | 数值(decimal) | 总市值（万元）。 |
| `totalScore` | 数值(decimal) | 动量总分 = 板块 + 概念 + 技术 + 资金 + 反弹 五项之和。 |
| `scoreDetail` | 字符串 | 分项得分 JSON 字符串，键为 plate / concept / tech / fund / rebound（各项分值）。 |

<a id="ep-stock-selection-value-execute"></a>

### `/openapi/v1/stock/selection/value/execute` — 触发价值选股。

**方法** GET/POST · **scope** `stock.selection`（ultra 起） · **请求 form** `ValueSelectionForm`（分页） · **响应 data** `Void`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 选股交易日，格式 `YYYYMMDD`。可空，不传时取最新一日。 |
| `l1Code` | 字符串 |  |  | 申万一级行业代码（可选过滤）。<br>**示例**：<br>- `"801080"` —— 电子<br>- `"801120"` —— 食品饮料<br>- `"801780"` —— 银行<br>用于"在 X 行业里找估值合理的票"。可空 = 全行业。 |
| `minScore` | 数值(decimal) |  |  | 最低综合得分阈值。可选过滤。 |

**响应 `data`**：`Void`（无返回体，看 `code` 即可）

<a id="ep-stock-selection-value-results"></a>

### `/openapi/v1/stock/selection/value/results` — 拉取价值选股结果。

**方法** GET/POST · **scope** `stock.selection`（ultra 起） · **请求 form** `ValueSelectionForm`（分页） · **响应 data** `List<StockValueSelectionResultModel>`

拉取价值选股结果。可按行业 / 最低综合得分过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 选股交易日，格式 `YYYYMMDD`。可空，不传时取最新一日。 |
| `l1Code` | 字符串 |  |  | 申万一级行业代码（可选过滤）。<br>**示例**：<br>- `"801080"` —— 电子<br>- `"801120"` —— 食品饮料<br>- `"801780"` —— 银行<br>用于"在 X 行业里找估值合理的票"。可空 = 全行业。 |
| `minScore` | 数值(decimal) |  |  | 最低综合得分阈值。可选过滤。 |

**响应 `data`**：数组，每个元素为 `StockValueSelectionResultModel` — 长期价值选股结果响应模型

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `name` | 字符串 | 股票名称 |
| `tradeDate` | 字符串 | 选股日期 |
| `l1Code` | 字符串 | 申万一级行业代码 |
| `l1Name` | 字符串 | 申万一级行业名称 |
| `l2Code` | 字符串 | 申万二级行业代码 |
| `l2Name` | 字符串 | 申万二级行业名称 |
| `l3Code` | 字符串 | 申万三级行业代码 |
| `l3Name` | 字符串 | 申万三级行业名称 |
| `roeLatest` | 数值(decimal) | 最新年报ROE(%) |
| `roeAvg3y` | 数值(decimal) | 近3年平均ROE(%) |
| `debtToAssets` | 数值(decimal) | 资产负债率(%) |
| `debtIndustryRank` | 数值(decimal) | 负债率行业分位(0~1) |
| `ocfpsLatest` | 数值(decimal) | 最新经营现金流/股 |
| `peTtm` | 数值(decimal) | 当前PE_TTM |
| `pePercentile` | 数值(decimal) | PE近3年历史分位(0~1) |
| `dvTtm` | 数值(decimal) | 股息率TTM(%) |
| `totalMv` | 数值(decimal) | 总市值(万元) |
| `totalScore` | 数值(decimal) | 综合得分(0~100) |
| `scoreDetail` | 字符串 | 各维度得分JSON |

<a id="scope-market"></a>

## `market` — 宏观经济（CPI/PPI/PMI/GDP/M0M1M2/社融/Shibor/LPR）+ 政策档案 + 经济事件日历

> 最低套餐：🔒 **ultra**（含更高档）· 11 个端点

<a id="ep-market-macro-cpi"></a>

### `/openapi/v1/market/macro/cpi` — CPI 居民消费价格指数（月度，YYYYMM 字符串）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroCpiModel>`

CPI 居民消费价格指数（月度，YYYYMM 字符串）。返回全国/城市/农村三套数据。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroCpiModel` — CPI 居民消费价格指数模型（对应 macro_cn_cpi）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 月份，格式 `YYYYMM`。 |
| `ntVal` | 数值(decimal) | ⭐ 全国 CPI 指数（基期 = 100）。 |
| `ntYoy` | 数值(decimal) | ⭐ 全国 CPI 同比涨幅（%）。`> 0` 通胀，`< 0` 通缩。最常关注的口径。 |
| `ntMom` | 数值(decimal) | 全国 CPI 环比涨幅（%）。 |
| `ntAccu` | 数值(decimal) | 全国 CPI 累计同比涨幅（%，年内累计）。 |
| `townVal` | 数值(decimal) | 城市 CPI 指数。 |
| `townYoy` | 数值(decimal) | 城市 CPI 同比涨幅（%）。 |
| `townMom` | 数值(decimal) | 城市 CPI 环比涨幅（%）。 |
| `townAccu` | 数值(decimal) | 城市 CPI 累计同比涨幅（%）。 |
| `cntVal` | 数值(decimal) | 农村 CPI 指数。 |
| `cntYoy` | 数值(decimal) | 农村 CPI 同比涨幅（%）。 |
| `cntMom` | 数值(decimal) | 农村 CPI 环比涨幅（%）。 |
| `cntAccu` | 数值(decimal) | 农村 CPI 累计同比涨幅（%）。 |

<a id="ep-market-macro-ppi"></a>

### `/openapi/v1/market/macro/ppi` — PPI 工业生产者出厂价格指数（月度）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroPpiModel>`

PPI 工业生产者出厂价格指数（月度）。含生产资料 / 生活资料细分。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroPpiModel` — PPI 工业生产者出厂价格指数模型（对应 macro_cn_ppi）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 月份 YYYYMM |
| `ppiYoy` | 数值(decimal) | PPI 总指数同比（%） |
| `ppiMom` | 数值(decimal) | PPI 总指数环比（%） |
| `ppiAccu` | 数值(decimal) | PPI 总指数累计同比（%） |
| `ppiMpYoy` | 数值(decimal) | 生产资料同比 |
| `ppiMpQmYoy` | 数值(decimal) | 生产资料采掘业同比 |
| `ppiMpRmYoy` | 数值(decimal) | 生产资料原材料同比 |
| `ppiMpPYoy` | 数值(decimal) | 生产资料加工业同比 |
| `ppiCgYoy` | 数值(decimal) | 生活资料同比 |
| `ppiCgFYoy` | 数值(decimal) | 生活资料食品同比 |
| `ppiCgCYoy` | 数值(decimal) | 生活资料衣着同比 |
| `ppiCgAduYoy` | 数值(decimal) | 生活资料一般日用品同比 |
| `ppiCgDcgYoy` | 数值(decimal) | 生活资料耐用消费品同比 |

<a id="ep-market-macro-pmi"></a>

### `/openapi/v1/market/macro/pmi` — PMI 采购经理指数（月度，35 列细分）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroPmiModel>`

PMI 采购经理指数（月度，35 列细分）。
核心字段：pmi010000（制造业）/ pmi020100（非制造业商务活动）/ pmi030000（综合 PMI）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroPmiModel` — PMI 采购经理指数模型（对应 macro_cn_pmi，35 列）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 月份，格式 `YYYYMM`（如 `"202604"`）。 |
| `pmi010000` | 数值(decimal) | ⭐ 制造业 PMI 总指数。`> 50` 扩张，`< 50` 收缩——景气度核心指标。 |
| `pmi010100` | 数值(decimal) | ⭐ 制造业生产指数。 |
| `pmi010200` | 数值(decimal) | ⭐ 制造业新订单指数。前瞻意义最强。 |
| `pmi010300` | 数值(decimal) | ⭐ 制造业新出口订单指数。反映外需。 |
| `pmi010400` | 数值(decimal) | 制造业在手订单指数。 |
| `pmi010401` | 数值(decimal) | 在手订单 — 大型企业。 |
| `pmi010402` | 数值(decimal) | 在手订单 — 中型企业。 |
| `pmi010403` | 数值(decimal) | 在手订单 — 小型企业。 |
| `pmi010500` | 数值(decimal) | 制造业产成品库存指数。 |
| `pmi010501` | 数值(decimal) | 主要原材料购进价格。 |
| `pmi010502` | 数值(decimal) | 出厂价格。 |
| `pmi010503` | 数值(decimal) | 主要原材料库存。 |
| `pmi010504` | 数值(decimal) | 从业人员指数。 |
| `pmi010505` | 数值(decimal) | 供应商配送时间指数。 |
| `pmi010506` | 数值(decimal) | 生产经营活动预期指数。 |
| `pmi010507` | 数值(decimal) | 采购量指数。 |
| `pmi020100` | 数值(decimal) | ⭐ 非制造业商务活动指数。`> 50` 服务业 + 建筑业扩张。 |
| `pmi020101` | 数值(decimal) | 非制造业 — 服务业。 |
| `pmi020102` | 数值(decimal) | 非制造业 — 建筑业。 |
| `pmi020200` | 数值(decimal) | ⭐ 非制造业新订单指数。 |
| `pmi020201` | 数值(decimal) | 非制造业新订单 — 服务业。 |
| `pmi020202` | 数值(decimal) | 非制造业新订单 — 建筑业。 |
| `pmi020300` | 数值(decimal) | 非制造业投入品价格指数。 |
| `pmi020301` | 数值(decimal) | 非制造业投入品价格 — 服务业。 |
| `pmi020302` | 数值(decimal) | 非制造业投入品价格 — 建筑业。 |
| `pmi020400` | 数值(decimal) | 非制造业销售价格指数。 |
| `pmi020401` | 数值(decimal) | 销售价格 — 服务业。 |
| `pmi020402` | 数值(decimal) | 销售价格 — 建筑业。 |
| `pmi020500` | 数值(decimal) | 非制造业从业人员指数。 |
| `pmi020501` | 数值(decimal) | 从业人员 — 服务业。 |
| `pmi020502` | 数值(decimal) | 从业人员 — 建筑业。 |
| `pmi020600` | 数值(decimal) | 非制造业业务活动预期指数。 |
| `pmi020601` | 数值(decimal) | 业务活动预期 — 服务业。 |
| `pmi020602` | 数值(decimal) | 业务活动预期 — 建筑业。 |
| `pmi030000` | 数值(decimal) | ⭐ 综合 PMI 产出指数 = 制造业生产 + 非制造业商务活动加权。整体经济景气度。 |

<a id="ep-market-macro-gdp"></a>

### `/openapi/v1/market/macro/gdp` — GDP 国内生产总值（季度，YYYYQX 字符串如 2024Q1）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroGdpModel>`

GDP 国内生产总值（季度，YYYYQX 字符串如 2024Q1）。含三产业划分。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroGdpModel` — GDP 国内生产总值模型（对应 macro_cn_gdp）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `quarter` | 字符串 | 季度（如 2024Q1） |
| `gdp` | 数值(decimal) | GDP 总额（亿元） |
| `gdpYoy` | 数值(decimal) | GDP 同比增速（%） |
| `pi` | 数值(decimal) | 第一产业（亿元） |
| `piYoy` | 数值(decimal) | 第一产业同比增速（%） |
| `si` | 数值(decimal) | 第二产业（亿元） |
| `siYoy` | 数值(decimal) | 第二产业同比增速（%） |
| `ti` | 数值(decimal) | 第三产业（亿元） |
| `tiYoy` | 数值(decimal) | 第三产业同比增速（%） |

> 其中 3 个字段源码未写注释，说明补自 Tushare 接口 `cn_gdp` 的同名列。

<a id="ep-market-macro-money-supply"></a>

### `/openapi/v1/market/macro/money-supply` — M0/M1/M2 货币供应量（月度）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroMoneySupplyModel>`

M0/M1/M2 货币供应量（月度）。含同比 / 环比。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroMoneySupplyModel` — M0/M1/M2 货币供应量模型（对应 macro_cn_money_supply）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 月份 YYYYMM |
| `m0` | 数值(decimal) | M0 流通中现金（亿元） |
| `m0Yoy` | 数值(decimal) | M0同比（%） |
| `m0Mom` | 数值(decimal) | M0环比（%） |
| `m1` | 数值(decimal) | M1 狭义货币（亿元）= M0 + 单位活期存款 |
| `m1Yoy` | 数值(decimal) | M1同比（%） |
| `m1Mom` | 数值(decimal) | M1环比（%） |
| `m2` | 数值(decimal) | M2 广义货币（亿元）= M1 + 单位定期存款 + 居民储蓄 + 其他 |
| `m2Yoy` | 数值(decimal) | M2同比（%） |
| `m2Mom` | 数值(decimal) | M2环比（%） |

> 其中 6 个字段源码未写注释，说明补自 Tushare 接口 `cn_m` 的同名列。

<a id="ep-market-macro-social-finance"></a>

### `/openapi/v1/market/macro/social-finance` — 社会融资规模增量（月度）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroSocialFinanceModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroSocialFinanceModel` — 社会融资规模增量模型（对应 macro_cn_social_finance）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | 月份 YYYYMM |
| `incMonth` | 数值(decimal) | 当月社融增量（亿元） |
| `incCumval` | 数值(decimal) | 累计值（亿元，年内累计） |
| `rmbLoan` | 数值(decimal) | 人民币贷款 |
| `fxLoan` | 数值(decimal) | 外币贷款 |
| `entTrust` | 数值(decimal) | 委托贷款（企业贷款） |
| `entBill` | 数值(decimal) | 银行承兑汇票 |
| `unbFinance` | 数值(decimal) | 未贴现的银行承兑汇票 |
| `corpBond` | 数值(decimal) | 企业债券 |
| `nonFinStock` | 数值(decimal) | 非金融企业境内股票融资 |
| `govBond` | 数值(decimal) | 政府债券 |

<a id="ep-market-macro-shibor"></a>

### `/openapi/v1/market/macro/shibor` — Shibor 上海银行间同业拆放利率（日度，YYYYMMDD 字符串）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroShiborModel>`

Shibor 上海银行间同业拆放利率（日度，YYYYMMDD 字符串）。9 个期限。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroShiborModel` — Shibor 上海银行间同业拆放利率模型（对应 macro_shibor）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 字符串 | 日期 YYYYMMDD |
| `onRate` | 数值(decimal) | 隔夜 (Overnight) |
| `w1` | 数值(decimal) | 1 周 |
| `w2` | 数值(decimal) | 2 周 |
| `m1` | 数值(decimal) | 1 月 |
| `m3` | 数值(decimal) | 3 月 |
| `m6` | 数值(decimal) | 6 月 |
| `m9` | 数值(decimal) | 9 月 |
| `y1` | 数值(decimal) | 1 年 |

<a id="ep-market-macro-lpr"></a>

### `/openapi/v1/market/macro/lpr` — LPR 贷款基础利率（每月公布，YYYYMMDD 字符串）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroLprModel>`

LPR 贷款基础利率（每月公布，YYYYMMDD 字符串）。1 年 / 5 年期。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroLprModel` — LPR 贷款基础利率模型（对应 macro_lpr）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 字符串 | 公布日期 YYYYMMDD |
| `y1` | 数值(decimal) | 1 年期 LPR（%） |
| `y5` | 数值(decimal) | 5 年期 LPR（%） |

<a id="ep-market-macro-monthly"></a>

### `/openapi/v1/market/macro/monthly` — 宏观月度综合（CPI/PPI/PMI/M2/LPR/社融拼一行）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `MacroDateRangeForm`（分页） · **响应 data** `List<MacroMonthlyModel>`

宏观月度综合（CPI/PPI/PMI/M2/LPR/社融拼一行）。startDate/endDate 用 YYYYMM。
一次拿全宏观面用此端点；分项更细的单表查询请用 /macro/{cpi,ppi,...}。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始时间。格式因端点而异：<br>- 月度端点：`YYYYMM`（如 `"202601"`）<br>- 季度端点：`YYYYQX`（如 `"2026Q1"`）<br>- 日度端点：`YYYYMMDD`（如 `"20260101"`）<br>可空，不传时取最近一段数据。 |
| `endDate` | 字符串 |  |  | 结束时间。格式同 `startDate`，可空。 |

**响应 `data`**：数组，每个元素为 `MacroMonthlyModel` — 宏观月度综合数据（stock_macro_monthly）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `month` | 字符串 | YYYYMM |
| `cpiYoy` | 数值(decimal) | CPI 同比（%） |
| `ppiYoy` | 数值(decimal) | PPI 同比（%） |
| `pmi` | 数值(decimal) | 制造业 PMI |
| `pmiNonMfg` | 数值(decimal) | 非制造业 PMI |
| `m2Yoy` | 数值(decimal) | M2 同比（%） |
| `socialFinance` | 数值(decimal) | 社会融资增量（亿元） |
| `lpr1y` | 数值(decimal) | 1 年期 LPR（%） |
| `lpr5y` | 数值(decimal) | 5 年期 LPR（%） |

<a id="ep-market-macro-eco-cal"></a>

### `/openapi/v1/market/macro/eco-cal` — 全球财经事件日历（`macro_eco_cal`）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `BasicExtQueryForm`（分页） · **响应 data** `List<EcoCalModel>`

全球财经事件日历（`macro_eco_cal`）。

可按 country / currency / keyword（event 模糊） / 日期范围（YYYYMMDD）过滤。
含全球宏观经济关键数据公布预告 + 实际值 + 前值 + 预期值（字符串可能含 % / B / M 等单位后缀）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `keyword` | 字符串 |  |  | 通用关键字（按表内最关键文本列模糊匹配，参类级注释）。 |
| `year` | 整数 |  |  | 年度（fund-sales-ratio / fund-sales-vol 用）。 |
| `startYear` | 整数 |  |  | 起始年度（fund-sales-ratio 区间）。 |
| `endYear` | 整数 |  |  | 结束年度（fund-sales-ratio 区间）。 |
| `quarter` | 字符串 |  |  | 季度（fund-sales-vol，如 "1"/"2"/"3"/"4" 或 "Q1"/...）。 |
| `startDate` | 字符串 |  |  | 起始日期 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期 `YYYYMMDD`。 |
| `country` | 字符串 |  |  | 国家代码（eco-cal）。 |
| `currency` | 字符串 |  |  | 货币代码（eco-cal，USD/EUR/CNY/...）。 |
| `ptype` | 字符串 |  |  | 政策类型（policy-npr）。 |
| `puborg` | 字符串 |  |  | 发布机构（policy-npr）。 |
| `exchange` | 字符串 |  |  | 交易所（futures-weekly-detail，DCE/CFFEX/CZCE/SHFE/INE）。 |
| `prd` | 字符串 |  |  | 期货品种代码（futures-weekly-detail，如 CU/RB/IF）。 |

**响应 `data`**：数组，每个元素为 `EcoCalModel` — 全球财经事件（`macro_eco_cal`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 事件日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `time` | 字符串 | 事件时间（HH:mm 字符串） |
| `currency` | 字符串 | 货币代码（USD/EUR/CNY/JPY/...） |
| `country` | 字符串 | 国家 / 地区 |
| `event` | 字符串 | 事件名称 |
| `value` | 字符串 | 公布值 |
| `preValue` | 字符串 | 前值 |
| `foreValue` | 字符串 | 预期值 |

<a id="ep-market-macro-policy-npr"></a>

### `/openapi/v1/market/macro/policy-npr` — 国家政策档案（`macro_policy_npr`）。

**方法** GET/POST · **scope** `market`（ultra 起） · **请求 form** `BasicExtQueryForm`（分页） · **响应 data** `List<PolicyNprModel>`

国家政策档案（`macro_policy_npr`）。

可按 keyword（title 模糊） / ptype / puborg / 日期范围（YYYYMMDD 按 pubtime 字符串前缀）过滤。
**注意**：contentHtml 单条可能 100KB+，size 建议 ≤ 20。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `keyword` | 字符串 |  |  | 通用关键字（按表内最关键文本列模糊匹配，参类级注释）。 |
| `year` | 整数 |  |  | 年度（fund-sales-ratio / fund-sales-vol 用）。 |
| `startYear` | 整数 |  |  | 起始年度（fund-sales-ratio 区间）。 |
| `endYear` | 整数 |  |  | 结束年度（fund-sales-ratio 区间）。 |
| `quarter` | 字符串 |  |  | 季度（fund-sales-vol，如 "1"/"2"/"3"/"4" 或 "Q1"/...）。 |
| `startDate` | 字符串 |  |  | 起始日期 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期 `YYYYMMDD`。 |
| `country` | 字符串 |  |  | 国家代码（eco-cal）。 |
| `currency` | 字符串 |  |  | 货币代码（eco-cal，USD/EUR/CNY/...）。 |
| `ptype` | 字符串 |  |  | 政策类型（policy-npr）。 |
| `puborg` | 字符串 |  |  | 发布机构（policy-npr）。 |
| `exchange` | 字符串 |  |  | 交易所（futures-weekly-detail，DCE/CFFEX/CZCE/SHFE/INE）。 |
| `prd` | 字符串 |  |  | 期货品种代码（futures-weekly-detail，如 CU/RB/IF）。 |

**响应 `data`**：数组，每个元素为 `PolicyNprModel` — 国家政策档案（`macro_policy_npr`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `pcode` | 字符串 | 政策编号（业务唯一键） |
| `pubtime` | 字符串 | 发布时间（datetime 字符串） |
| `title` | 字符串 | 政策标题 |
| `url` | 字符串 | 政策详情 URL |
| `contentHtml` | 字符串 | 政策正文 HTML（TEXT 大字段） |
| `puborg` | 字符串 | 发布机构 |
| `ptype` | 字符串 | 政策类型 |

<a id="scope-derivative"></a>

## `derivative` — 期货 + 期权 + SGE 上海黄金（不含可转债，可转债在 bond）

> 最低套餐：🔒 **ultra**（含更高档）· 19 个端点

<a id="ep-derivative-futures-list"></a>

### `/openapi/v1/derivative/futures/list` — 期货合约基础信息列表筛选（按代码 / 名称 / 交易所 / 品种）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeListForm`（分页） · **响应 data** `List<FuturesBasicModel>`

期货合约基础信息列表筛选（按代码 / 名称 / 交易所 / 品种）。

**scope**: `derivative`（2026-06-02 套餐重排后期货并入 derivative，原 futures.basic 引流位已废）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 精确合约代码（带交易所后缀），如 `"CU2412.SHF"` / `"Au9999.SGE"`。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配（中文）。例如 `"黄金"` 找出全部黄金期货。 |
| `exchange` | 字符串 |  |  | 交易所代码：<br>- `"CFFEX"` —— 中金所（股指期货 / 国债期货）<br>- `"SHFE"` —— 上期所（金属 / 能源化工）<br>- `"DCE"` —— 大商所（农产品 / 工业品）<br>- `"CZCE"` —— 郑商所（农产品 / 化工）<br>- `"INE"` —— 上海能源（原油等国际化品种）<br>- `"GFEX"` —— 广州期货（碳酸锂等新品种） |
| `futCode` | 字符串 |  |  | 期货品种代码（不带交易所后缀，仅期货 list 用）。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `listStatus` | 字符串 |  |  | 上市状态：`"L"`（上市）/ `"D"`（退市）/ `"P"`（暂停）。 |

**响应 `data`**：数组，每个元素为 `FuturesBasicModel` — 期货合约基础信息（对应 futures_basic_info）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 合约代码（带交易所后缀），如 `"CU2412.SHF"`（沪铜 2024 年 12 月）。 |
| `symbol` | 字符串 | 合约号（不带交易所后缀），如 `"CU2412"`。 |
| `exchange` | 字符串 | 交易所代码：`"CFFEX"` / `"SHFE"` / `"DCE"` / `"CZCE"` / `"INE"` / `"GFEX"`。 |
| `name` | 字符串 | 合约中文名，如 `"沪铜 2412"`。 |
| `futCode` | 字符串 | 期货品种代码（不带后缀），如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `multiplier` | 数值(decimal) | 合约乘数（每点价值多少元）。例如沪铜 5 吨/手，铜价每涨 1 元 = 5 元盈亏。 |
| `tradeUnit` | 字符串 | 交易单位（中文描述），如 `"吨"` / `"千克"` / `"桶"`。 |
| `perUnit` | 数值(decimal) | 每手数量（合约规模）。例如沪铜每手 5（吨）。 |
| `quoteUnit` | 字符串 | 报价单位代码。 |
| `quoteUnitDesc` | 字符串 | 报价单位描述（中文），如 `"元/吨"` / `"元/克"`。 |
| `dModeDesc` | 字符串 | 交割方式描述：`"实物交割"` / `"现金交割"`。 |
| `listDate` | 整数(int64) | 上市日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `delistDate` | 整数(int64) | 退市日期（已退市合约）。 （JSON 为 Unix epoch 毫秒时间戳） |
| `dMonth` | 字符串 | 交割月份，格式 `YYYYMM`（如 `"202412"`）。 |
| `lastDdate` | 整数(int64) | 最后交易日。该日后合约停止交易，进入交割流程。 （JSON 为 Unix epoch 毫秒时间戳） |
| `tradeTimeDesc` | 字符串 | 交易时间描述（中文，如 `"9:00-11:30 / 13:30-15:00 / 21:00-02:30"`）。 |

<a id="ep-derivative-futures-kline-daily"></a>

### `/openapi/v1/derivative/futures/kline/daily` — 期货日 K 线（含 settle / oi / oi_chg / 交割结算价）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesDailyModel>`

期货日 K 线（含 settle / oi / oi_chg / 交割结算价）。

**scope**: `derivative`（2026-06-02 重排，期货并入 derivative，原 futures.kline 已废）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesDailyModel` — 期货日 K 线模型（对应 futures_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 期货合约代码，如 `"CU2412.SHF"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `preClose` | 数值(decimal) | 昨收盘价（元）。 |
| `preSettle` | 数值(decimal) | 昨结算价（元）。期货次日开盘基准、保证金计算依据。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `settle` | 数值(decimal) | 结算价（元）。当日加权均价，用于次日保证金 / 涨跌停板基准。 |
| `change1` | 数值(decimal) | 涨跌额 1（元）= close − preClose（基于收盘）。 |
| `change2` | 数值(decimal) | 涨跌额 2（元）= settle − preSettle（基于结算，期货标准口径）。 |
| `vol` | 数值(decimal) | 成交量（手）。 |
| `amount` | 数值(decimal) | 成交额（万元）。 |
| `oi` | 数值(decimal) | 持仓量（手）。多空双方未平仓合约总数 / 2。 |
| `oiChg` | 数值(decimal) | 持仓量变化（手）= 当日 oi − 昨日 oi。<br>`> 0` 资金流入（多空双开）；`< 0` 资金流出（多空双平）。 |
| `delvSettle` | 数值(decimal) | 交割结算价 |

<a id="ep-derivative-futures-kline-daily-adj"></a>

### `/openapi/v1/derivative/futures/kline/daily-adj` — 主力连续合约复权日 K 线（Tushare fut_daily_adj）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesDailyAdjModel>`

主力连续合约复权日 K 线（Tushare fut_daily_adj）。
tsCode 使用连续主力代码；价格已按换月连接复权，不能与真实单合约原始 K 线混用。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesDailyAdjModel` — 主力连续合约复权日 K 线（`fut_daily_adj`）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 期货合约代码，如 `"CU2412.SHF"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `preClose` | 数值(decimal) | 昨收盘价（元）。 |
| `preSettle` | 数值(decimal) | 昨结算价（元）。期货次日开盘基准、保证金计算依据。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `settle` | 数值(decimal) | 结算价（元）。当日加权均价，用于次日保证金 / 涨跌停板基准。 |
| `change1` | 数值(decimal) | 涨跌额 1（元）= close − preClose（基于收盘）。 |
| `change2` | 数值(decimal) | 涨跌额 2（元）= settle − preSettle（基于结算，期货标准口径）。 |
| `vol` | 数值(decimal) | 成交量（手）。 |
| `amount` | 数值(decimal) | 成交额（万元）。 |
| `oi` | 数值(decimal) | 持仓量（手）。多空双方未平仓合约总数 / 2。 |
| `oiChg` | 数值(decimal) | 持仓量变化（手）= 当日 oi − 昨日 oi。<br>`> 0` 资金流入（多空双开）；`< 0` 资金流出（多空双平）。 |
| `delvSettle` | 数值(decimal) | 交割结算价 |
| `exchange` | 字符串 | 交易所代码。 |

<a id="ep-derivative-futures-kline-weekly-monthly"></a>

### `/openapi/v1/derivative/futures/kline/weekly-monthly` — 期货周/月 K 线。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesWeeklyMonthlyModel>`

期货周/月 K 线。freq = W 或 M（form.freq）。

**scope**: `derivative`（2026-06-02 重排，期货并入 derivative，原 futures.kline 已废）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesWeeklyMonthlyModel` — 期货周/月 K 线模型（对应 futures_weekly_monthly）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 期货代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `endDate` | 整数(int64) | 周期结束日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `freq` | 字符串 | 周期 W / M |
| `open` | 数值(decimal) | (周/月)开盘价 |
| `high` | 数值(decimal) | (周/月)最高价 |
| `low` | 数值(decimal) | (周/月)最低价 |
| `close` | 数值(decimal) | (周/月)收盘价 |
| `preClose` | 数值(decimal) | 前一(周/月)收盘价 |
| `settle` | 数值(decimal) | (周/月)结算价 |
| `preSettle` | 数值(decimal) | 前一(周/月)结算价 |
| `vol` | 数值(decimal) | (周/月)成交量(手) |
| `amount` | 数值(decimal) | (周/月)成交金额(万元) |
| `oi` | 数值(decimal) | (周/月)持仓量(手) |
| `oiChg` | 数值(decimal) | (周/月)持仓量变化 |
| `exchange` | 字符串 | 交易所 |
| `change1` | 数值(decimal) | (周/月)涨跌1 收盘价-昨结算价 |
| `change2` | 数值(decimal) | (周/月)涨跌2 结算价-昨结算价 |

> 其中 16 个字段源码未写注释，说明补自 Tushare 接口 `fut_weekly_monthly` 的同名列。

<a id="ep-derivative-futures-kline-minutes"></a>

### `/openapi/v1/derivative/futures/kline/minutes` — 期货分钟 K 线。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesMinuteModel>`

期货分钟 K 线。

**scope**: `derivative`（2026-06-02 重排，期货并入 derivative，原 futures.kline 已废）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesMinuteModel` — 期货分钟 K 线模型（对应 futures_minutes）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `tradeTime` | 整数(int64) | 交易时间 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价（元） |
| `high` | 数值(decimal) | 最高价（元） |
| `low` | 数值(decimal) | 最低价（元） |
| `close` | 数值(decimal) | 收盘价（元） |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交金额（元） |
| `oi` | 数值(decimal) | 持仓量（手） |

> 其中 9 个字段源码未写注释，说明补自 Tushare 接口 `ft_mins` 的同名列。

<a id="ep-derivative-futures-holding"></a>

### `/openapi/v1/derivative/futures/holding` — 期货会员持仓排名（按品种 symbol，非合约 ts_code）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesHoldingModel>`

期货会员持仓排名（按品种 symbol，非合约 ts_code）。
symbol 必填（如 CU / RB / AU）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesHoldingModel` — 期货会员持仓排名模型（对应 futures_holding）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `symbol` | 字符串 | 品种代码（如 CU / RB） |
| `broker` | 字符串 | 期货公司名称 |
| `vol` | 整数 | 成交量（手） |
| `volChg` | 整数 | 成交量增减（手） |
| `longHld` | 整数 | 多头持仓 |
| `longChg` | 整数 | 多头持仓变化 |
| `shortHld` | 整数 | 空头持仓 |
| `shortChg` | 整数 | 空头持仓变化 |
| `exchange` | 字符串 | 交易所 |

> 其中 2 个字段源码未写注释，说明补自 Tushare 接口 `fut_holding` 的同名列。

<a id="ep-derivative-futures-wsr"></a>

### `/openapi/v1/derivative/futures/wsr` — 期货仓单日报（按品种 symbol）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesWsrModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesWsrModel` — 期货仓单日报模型（对应 futures_wsr）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `symbol` | 字符串 | 品种代码 |
| `futName` | 字符串 | 品种名称 |
| `warehouse` | 字符串 | 仓库名称 |
| `whId` | 字符串 | 仓库 ID |
| `preVol` | 整数 | 昨日仓单量 |
| `vol` | 整数 | 当日仓单量 |
| `volChg` | 整数 | 仓单变化 |
| `area` | 字符串 | 地区 |
| `year` | 字符串 | 年份 |
| `grade` | 字符串 | 等级 |
| `brand` | 字符串 | 品牌 |
| `place` | 字符串 | 产地 |
| `pd` | 整数 | 升贴水 |
| `isCt` | 字符串 | 是否完税 |
| `unit` | 字符串 | 单位 |
| `exchange` | 字符串 | 交易所 |

> 其中 2 个字段源码未写注释，说明补自 Tushare 接口 `fut_wsr` 的同名列。

<a id="ep-derivative-futures-main-contract"></a>

### `/openapi/v1/derivative/futures/main-contract` — 期货主力连续合约映射（连续合约 ts_code → 当日真实合约 mapping_ts_code）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesMappingModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesMappingModel` — 期货主力连续合约映射（对应 futures_mapping）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 连续合约代码 |
| `tradeDate` | 整数(int64) | 起始日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `mappingTsCode` | 字符串 | 期货合约代码 |

> 其中 3 个字段源码未写注释，说明补自 Tushare 接口 `fut_mapping` 的同名列。

<a id="ep-derivative-option-contracts"></a>

### `/openapi/v1/derivative/option/contracts` — 期权合约列表筛选（含行权价 / 到期日 / call/put / 标的）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `OptionContractQueryForm`（分页） · **响应 data** `List<OptionContractModel>`

期权合约列表筛选（含行权价 / 到期日 / call/put / 标的）。
复用站内 IOptionContractService 现有方法，避免双份维护。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 期权代码，**标的码或合约自身码均可**（服务端自动识别，对 agent 更直觉）：<br>- **标的码**（如 `"510050.SH"` 50ETF）→ 返回该标的**全部**在挂期权合约。最常用。<br>      （服务端按 `opt_code = "OP" + 标的码` 解析，本表 opt_code 恒为该形式）<br>- **合约自身码**（如 `"10011254.SH"`）→ 精确返回该一张合约。<br>底层等价于 `ts_code = 入参 OR opt_code = "OP" + 入参`。 |
| `optCodes` | 数组<字符串> |  |  | 期权**标的**代码列表（匹配 option_contracts.opt_code，**带 "OP" 前缀** = `"OP" + 标的ts_code`）。<br>**这是「列出某标的全部期权合约」的主入口。**<br>映射规则：标的 `510050.SH` → `"OP510050.SH"`；`510300.SH` → `"OP510300.SH"`；<br>`159919.SZ` → `"OP159919.SZ"`。<br>**示例**：`["OP510050.SH"]` = 上证 50ETF 全部在挂期权；`["OP510300.SH"]` = 沪深 300ETF。 |
| `exchanges` | 数组<字符串> |  |  | 交易所列表。<br>- `"SSE"` —— 上交所<br>- `"SZSE"` —— 深交所<br>- `"CFFEX"` —— 中金所（股指期权）<br>例如 `["SSE", "SZSE"]`。 |
| `exchange` | 字符串 |  |  | 交易所（单数便捷别名，与同域 `option/kline/daily-by-date` 端点的 `exchange` 字段保持一致）。<br>与 `exchanges` 等价，二者都传时取并集。<br>历史缺陷：此前只认 `exchanges`（数组），agent 按邻近端点习惯传单数 `exchange`<br>被静默忽略 → 全交易所合约整表返回（4MB+）。 |
| `dates` | 数组<字符串> |  |  | 到期**月份**列表（可选过滤，匹配 option_contracts.s_month）。格式 **`YYYYMM`**（**不是 YYYYMMDD**），<br>如 `["202606"]` = 2026 年 6 月到期。**不传时**服务端默认只返回「到期月 ≥ 当前月」的在挂合约。 |
| `optType` | 字符串 |  | `"ETF期权"` | 期权类型<br>默认查询etf期权 |

**响应 `data`**：数组，每个元素为 `OptionContractModel`

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `exchange` | 字符串 | 交易市场 |
| `opName` | 字符串 | 合约名称（Tushare opt_basic.name）。 |
| `perUnit` | 数值(decimal) | 合约单位 |
| `optCode` | 字符串 | 标的合约代码 |
| `optType` | 字符串 | 合约类型 |
| `callPut` | 字符串 | 期权类型 |
| `exerciseType` | 字符串 | 行权方式 |
| `exercisePrice` | 数值(decimal) | 行权价格，经过除权除息调整 |
| `sMonthDate` | 整数(int64) | 结算月 （输出格式 `yyyy-MM`） |
| `maturityDate` | 整数(int64) | 到期日 （输出格式 `yyyy-MM-dd`） |
| `listPrice` | 数值(decimal) | 挂牌基准价 |
| `listDate` | 整数(int64) | 开始交易日期 （输出格式 `yyyy-MM-dd`） |
| `delistDate` | 整数(int64) | 最后交易日期 （输出格式 `yyyy-MM-dd`） |
| `lastEdate` | 整数(int64) | 最后行权日期 （输出格式 `yyyy-MM-dd`） |
| `lastDdate` | 整数(int64) | 最后交割日期 （输出格式 `yyyy-MM-dd`） |
| `quoteUnit` | 字符串 | 报价单位 |
| `minPriceChg` | 字符串 | 最小价格波幅 |

> 其中 17 个字段源码未写注释，说明补自 Tushare 接口 `opt_basic` 的同名列。

<a id="ep-derivative-option-kline-daily"></a>

### `/openapi/v1/derivative/option/kline/daily` — 期权日 K 线（含 settle）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<OptionDailyModel>`

期权日 K 线（含 settle）。单合约：必传 `tsCode`（合约码）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `OptionDailyModel` — 期权日 K 线模型（对应 option_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 期权合约代码（带交易所后缀），如 `"10006281.SH"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `exchange` | 字符串 | 交易所：`"SSE"` / `"SZSE"` / `"CFFEX"` 等。 |
| `preSettle` | 数值(decimal) | 前结算价（元）。期权用结算价（不是收盘价）做次日基准。 |
| `preClose` | 数值(decimal) | 前收盘价（元）。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `settle` | 数值(decimal) | 结算价（元）。期权交易日结算用此价计算保证金 / 盈亏。 |
| `vol` | 数值(decimal) | 成交量（张）。 |
| `amount` | 数值(decimal) | 成交额（元）。 |
| `oi` | 数值(decimal) | 持仓量（张）。反映市场关注度——持仓激增 + 价格变动 = 主力真实意图。 |

<a id="ep-derivative-option-kline-daily-by-date"></a>

### `/openapi/v1/derivative/option/kline/daily-by-date` — 期权**全市场**日 K 线（按交易日，不限合约）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<OptionDailyModel>`

期权**全市场**日 K 线（按交易日，不限合约）。

给「某交易日全部期权一次拉下来做跨合约筛选 / 排序」用——避免逐合约调 `/option/kline/daily`
几万次。`startDate` **必填**（单日传 `startDate=endDate`），可选 `exchange` 收窄；
分页（每页上限 500，配合 `page` 翻页）。典型用法：拉 6/2 + 6/3 两天快照，客户端按价格条件筛选排序。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `OptionDailyModel` — 期权日 K 线模型（对应 option_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 期权合约代码（带交易所后缀），如 `"10006281.SH"`。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `exchange` | 字符串 | 交易所：`"SSE"` / `"SZSE"` / `"CFFEX"` 等。 |
| `preSettle` | 数值(decimal) | 前结算价（元）。期权用结算价（不是收盘价）做次日基准。 |
| `preClose` | 数值(decimal) | 前收盘价（元）。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `settle` | 数值(decimal) | 结算价（元）。期权交易日结算用此价计算保证金 / 盈亏。 |
| `vol` | 数值(decimal) | 成交量（张）。 |
| `amount` | 数值(decimal) | 成交额（元）。 |
| `oi` | 数值(decimal) | 持仓量（张）。反映市场关注度——持仓激增 + 价格变动 = 主力真实意图。 |

<a id="ep-derivative-option-kline-minutes"></a>

### `/openapi/v1/derivative/option/kline/minutes` — 期权分钟 K 线。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<OptionMinuteModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `OptionMinuteModel` — 期权分钟 K 线模型（对应 option_minutes）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 股票代码 |
| `tradeTime` | 整数(int64) | 交易时间 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `oi` | 数值(decimal) | 持仓量 |

> 其中 9 个字段源码未写注释，说明补自 Tushare 接口 `opt_mins` 的同名列。

<a id="ep-derivative-sge-list"></a>

### `/openapi/v1/derivative/sge/list` — SGE 现货合约列表（金 Au9999 / Au100g / iAu99.99 / mAu(T+D) / Pt9995 等）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeListForm`（分页） · **响应 data** `List<SgeBasicModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 精确合约代码（带交易所后缀），如 `"CU2412.SHF"` / `"Au9999.SGE"`。 |
| `nameKeyword` | 字符串 |  |  | 名称模糊匹配（中文）。例如 `"黄金"` 找出全部黄金期货。 |
| `exchange` | 字符串 |  |  | 交易所代码：<br>- `"CFFEX"` —— 中金所（股指期货 / 国债期货）<br>- `"SHFE"` —— 上期所（金属 / 能源化工）<br>- `"DCE"` —— 大商所（农产品 / 工业品）<br>- `"CZCE"` —— 郑商所（农产品 / 化工）<br>- `"INE"` —— 上海能源（原油等国际化品种）<br>- `"GFEX"` —— 广州期货（碳酸锂等新品种） |
| `futCode` | 字符串 |  |  | 期货品种代码（不带交易所后缀，仅期货 list 用）。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `listStatus` | 字符串 |  |  | 上市状态：`"L"`（上市）/ `"D"`（退市）/ `"P"`（暂停）。 |

**响应 `data`**：数组，每个元素为 `SgeBasicModel` — 上海黄金交易所现货合约基础信息（对应 sge_basic_info）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 上金所产品代码，如 `"Au9999.SGE"`（黄金 9999）。 |
| `tsName` | 字符串 | 品种中文名，如 `"黄金 9999"` / `"白银（T+D）"`。 |
| `tradeType` | 字符串 | 交易类型：`"询价"` / `"集中竞价"` / `"T+D 延期交收"`。 |
| `tUnit` | 数值(decimal) | 交易单位（每手数量），如黄金 1000 克。 |
| `pUnit` | 数值(decimal) | 报价单位（每报价点对应数量），如 `1`（克）。 |
| `minChange` | 数值(decimal) | 最小变动价位（元）。报价跳动的最小步长。 |
| `priceLimit` | 数值(decimal) | 涨跌停限制（%）。例如 `10` 表示涨跌停 ±10%。 |
| `minVol` | 整数 | 最小开仓量（手）。 |
| `maxVol` | 整数 | 最大开仓量（手）。 |
| `tradeMode` | 字符串 | 交易方式：`"现货"` / `"延期"` 等。 |
| `marginRate` | 数值(decimal) | 保证金比例（小数，`0.10` = 10%）。 |
| `liqRate` | 数值(decimal) | 强平比例（持仓亏损达此比例触发强平，小数）。 |
| `tradeTime` | 字符串 | 交易时间（中文描述），如 `"9:00-15:30 / 20:00-02:30"`。 |
| `listDate` | 字符串 | 上市日期，格式 `YYYYMMDD`。 |

<a id="ep-derivative-sge-kline-daily"></a>

### `/openapi/v1/derivative/sge/kline/daily` — SGE 上海黄金日行情。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<SgeDailyModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `SgeDailyModel` — 上海黄金交易所日行情（对应 sge_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 上金所合约代码，如 `"Au9999.SGE"`（黄金 T+D）/ `"Ag(T+D).SGE"`（白银 T+D）。 |
| `tradeDate` | 整数(int64) | 交易日期。 （JSON 为 Unix epoch 毫秒时间戳） |
| `close` | 数值(decimal) | 收盘价（元/克）。 |
| `open` | 数值(decimal) | 开盘价（元/克）。 |
| `high` | 数值(decimal) | 最高价（元/克）。 |
| `low` | 数值(decimal) | 最低价（元/克）。 |
| `priceAvg` | 数值(decimal) | 加权平均价（元/克）。当日所有成交按金额加权。 |
| `chg` | 数值(decimal) | 涨跌额（元/克）= close − preClose。 |
| `pctChange` | 数值(decimal) | 涨跌幅（%）。 |
| `vol` | 数值(decimal) | 成交量（千克）。 |
| `amount` | 数值(decimal) | 成交额（元）。 |
| `oi` | 数值(decimal) | 持仓量（千克）。T+D 持仓反映多空兴趣。 |
| `settleVol` | 数值(decimal) | 当日延期补偿（递延费）成交量。 |
| `settleDire` | 字符串 | 延期补偿方向。<br>- `"B"` —— 多头补偿（多头给空头）<br>- `"S"` —— 空头补偿（空头给多头） |

<a id="ep-derivative-futures-settle"></a>

### `/openapi/v1/derivative/futures/settle` — 期货结算费用 + 保证金率（futures_settle）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesSettleModel>`

期货结算费用 + 保证金率（futures_settle）。tsCode 必填。
量化回测计算资金占用 / 真实手续费必用。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesSettleModel` — 期货结算费用 + 保证金率（futures_settle）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 合约代码 |
| `tradeDate` | 字符串 | 交易日期 |
| `settle` | 数值(decimal) | 结算价 |
| `tradingFeeRate` | 数值(decimal) | 交易手续费率（万分比） |
| `tradingFee` | 数值(decimal) | 交易手续费（元 / 手） |
| `deliveryFee` | 数值(decimal) | 交割手续费（元 / 手） |
| `bHedgingMarginRate` | 数值(decimal) | 多头套保保证金率 |
| `sHedgingMarginRate` | 数值(decimal) | 空头套保保证金率 |
| `longMarginRate` | 数值(decimal) | 多头投机保证金率 |
| `shortMarginRate` | 数值(decimal) | 空头投机保证金率 |
| `offsetTodayFee` | 数值(decimal) | 平今手续费（元 / 手） |
| `exchange` | 字符串 | 交易所 |

> 其中 3 个字段源码未写注释，说明补自 Tushare 接口 `fut_settle` 的同名列。

<a id="ep-derivative-futures-limit"></a>

### `/openapi/v1/derivative/futures/limit` — 期货合约每日涨跌停 + 保证金率（futures_limit）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `DerivativeDateRangeForm`（分页） · **响应 data** `List<FuturesLimitModel>`

期货合约每日涨跌停 + 保证金率（futures_limit）。tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 合约代码（带交易所后缀）。K 线类端点用。<br>**示例**：<br>- `"CU2412.SHF"` —— 上期所 2024 年 12 月铜期货合约<br>- `"RB2410.SHF"` —— 螺纹钢<br>- `"AU2412.SHF"` —— 黄金<br>- `"10006281.SH"` —— 50ETF 期权某合约<br>- `"Au9999.SGE"` —— 上金所黄金 T+D<br>- `"CU.SHF"` —— 主力连续（main-contract 端点用） |
| `symbol` | 字符串 |  |  | 期货品种代码（不带交易所后缀）。仅 `holding` / `wsr` 端点使用。<br>例如 `"CU"`（铜）/ `"AU"`（黄金）/ `"RB"`（螺纹钢）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `freq` | 字符串 |  |  | 周期：`"W"`（周）/ `"M"`（月）。仅 `weekly-monthly` 端点用。 |
| `exchange` | 字符串 |  |  | 交易所（可选过滤）。仅 `option/kline/daily-by-date`（期权全市场日 K）端点用，<br>用于把单日全市场期权按交易所收窄：`"SSE"`/`"SZSE"`（ETF）·`"CFFEX"`（股指）·<br>`"SHFE"`/`"DCE"`/`"CZCE"`/`"INE"`/`"GFEX"`（商品/能源）。可空（不传返全市场）。 |

**响应 `data`**：数组，每个元素为 `FuturesLimitModel` — 期货合约每日涨跌停 + 保证金率（futures_limit）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS股票代码 |
| `tradeDate` | 字符串 | 交易日期 |
| `name` | 字符串 | 合约名称 |
| `preClose` | 数值(decimal) | 前收（夜盘最后） |
| `preSettle` | 数值(decimal) | 前结算价 |
| `upLimit` | 数值(decimal) | 当日涨停价 |
| `downLimit` | 数值(decimal) | 当日跌停价 |
| `marginRate` | 数值(decimal) | 保证金率 |
| `cont` | 字符串 | 合约代码 |
| `exchange` | 字符串 | 交易所 |

> 其中 2 个字段源码未写注释，说明补自 Tushare 接口 `ft_limit` 的同名列。

<a id="ep-derivative-futures-weekly-detail"></a>

### `/openapi/v1/derivative/futures/weekly-detail` — 期货主要品种交易周报（`futures_weekly_detail`）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `BasicExtQueryForm`（分页） · **响应 data** `List<FuturesWeeklyDetailModel>`

期货主要品种交易周报（`futures_weekly_detail`）。

可按 exchange（DCE/CFFEX/CZCE/SHFE/INE） / prd（品种代码如 CU/RB/IF）/ 周日期范围
（YYYYMMDD 按 week_date 过滤）过滤。含按品种聚合的成交量 / 成交额 / 持仓 / 主力收盘价 +
同比 / 环比，是看商品行业趋势的核心周度数据。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `keyword` | 字符串 |  |  | 通用关键字（按表内最关键文本列模糊匹配，参类级注释）。 |
| `year` | 整数 |  |  | 年度（fund-sales-ratio / fund-sales-vol 用）。 |
| `startYear` | 整数 |  |  | 起始年度（fund-sales-ratio 区间）。 |
| `endYear` | 整数 |  |  | 结束年度（fund-sales-ratio 区间）。 |
| `quarter` | 字符串 |  |  | 季度（fund-sales-vol，如 "1"/"2"/"3"/"4" 或 "Q1"/...）。 |
| `startDate` | 字符串 |  |  | 起始日期 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期 `YYYYMMDD`。 |
| `country` | 字符串 |  |  | 国家代码（eco-cal）。 |
| `currency` | 字符串 |  |  | 货币代码（eco-cal，USD/EUR/CNY/...）。 |
| `ptype` | 字符串 |  |  | 政策类型（policy-npr）。 |
| `puborg` | 字符串 |  |  | 发布机构（policy-npr）。 |
| `exchange` | 字符串 |  |  | 交易所（futures-weekly-detail，DCE/CFFEX/CZCE/SHFE/INE）。 |
| `prd` | 字符串 |  |  | 期货品种代码（futures-weekly-detail，如 CU/RB/IF）。 |

**响应 `data`**：数组，每个元素为 `FuturesWeeklyDetailModel` — 期货主要品种交易周报（`futures_weekly_detail`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `exchange` | 字符串 | 交易所 |
| `prd` | 字符串 | 品种代码 |
| `name` | 字符串 | 品种名称 |
| `vol` | 数值(decimal) | 成交量（手） |
| `volYoy` | 数值(decimal) | 成交量同比 |
| `amount` | 数值(decimal) | 成交额 |
| `amoutYoy` | 数值(decimal) | 成交额同比 |
| `cumvol` | 数值(decimal) | 累计成交量 |
| `cumvolYoy` | 数值(decimal) | 累计成交量同比 |
| `cumamt` | 数值(decimal) | 累计成交额 |
| `cumamtYoy` | 数值(decimal) | 累计成交额同比 |
| `openInterest` | 数值(decimal) | 持仓量 |
| `interestWow` | 数值(decimal) | 持仓量周环比 |
| `mcClose` | 数值(decimal) | 主力合约收盘价 |
| `closeWow` | 数值(decimal) | 主力收盘价周环比 |
| `week` | 字符串 | 周度（YYYYWW 等格式字符串） |
| `weekDate` | 整数(int64) | 周日期 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-derivative-futures-kline-minute-bars"></a>

### `/openapi/v1/derivative/futures/kline/minute-bars` — 期货 1 分钟历史 K 线（历史表 `futures_minutes` 2022-09 起 + 盘中实时表 `futures_rt_min`，同一分钟实时表优先）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `MinuteBarQueryForm`（不分页） · **响应 data** `MinuteBarPageVO`

期货 1 分钟历史 K 线（历史表 `futures_minutes` 2022-09 起 + 盘中实时表 `futures_rt_min`，同一分钟实时表优先）。

**scope**：`derivative`（Ultra · 内部）。含夜盘：夜盘从前一自然日 21:00 起，
查某交易日全量请用 `startTime`（前一日 20:00）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tsCode` | 字符串 | ✅ |  | 标的代码（必填），带交易所后缀，自动 trim 并转大写。<br>示例：股票 `600519.SH`；期货 `SC2806.INE`、`AU2606.SHF`；<br>期权 `10011425.SH`、`AG2612P12400.SHF`、`A2705-P-4300.DCE`。 |
| `date` | 字符串 |  |  | 单个自然日（北京时间），`yyyy-MM-dd` 或 `yyyyMMdd`，等价于 `[当日 00:00:00, 次日 00:00:00)`。<br>与 `startTime`/`endTime` **二选一**，同时给会报错。<br>期货夜盘在**前一自然日 21:00** 起，要拿某交易日（含夜盘）的全部分钟线请用 `startTime`（前一日 20:00）。 |
| `startTime` | 字符串 |  |  | 起始时间（含），北京时间 `yyyy-MM-dd HH:mm:ss`（也接受 `yyyy-MM-dd HH:mm`、`yyyy-MM-ddTHH:mm:ss`）。<br>只含日期（如 `2026-11-24`）会报错并提示改用 `date`。与 `date` 二选一。 |
| `endTime` | 字符串 |  |  | 结束时间（**不含**），格式同 `startTime`。缺省 = `startTime` 所在自然日的次日 00:00:00。<br>`endTime - startTime` 不得超过 31 天。 |
| `order` | 字符串 |  |  | 排序：`asc`（默认，时间升序）或 `desc`（时间倒序，取「最新 N 根」时用）。翻页时必须与首页一致。 |
| `limit` | 整数 |  |  | 本页最多返回根数，默认 240（约一个 A 股交易日），上限 500。超过上限返回 code=213，不会静默截断。 |
| `cursor` | 字符串 |  |  | 翻页游标：把上一页响应的 `nextCursor` **原样**传回。首页不传。<br>翻页时 `tsCode`/`startTime`/`endTime`/`order` 必须与首页一致，否则 code=214。 |
| `latest` | 整数 |  |  | 「最新 N 根」，整数 1–500。<br>服务端在「今天往前 10 个自然日」内取该标的最近 N 根分钟线，**按时间升序返回**（最新的在最后），<br>响应 `hasMore=false` 且没有 `nextCursor`。适合「刚开盘现在什么价」「最近一小时怎么走的」这类<br>无需知道具体日期的问题。<br>**互斥**：与 `date` / `startTime` / `endTime` / `cursor` / `order` / `limit`<br>互斥，同时提供会报 code=2 并在消息里点出冲突的参数名。`latest > 500` 报 code=213，`latest < 1` 报 code=2。<br>回看范围内没有数据（长假 / 未上市 / 期权盘中）时返回空的 `bars`，并由 `freshness.note` 说明原因。 |

**响应 `data`**：对象 `MinuteBarPageVO` — 一页 1 分钟 K 线（keyset 分页）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 标的代码（已规范化：trim + 大写）。 |
| `assetType` | 字符串 | 标的类型：`stock` / `futures` / `option`。 |
| `timezone` | 字符串 | 时区，固定 `Asia/Shanghai`；本页所有时间都是该时区的墙钟时间。 |
| `startTime` | 字符串 | 生效的起始时间（含），`yyyy-MM-dd HH:mm:ss`。缺省补全后的值，能看出服务端实际按什么窗口查的。 |
| `endTime` | 字符串 | 生效的结束时间（不含），`yyyy-MM-dd HH:mm:ss`。 |
| `order` | 字符串 | 生效的排序：`asc` / `desc`。 |
| `limit` | 整数 | 生效的单页上限。 |
| `count` | 整数 | 本页实际返回的根数。 |
| `hasMore` | 布尔 | 是否还有下一页。 |
| `nextCursor` | 字符串 | 下一页游标：`hasMore=true` 时有值，原样作为下一次请求的 `cursor`；否则不输出。 |
| `cache` | 字符串 | 缓存状态：`HIT`（命中）/ `MISS`（未命中，已查库）/ `BYPASS`（窗口太老或缓存不可用，直接查库）。仅用于排障。 |
| `bars` | 数组<[MinuteBarVO](#model-MinuteBarVO)> | K 线列表，按 `order` 排序。区间内没有数据时为空数组。 |
| `freshness` | [MinuteBarFreshness](#model-MinuteBarFreshness) | 数据新鲜度，每次请求现算，不进缓存；为空时不输出。 |

<a id="ep-derivative-option-kline-minute-bars"></a>

### `/openapi/v1/derivative/option/kline/minute-bars` — 期权 1 分钟历史 K 线（本地库 `option_minutes`，2026-08 起逐步回填；区间内为空不等于上游无行情）。

**方法** GET/POST · **scope** `derivative`（ultra 起） · **请求 form** `MinuteBarQueryForm`（不分页） · **响应 data** `MinuteBarPageVO`

期权 1 分钟历史 K 线（本地库 `option_minutes`，2026-08 起逐步回填；区间内为空不等于上游无行情）。

**scope**：`derivative`（Ultra · 内部）。商品期权夜盘依赖本地已同步记录。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `tsCode` | 字符串 | ✅ |  | 标的代码（必填），带交易所后缀，自动 trim 并转大写。<br>示例：股票 `600519.SH`；期货 `SC2806.INE`、`AU2606.SHF`；<br>期权 `10011425.SH`、`AG2612P12400.SHF`、`A2705-P-4300.DCE`。 |
| `date` | 字符串 |  |  | 单个自然日（北京时间），`yyyy-MM-dd` 或 `yyyyMMdd`，等价于 `[当日 00:00:00, 次日 00:00:00)`。<br>与 `startTime`/`endTime` **二选一**，同时给会报错。<br>期货夜盘在**前一自然日 21:00** 起，要拿某交易日（含夜盘）的全部分钟线请用 `startTime`（前一日 20:00）。 |
| `startTime` | 字符串 |  |  | 起始时间（含），北京时间 `yyyy-MM-dd HH:mm:ss`（也接受 `yyyy-MM-dd HH:mm`、`yyyy-MM-ddTHH:mm:ss`）。<br>只含日期（如 `2026-11-24`）会报错并提示改用 `date`。与 `date` 二选一。 |
| `endTime` | 字符串 |  |  | 结束时间（**不含**），格式同 `startTime`。缺省 = `startTime` 所在自然日的次日 00:00:00。<br>`endTime - startTime` 不得超过 31 天。 |
| `order` | 字符串 |  |  | 排序：`asc`（默认，时间升序）或 `desc`（时间倒序，取「最新 N 根」时用）。翻页时必须与首页一致。 |
| `limit` | 整数 |  |  | 本页最多返回根数，默认 240（约一个 A 股交易日），上限 500。超过上限返回 code=213，不会静默截断。 |
| `cursor` | 字符串 |  |  | 翻页游标：把上一页响应的 `nextCursor` **原样**传回。首页不传。<br>翻页时 `tsCode`/`startTime`/`endTime`/`order` 必须与首页一致，否则 code=214。 |
| `latest` | 整数 |  |  | 「最新 N 根」，整数 1–500。<br>服务端在「今天往前 10 个自然日」内取该标的最近 N 根分钟线，**按时间升序返回**（最新的在最后），<br>响应 `hasMore=false` 且没有 `nextCursor`。适合「刚开盘现在什么价」「最近一小时怎么走的」这类<br>无需知道具体日期的问题。<br>**互斥**：与 `date` / `startTime` / `endTime` / `cursor` / `order` / `limit`<br>互斥，同时提供会报 code=2 并在消息里点出冲突的参数名。`latest > 500` 报 code=213，`latest < 1` 报 code=2。<br>回看范围内没有数据（长假 / 未上市 / 期权盘中）时返回空的 `bars`，并由 `freshness.note` 说明原因。 |

**响应 `data`**：对象 `MinuteBarPageVO` — 一页 1 分钟 K 线（keyset 分页）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 标的代码（已规范化：trim + 大写）。 |
| `assetType` | 字符串 | 标的类型：`stock` / `futures` / `option`。 |
| `timezone` | 字符串 | 时区，固定 `Asia/Shanghai`；本页所有时间都是该时区的墙钟时间。 |
| `startTime` | 字符串 | 生效的起始时间（含），`yyyy-MM-dd HH:mm:ss`。缺省补全后的值，能看出服务端实际按什么窗口查的。 |
| `endTime` | 字符串 | 生效的结束时间（不含），`yyyy-MM-dd HH:mm:ss`。 |
| `order` | 字符串 | 生效的排序：`asc` / `desc`。 |
| `limit` | 整数 | 生效的单页上限。 |
| `count` | 整数 | 本页实际返回的根数。 |
| `hasMore` | 布尔 | 是否还有下一页。 |
| `nextCursor` | 字符串 | 下一页游标：`hasMore=true` 时有值，原样作为下一次请求的 `cursor`；否则不输出。 |
| `cache` | 字符串 | 缓存状态：`HIT`（命中）/ `MISS`（未命中，已查库）/ `BYPASS`（窗口太老或缓存不可用，直接查库）。仅用于排障。 |
| `bars` | 数组<[MinuteBarVO](#model-MinuteBarVO)> | K 线列表，按 `order` 排序。区间内没有数据时为空数组。 |
| `freshness` | [MinuteBarFreshness](#model-MinuteBarFreshness) | 数据新鲜度，每次请求现算，不进缓存；为空时不输出。 |

<a id="scope-fund"></a>

## `fund` — ETF + 公募基金（NAV / 持仓 / 规模 / 因子 / 分红 / 销售）

> 最低套餐：🔒 **ultra**（含更高档）· 12 个端点

<a id="ep-fund-etf-list"></a>

### `/openapi/v1/fund/etf/list` — ETF 列表筛选（按代码 / 名称 / 跟踪指数 / ETF 类型 / 上市状态 / 交易所）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundListForm`（分页） · **响应 data** `List<EtfBasicModel>`

ETF 列表筛选（按代码 / 名称 / 跟踪指数 / ETF 类型 / 上市状态 / 交易所）。
所有筛选项可选；返回 etf_basic_info 联表 etf_index 的全量元信息。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 基金 / ETF 代码（精确匹配）。<br>例如 `"510300.SH"`（ETF）/ `"110011.OF"`（公募场外）。 |
| `nameKeyword` | 字符串 |  |  | 名称关键字（中文模糊匹配）。<br>例如 `"蓝筹"` / `"纳指"` / `"黄金"`。 |
| `fundType` | 字符串 |  |  | 基金类型。公募基金按 `"股票型"` / `"混合型"` / `"债券型"` 等筛选；<br>ETF 列表映射到 `etf_type`，如 `"纯境内"` / `"港股通"` / `"商品"`。 |
| `status` | 字符串 |  |  | 上市状态。ETF 列表映射到 `list_status`：`"L"` 已上市、`"D"` 已退市；<br>公募基金列表映射到自身的 `status`，按该数据源的枚举口径解释，不与 ETF 混用。 |
| `market` | 字符串 |  |  | 市场归属：公募基金 `"E"`（场内）/ `"O"`（场外）；ETF 列表当前不使用此过滤条件。 |
| `exchange` | 字符串 |  |  | 交易所：`"SH"` / `"SZ"` / `"BSE"`。仅 ETF 适用。 |
| `indexCode` | 字符串 |  |  | 跟踪指数代码（仅 ETF 适用），如 `"000300.SH"` 找跟踪沪深 300 的全部 ETF。 |
| `managerName` | 字符串 |  |  | 基金经理姓名（仅 manager/list 端点用），如 `"张坤"` 查张坤管理的全部基金。 |

**响应 `data`**：数组，每个元素为 `EtfBasicModel` — ETF 基础信息模型（含跟踪指数）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 基金交易代码 |
| `csName` | 字符串 | ETF 中文名（cs_name） |
| `extName` | 字符串 | 扩展名 |
| `cName` | 字符串 | 简称 |
| `indexCode` | 字符串 | 跟踪指数代码 |
| `indexName` | 字符串 | 跟踪指数名称 |
| `setupDate` | 字符串 | 成立日期 YYYYMMDD |
| `listDate` | 字符串 | 上市日期 YYYYMMDD |
| `listStatus` | 字符串 | 上市状态 |
| `exchange` | 字符串 | 交易所 SSE/SZSE/BSE |
| `mgrName` | 字符串 | 基金管理人 |
| `custodName` | 字符串 | 托管机构 |
| `mgtFee` | 数值(decimal) | 管理费率（%） |
| `etfType` | 字符串 | ETF 类型（如：股票指数 / 债券 / 商品 / 货币 / 跨境 / REITs） |
| `baseDate` | 字符串 | 基期 YYYYMMDD |
| `basePoint` | 数值(decimal) | 基点 |
| `publisher` | 字符串 | 指数发布机构 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `etf_basic` 的同名列。

<a id="ep-fund-etf-kline-daily"></a>

### `/openapi/v1/fund/etf/kline/daily` — ETF 日 K 线（含复权因子）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundDateRangeForm`（分页） · **响应 data** `List<EtfKlineModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 基金 / ETF 代码（带交易所或场外后缀）。**必填**。<br>**示例**：<br>- ETF 场内：`"510300.SH"`（沪深 300ETF）/ `"159919.SZ"`<br>- 公募场外：`"110011.OF"`（易方达蓝筹） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空，不传时取最近 60 自然日窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `EtfKlineModel` — ETF 日 K 线模型（含可选复权因子）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价(元) |
| `high` | 数值(decimal) | 最高价(元) |
| `low` | 数值(decimal) | 最低价(元) |
| `close` | 数值(decimal) | 收盘价(元) |
| `preClose` | 数值(decimal) | 昨收盘价(元) |
| `chg` | 数值(decimal) | 涨跌额（元）= close − preClose。 |
| `pctChg` | 数值(decimal) | 涨跌幅(%) |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（元） |
| `adjFactor` | 数值(decimal) | 复权因子（来自 etf_adj_factor，可空） |

> 其中 8 个字段源码未写注释，说明补自 Tushare 接口 `fund_daily` 的同名列。

<a id="ep-fund-etf-kline-minutes"></a>

### `/openapi/v1/fund/etf/kline/minutes` — ETF 本地分钟 K 线。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `EtfMinuteForm`（分页） · **响应 data** `List<EtfMinuteModel>`

ETF 本地分钟 K 线。

合并本地历史与实时一分钟记录，不回源 Tushare；同一代码、同一分钟历史优先，
实时记录的 vwap 为 null。时间按上海时区解析，格式为 `yyyy-MM-dd HH:mm:ss`，
窗口上限为 31 个自然日，按时间倒序分页。可选 freq=1min（默认）、5min、15min、30min、60min；
大周期从一分钟记录聚合，使用右端时标，09:30 单独一根，午休不跨桶。
大周期返回 expectedMinutes、actualMinutes、missingMinutes、invalidMinutes、complete，
未闭合、分钟缺失或无效则 complete=false。
无任何一分钟源数据的整桶不返回，空结果不能解释为无缺口。时间范围作用于桶的右端时标，
只有结束边界晚于桶时标时才可看到该桶；因此当前未闭合桶的未来时标需显式纳入范围。
结果可能受缓存影响。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | ETF 代码，带交易所后缀，例如 `510300.SH`。 |
| `startTime` | 字符串 |  |  | 起始时间，格式 `yyyy-MM-dd HH:mm:ss`。 |
| `endTime` | 字符串 |  |  | 结束时间，格式 `yyyy-MM-dd HH:mm:ss`，采用左闭右开区间。 |
| `freq` | 字符串 |  |  | 可选：1min（默认）、5min、15min、30min、60min，均从 1min 聚合。 |

**响应 `data`**：数组，每个元素为 `EtfMinuteModel` — ETF 一分钟 K 线模型；历史优先，实时分钟的 vwap 为 null。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | ETF代码 |
| `tradeTime` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `open` | 数值(decimal) | 开盘价 |
| `high` | 数值(decimal) | 最高价 |
| `low` | 数值(decimal) | 最低价 |
| `close` | 数值(decimal) | 收盘价 |
| `vol` | 数值(decimal) | 成交量 |
| `amount` | 数值(decimal) | 成交额 |
| `vwap` | 数值(decimal) | 平均价 |
| `expectedMinutes` | 整数 |  |
| `actualMinutes` | 整数 |  |
| `missingMinutes` | 整数 |  |
| `invalidMinutes` | 整数 |  |
| `complete` | 布尔 |  |

> 其中 9 个字段源码未写注释，说明补自 Tushare 接口 `etf_mins` 的同名列。

<a id="ep-fund-etf-share-history"></a>

### `/openapi/v1/fund/etf/share-history` — ETF 份额 / 规模历史（含当日 NAV 与收盘价，便于评估折溢价）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundDateRangeForm`（分页） · **响应 data** `List<EtfShareModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 基金 / ETF 代码（带交易所或场外后缀）。**必填**。<br>**示例**：<br>- ETF 场内：`"510300.SH"`（沪深 300ETF）/ `"159919.SZ"`<br>- 公募场外：`"110011.OF"`（易方达蓝筹） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空，不传时取最近 60 自然日窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `EtfShareModel` — ETF 份额规模历史模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | ETF代码 |
| `tradeDate` | 整数(int64) | 交易日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `etfName` | 字符串 | ETF 名称 |
| `totalShare` | 数值(decimal) | 总份额（份） |
| `totalSize` | 数值(decimal) | 总规模（元） |
| `nav` | 数值(decimal) | 净值 |
| `close` | 数值(decimal) | 收盘价 |
| `exchange` | 字符串 | 交易所 |

> 其中 2 个字段源码未写注释，说明补自 Tushare 接口 `etf_share_size` 的同名列。

<a id="ep-fund-list"></a>

### `/openapi/v1/fund/list` — 公募基金列表筛选（按代码 / 名称 / 类型 / 状态 / 市场 / 管理人）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundListForm`（分页） · **响应 data** `List<FundBasicModel>`

公募基金列表筛选（按代码 / 名称 / 类型 / 状态 / 市场 / 管理人）。
注意：FundListForm.managerName 字段在此端点对应 fund_basic.management（基金公司）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 基金 / ETF 代码（精确匹配）。<br>例如 `"510300.SH"`（ETF）/ `"110011.OF"`（公募场外）。 |
| `nameKeyword` | 字符串 |  |  | 名称关键字（中文模糊匹配）。<br>例如 `"蓝筹"` / `"纳指"` / `"黄金"`。 |
| `fundType` | 字符串 |  |  | 基金类型。公募基金按 `"股票型"` / `"混合型"` / `"债券型"` 等筛选；<br>ETF 列表映射到 `etf_type`，如 `"纯境内"` / `"港股通"` / `"商品"`。 |
| `status` | 字符串 |  |  | 上市状态。ETF 列表映射到 `list_status`：`"L"` 已上市、`"D"` 已退市；<br>公募基金列表映射到自身的 `status`，按该数据源的枚举口径解释，不与 ETF 混用。 |
| `market` | 字符串 |  |  | 市场归属：公募基金 `"E"`（场内）/ `"O"`（场外）；ETF 列表当前不使用此过滤条件。 |
| `exchange` | 字符串 |  |  | 交易所：`"SH"` / `"SZ"` / `"BSE"`。仅 ETF 适用。 |
| `indexCode` | 字符串 |  |  | 跟踪指数代码（仅 ETF 适用），如 `"000300.SH"` 找跟踪沪深 300 的全部 ETF。 |
| `managerName` | 字符串 |  |  | 基金经理姓名（仅 manager/list 端点用），如 `"张坤"` 查张坤管理的全部基金。 |

**响应 `data`**：数组，每个元素为 `FundBasicModel` — 公募基金基础信息模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 基金代码 |
| `name` | 字符串 | 基金简称 |
| `management` | 字符串 | 管理人（基金公司） |
| `custodian` | 字符串 | 托管人（银行） |
| `fundType` | 字符串 | 投资类型（如 "股票型"、"混合型"、"债券型"、"货币型"、"FOF"、"REITs"） |
| `foundDate` | 字符串 | 成立日期 YYYYMMDD |
| `dueDate` | 字符串 | 到期日期 YYYYMMDD（封闭式适用） |
| `listDate` | 字符串 | 上市时间 YYYYMMDD（场内基金） |
| `issueDate` | 字符串 | 发行日期 YYYYMMDD |
| `delistDate` | 字符串 | 退市日期 YYYYMMDD |
| `issueAmount` | 数值(decimal) | 发行份额（亿份） |
| `mFee` | 数值(decimal) | 管理费率（%） |
| `cFee` | 数值(decimal) | 托管费率（%） |
| `durationYear` | 数值(decimal) | 存续期（年） |
| `pValue` | 数值(decimal) | 面值 |
| `minAmount` | 数值(decimal) | 起购金额（万元） |
| `expReturn` | 数值(decimal) | 预期收益率 |
| `benchmark` | 字符串 | 业绩比较基准 |
| `status` | 字符串 | 状态：D 存续 / I 发行 / L 上市 / S 终止 |
| `investType` | 字符串 | 投资风格 |
| `type` | 字符串 | 类型：开放式 / 封闭式 |
| `trustee` | 字符串 | 受托人 |
| `purcStartdate` | 字符串 | 申购起始日 YYYYMMDD |
| `redmStartdate` | 字符串 | 赎回起始日 YYYYMMDD |
| `market` | 字符串 | 市场：E 场内 / O 场外 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fund_basic` 的同名列。

<a id="ep-fund-nav-history"></a>

### `/openapi/v1/fund/nav/history` — 基金净值历史（单位 / 累计 / 复权）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundDateRangeForm`（分页） · **响应 data** `List<FundNavModel>`

基金净值历史（单位 / 累计 / 复权）。
适合算收益率、画净值曲线。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 基金 / ETF 代码（带交易所或场外后缀）。**必填**。<br>**示例**：<br>- ETF 场内：`"510300.SH"`（沪深 300ETF）/ `"159919.SZ"`<br>- 公募场外：`"110011.OF"`（易方达蓝筹） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空，不传时取最近 60 自然日窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `FundNavModel` — 基金净值模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `annDate` | 字符串 | 公告日期 YYYYMMDD |
| `navDate` | 字符串 | 净值日期 YYYYMMDD |
| `unitNav` | 数值(decimal) | 单位净值 |
| `accumNav` | 数值(decimal) | 累计净值 |
| `accumDiv` | 数值(decimal) | 累计分红 |
| `netAsset` | 数值(decimal) | 资产净值（元） |
| `totalNetasset` | 数值(decimal) | 合计资产净值（元，多份额合并） |
| `adjNav` | 数值(decimal) | 复权单位净值（适合算收益率） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fund_nav` 的同名列。

<a id="ep-fund-dividend"></a>

### `/openapi/v1/fund/dividend` — 基金分红记录（按公告日倒序）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundDateRangeForm`（分页） · **响应 data** `List<FundDividendModel>`

基金分红记录（按公告日倒序）。
默认不限制日期窗口（分红条数本身少）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 基金 / ETF 代码（带交易所或场外后缀）。**必填**。<br>**示例**：<br>- ETF 场内：`"510300.SH"`（沪深 300ETF）/ `"159919.SZ"`<br>- 公募场外：`"110011.OF"`（易方达蓝筹） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空，不传时取最近 60 自然日窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `FundDividendModel` — 基金分红记录模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | TS代码 |
| `annDate` | 字符串 | 公告日期 YYYYMMDD |
| `impAnndate` | 字符串 | 分红实施公告日 YYYYMMDD |
| `baseDate` | 字符串 | 分红基准日 YYYYMMDD |
| `divProc` | 字符串 | 分红进度（如 "实施"、"预案"） |
| `recordDate` | 字符串 | 权益登记日 YYYYMMDD |
| `exDate` | 字符串 | 除息日 YYYYMMDD |
| `payDate` | 字符串 | 派息日 YYYYMMDD |
| `earpayDate` | 字符串 | 收益支付日 YYYYMMDD |
| `netExDate` | 字符串 | 净值除权日 YYYYMMDD |
| `divCash` | 数值(decimal) | 每份分红金额（元） |
| `baseUnit` | 数值(decimal) | 基准基金份额 |
| `earDistr` | 数值(decimal) | 已分配收益（元） |
| `earAmount` | 数值(decimal) | 分红总额（元） |
| `accountDate` | 字符串 | 入账日 YYYYMMDD |
| `baseYear` | 字符串 | 分红年度（如 "2023" / "2024 上半年"） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fund_div` 的同名列。

<a id="ep-fund-portfolio"></a>

### `/openapi/v1/fund/portfolio` — 基金持仓（前十大重仓股，按报告期）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundPortfolioForm`（分页） · **响应 data** `List<FundPortfolioModel>`

基金持仓（前十大重仓股，按报告期）。
endDate 为空时自动取最新报告期。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 基金代码（带后缀）。**必填**。<br>例如 `"110011.OF"`（易方达蓝筹）/ `"510300.SH"`（沪深 300ETF）。 |
| `endDate` | 字符串 |  |  | 报告期截止日，格式 `YYYYMMDD`（季末日）。<br>- `"20260331"` —— 一季报<br>- `"20260630"` —— 半年报<br>- `"20260930"` —— 三季报<br>- `"20261231"` —— 年报<br>可空。不传时取最新已披露的报告期。 |

**响应 `data`**：数组，每个元素为 `FundPortfolioModel` — 基金持仓模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 基金代码 |
| `annDate` | 字符串 | 公告日期 YYYYMMDD |
| `endDate` | 字符串 | 报告期 YYYYMMDD（季末） |
| `symbol` | 字符串 | 持仓股票代码（如 600519.SH） |
| `mkv` | 数值(decimal) | 持仓市值（元） |
| `amount` | 数值(decimal) | 持仓数量（股） |
| `stkMkvRatio` | 数值(decimal) | 占基金净值比例（%） |
| `stkFloatRatio` | 数值(decimal) | 占股票流通股比例（%） |

<a id="ep-fund-manager-list"></a>

### `/openapi/v1/fund/manager/list` — 基金经理列表。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundListForm`（分页） · **响应 data** `List<FundManagerModel>`

基金经理列表。tsCode 与 managerName 至少一个必填。

- 仅传 tsCode → 该基金的所有经理（含历任）

- 仅传 managerName → 该经理管的所有基金

- 两者都传 → 精确组合

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 基金 / ETF 代码（精确匹配）。<br>例如 `"510300.SH"`（ETF）/ `"110011.OF"`（公募场外）。 |
| `nameKeyword` | 字符串 |  |  | 名称关键字（中文模糊匹配）。<br>例如 `"蓝筹"` / `"纳指"` / `"黄金"`。 |
| `fundType` | 字符串 |  |  | 基金类型。公募基金按 `"股票型"` / `"混合型"` / `"债券型"` 等筛选；<br>ETF 列表映射到 `etf_type`，如 `"纯境内"` / `"港股通"` / `"商品"`。 |
| `status` | 字符串 |  |  | 上市状态。ETF 列表映射到 `list_status`：`"L"` 已上市、`"D"` 已退市；<br>公募基金列表映射到自身的 `status`，按该数据源的枚举口径解释，不与 ETF 混用。 |
| `market` | 字符串 |  |  | 市场归属：公募基金 `"E"`（场内）/ `"O"`（场外）；ETF 列表当前不使用此过滤条件。 |
| `exchange` | 字符串 |  |  | 交易所：`"SH"` / `"SZ"` / `"BSE"`。仅 ETF 适用。 |
| `indexCode` | 字符串 |  |  | 跟踪指数代码（仅 ETF 适用），如 `"000300.SH"` 找跟踪沪深 300 的全部 ETF。 |
| `managerName` | 字符串 |  |  | 基金经理姓名（仅 manager/list 端点用），如 `"张坤"` 查张坤管理的全部基金。 |

**响应 `data`**：数组，每个元素为 `FundManagerModel` — 基金经理模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 基金代码 |
| `annDate` | 字符串 | 公告日期 YYYYMMDD |
| `name` | 字符串 | 经理姓名 |
| `gender` | 字符串 | 性别 M / F |
| `birthYear` | 字符串 | 出生年份 |
| `edu` | 字符串 | 学历 |
| `nationality` | 字符串 | 国籍 |
| `beginDate` | 字符串 | 任职起始日 YYYYMMDD |
| `endDate` | 字符串 | 任职截止日 YYYYMMDD（在任为空） |
| `resume` | 字符串 | 简历摘要 |

<a id="ep-fund-share-history"></a>

### `/openapi/v1/fund/share/history` — 基金规模份额历史（fund_share）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `FundDateRangeForm`（分页） · **响应 data** `List<FundShareModel>`

基金规模份额历史（fund_share）。
与 ETF 的 share-history 区别：fund_share 只有总份额，没有 NAV / 收盘价。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 基金 / ETF 代码（带交易所或场外后缀）。**必填**。<br>**示例**：<br>- ETF 场内：`"510300.SH"`（沪深 300ETF）/ `"159919.SZ"`<br>- 公募场外：`"110011.OF"`（易方达蓝筹） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空，不传时取最近 60 自然日窗口。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空，不传时取最新交易日。 |

**响应 `data`**：数组，每个元素为 `FundShareModel` — 基金规模历史模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 基金代码 |
| `tradeDate` | 字符串 | 交易日 YYYYMMDD |
| `fdShare` | 数值(decimal) | 基金份额（亿份） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `fund_share` 的同名列。

<a id="ep-fund-sales-ratio"></a>

### `/openapi/v1/fund/sales/ratio` — 各渠道公募基金销售保有规模占比（`fund_sales_ratio`，年度）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `BasicExtQueryForm`（分页） · **响应 data** `List<FundSalesRatioModel>`

各渠道公募基金销售保有规模占比（`fund_sales_ratio`，年度）。

可按 year 精确 / startYear-endYear 区间过滤。反映银行 / 券商 / 直销 / 第三方
等渠道在公募保有中的占比变化趋势。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `keyword` | 字符串 |  |  | 通用关键字（按表内最关键文本列模糊匹配，参类级注释）。 |
| `year` | 整数 |  |  | 年度（fund-sales-ratio / fund-sales-vol 用）。 |
| `startYear` | 整数 |  |  | 起始年度（fund-sales-ratio 区间）。 |
| `endYear` | 整数 |  |  | 结束年度（fund-sales-ratio 区间）。 |
| `quarter` | 字符串 |  |  | 季度（fund-sales-vol，如 "1"/"2"/"3"/"4" 或 "Q1"/...）。 |
| `startDate` | 字符串 |  |  | 起始日期 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期 `YYYYMMDD`。 |
| `country` | 字符串 |  |  | 国家代码（eco-cal）。 |
| `currency` | 字符串 |  |  | 货币代码（eco-cal，USD/EUR/CNY/...）。 |
| `ptype` | 字符串 |  |  | 政策类型（policy-npr）。 |
| `puborg` | 字符串 |  |  | 发布机构（policy-npr）。 |
| `exchange` | 字符串 |  |  | 交易所（futures-weekly-detail，DCE/CFFEX/CZCE/SHFE/INE）。 |
| `prd` | 字符串 |  |  | 期货品种代码（futures-weekly-detail，如 CU/RB/IF）。 |

**响应 `data`**：数组，每个元素为 `FundSalesRatioModel` — 各渠道公募基金销售保有规模占比（`fund_sales_ratio`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `year` | 整数 | 年度 |
| `bank` | 数值(decimal) | 银行系占比（%） |
| `secComp` | 数值(decimal) | 券商系占比（%） |
| `fundComp` | 数值(decimal) | 基金公司直销占比（%） |
| `indepComp` | 数值(decimal) | 独立销售机构占比（%） |
| `rests` | 数值(decimal) | 其他渠道占比（%） |

<a id="ep-fund-sales-vol"></a>

### `/openapi/v1/fund/sales/vol` — 销售机构公募基金保有规模 + 排名（`fund_sales_vol`，季度）。

**方法** GET/POST · **scope** `fund`（ultra 起） · **请求 form** `BasicExtQueryForm`（分页） · **响应 data** `List<FundSalesVolModel>`

销售机构公募基金保有规模 + 排名（`fund_sales_vol`，季度）。

可按 year / quarter / keyword（按销售机构名模糊）过滤。
用于看头部代销机构每季度的规模变化与排名波动。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `keyword` | 字符串 |  |  | 通用关键字（按表内最关键文本列模糊匹配，参类级注释）。 |
| `year` | 整数 |  |  | 年度（fund-sales-ratio / fund-sales-vol 用）。 |
| `startYear` | 整数 |  |  | 起始年度（fund-sales-ratio 区间）。 |
| `endYear` | 整数 |  |  | 结束年度（fund-sales-ratio 区间）。 |
| `quarter` | 字符串 |  |  | 季度（fund-sales-vol，如 "1"/"2"/"3"/"4" 或 "Q1"/...）。 |
| `startDate` | 字符串 |  |  | 起始日期 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期 `YYYYMMDD`。 |
| `country` | 字符串 |  |  | 国家代码（eco-cal）。 |
| `currency` | 字符串 |  |  | 货币代码（eco-cal，USD/EUR/CNY/...）。 |
| `ptype` | 字符串 |  |  | 政策类型（policy-npr）。 |
| `puborg` | 字符串 |  |  | 发布机构（policy-npr）。 |
| `exchange` | 字符串 |  |  | 交易所（futures-weekly-detail，DCE/CFFEX/CZCE/SHFE/INE）。 |
| `prd` | 字符串 |  |  | 期货品种代码（futures-weekly-detail，如 CU/RB/IF）。 |

**响应 `data`**：数组，每个元素为 `FundSalesVolModel` — 销售机构公募基金销售保有规模（`fund_sales_vol`）—— OpenAPI 模型。

| 字段 | 类型 | 说明 |
|---|---|---|
| `year` | 整数 | 年度 |
| `quarter` | 字符串 | 季度 |
| `instName` | 字符串 | 销售机构名称 |
| `fundScale` | 数值(decimal) | 公募基金保有规模（亿元） |
| `scale` | 数值(decimal) | 总保有规模（亿元） |
| `rank` | 整数 | 排名 |

<a id="scope-bond"></a>

## `bond` — 可转债 + 国债逆回购 + 国债收益率曲线 + 债券大宗

> 最低套餐：🔒 **ultra**（含更高档）· 12 个端点

<a id="ep-bond-cb-list"></a>

### `/openapi/v1/bond/cb/list` — 可转债列表筛选（按代码 / 正股代码 / 简称关键字 / 评级）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondListForm`（分页） · **响应 data** `List<CbBasicInfoModel>`

可转债列表筛选（按代码 / 正股代码 / 简称关键字 / 评级）。所有字段可选。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 可转债代码（精确匹配）。<br>例如 `"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）。 |
| `stkCode` | 字符串 |  |  | 正股代码（精确匹配）。用于"找正股是茅台的转债" → `stkCode="600519.SH"`。 |
| `nameKeyword` | 字符串 |  |  | 简称关键字（中文模糊匹配，匹配可转债简称或正股简称）。<br>例如 `"电气"` / `"茅台"`。 |
| `issueRating` | 字符串 |  |  | 信用评级（精确匹配）。<br>- `"AAA"` —— 最高级<br>- `"AA+"` / `"AA"` / `"AA-"`<br>- `"A+"` 及以下 —— 评级偏低，违约风险增加 |

**响应 `data`**：数组，每个元素为 `CbBasicInfoModel` — 可转债基础信息（cb_basic_info）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 转债代码（如 113008.SH / 123100.SZ） |
| `bondFullName` | 字符串 | 转债全称 |
| `bondShortName` | 字符串 | 转债简称 |
| `stkCode` | 字符串 | 正股代码 |
| `stkShortName` | 字符串 | 正股简称 |
| `maturity` | 数值(decimal) | 期限（年） |
| `par` | 数值(decimal) | 面值 |
| `issuePrice` | 数值(decimal) | 发行价格 |
| `issueSize` | 数值(decimal) | 发行规模（亿元） |
| `listDate` | 字符串 | 上市日期 YYYYMMDD |
| `delistDate` | 字符串 | 摘牌日期 YYYYMMDD |
| `convPrice` | 数值(decimal) | 当前转股价 |
| `maturityDate` | 字符串 | 到期日 YYYYMMDD |
| `couponRate` | 数值(decimal) | 票面利率（%；多档时取首档） |
| `issueRating` | 字符串 | 信用评级（如 AAA / AA+） |

<a id="ep-bond-cb-daily"></a>

### `/openapi/v1/bond/cb/daily` — 可转债日 K 线（含纯债价值 / 转股价值 / 溢价率）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbDailyModel>`

可转债日 K 线（含纯债价值 / 转股价值 / 溢价率）。tsCode 必填，缺日期默认最近 60 天。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbDailyModel` — 可转债日 K 线（cb_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 可转债代码（带交易所后缀），如 `"113008.SH"` / `"123100.SZ"`。 |
| `tradeDate` | 字符串 | 交易日，格式 `YYYYMMDD`。 |
| `preClose` | 数值(decimal) | 前收盘价（元）。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `chg` | 数值(decimal) | 涨跌额 |
| `pctChg` | 数值(decimal) | 涨跌幅（%） |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（千元） |
| `bondValue` | 数值(decimal) | 纯债价值 |
| `bondOverRate` | 数值(decimal) | 纯债溢价率（%） |
| `cbValue` | 数值(decimal) | 转股价值 |
| `cbOverRate` | 数值(decimal) | 转股溢价率（%） |

<a id="ep-bond-cb-factor"></a>

### `/openapi/v1/bond/cb/factor` — 可转债技术因子（cb_factor_pro，含 OHLCV 与 JSONB 动态因子）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbFactorProModel>`

可转债技术因子（cb_factor_pro，含 OHLCV 与 JSONB 动态因子）。tsCode 必填。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbFactorProModel` — 可转债技术因子（cb_factor_pro）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 可转债代码（带交易所后缀），如 `"113008.SH"` / `"123100.SZ"`。 |
| `tradeDate` | 字符串 | 交易日，格式 `YYYYMMDD`。 |
| `open` | 数值(decimal) | 开盘价（元）。 |
| `close` | 数值(decimal) | 收盘价（元）。 |
| `high` | 数值(decimal) | 最高价（元）。 |
| `low` | 数值(decimal) | 最低价（元）。 |
| `vol` | 数值(decimal) | 成交量（手）。 |
| `amount` | 数值(decimal) | 成交额（千元）。 |
| `pctChange` | 数值(decimal) | 涨跌幅（%）。 |
| `factorData` | 字符串 | PG JSONB 列原始文本，包含动态因子（如 `ma_bfq_5` / `macd` / `rsi_6` / `kdj_k`）。<br>客户端按需自行解析。例如：<br>```<br>{"ma_bfq_5": 102.3, "macd": 0.45, "rsi_6": 55.2, "kdj_k": 70.1, ...}<br>``` |

<a id="ep-bond-cb-issue"></a>

### `/openapi/v1/bond/cb/issue` — 可转债发行（cb_issue）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbIssueModel>`

可转债发行（cb_issue）。tsCode 必填，按 ann_date 倒序，可选 startDate/endDate 切窗。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbIssueModel` — 可转债发行（cb_issue）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 转债代码 |
| `annDate` | 字符串 | 公告日 YYYYMMDD |
| `resAnnDate` | 字符串 | 中签结果公告日 YYYYMMDD |
| `planIssueSize` | 数值(decimal) | 计划发行规模（亿元） |
| `issueSize` | 数值(decimal) | 实际发行规模（亿元） |
| `issuePrice` | 数值(decimal) | 发行价格 |
| `issueType` | 字符串 | 发行方式 |
| `issueCost` | 数值(decimal) | 发行费用 |
| `onlWinningRate` | 数值(decimal) | 网上中签率（%） |
| `shdRationPrice` | 数值(decimal) | 老股东配售价 |
| `offlDeposit` | 数值(decimal) | 网下保证金比例 |
| `leadUnderwriter` | 字符串 | 主承销商 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `cb_issue` 的同名列。

<a id="ep-bond-cb-call"></a>

### `/openapi/v1/bond/cb/call` — 可转债赎回信息（cb_call）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbCallModel>`

可转债赎回信息（cb_call）。覆盖到期 / 强赎 / 回售。tsCode 必填，按 ann_date 倒序。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbCallModel` — 可转债赎回信息（cb_call）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 转债代码 |
| `callType` | 字符串 | 赎回类型：到期赎回 / 强赎 / 回售 等 |
| `isCall` | 字符串 | 是否实际触发赎回 Y / N |
| `annDate` | 字符串 | 公告日 YYYYMMDD |
| `callDate` | 字符串 | 赎回日 YYYYMMDD |
| `callPrice` | 数值(decimal) | 赎回价（不含税） |
| `callPriceTax` | 数值(decimal) | 赎回价（含税） |
| `callVol` | 数值(decimal) | 赎回数量（万张） |
| `callAmount` | 数值(decimal) | 赎回金额（亿元） |
| `paymentDate` | 字符串 | 兑付日 YYYYMMDD |
| `callRegDate` | 字符串 | 赎回登记日 YYYYMMDD |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `cb_call` 的同名列。

<a id="ep-bond-cb-rate"></a>

### `/openapi/v1/bond/cb/rate` — 可转债票面利率分档（cb_rate，每只转债 5–7 行）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbRateModel>`

可转债票面利率分档（cb_rate，每只转债 5–7 行）。tsCode 必填，不切日期。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbRateModel` — 可转债票面利率（cb_rate）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 转债代码 |
| `rateFreq` | 整数 | 计息频率（次 / 年） |
| `rateStartDate` | 字符串 | 计息起始日 YYYYMMDD |
| `rateEndDate` | 字符串 | 计息截止日 YYYYMMDD |
| `couponRate` | 数值(decimal) | 票面利率（%） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `cb_rate` 的同名列。

<a id="ep-bond-cb-price-chg"></a>

### `/openapi/v1/bond/cb/price-chg` — 可转债转股价变动（cb_price_chg）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbPriceChgModel>`

可转债转股价变动（cb_price_chg）。tsCode 必填，按 change_date 倒序。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbPriceChgModel` — 可转债转股价变动（cb_price_chg）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 转债代码 |
| `bondShortName` | 字符串 | 简称（冗余） |
| `publishDate` | 字符串 | 公告日 YYYYMMDD |
| `changeDate` | 字符串 | 转股价生效日 YYYYMMDD |
| `convertPriceInitial` | 数值(decimal) | 初始转股价 |
| `convertpriceBef` | 数值(decimal) | 调整前转股价 |
| `convertpriceAft` | 数值(decimal) | 调整后转股价 |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `cb_price_chg` 的同名列。

<a id="ep-bond-cb-share"></a>

### `/openapi/v1/bond/cb/share` — 可转债转股结果（cb_share）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<CbShareModel>`

可转债转股结果（cb_share）。tsCode 必填，按 end_date 倒序。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `CbShareModel` — 可转债转股结果（cb_share）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 可转债代码（带交易所后缀），如 `"113008.SH"`。 |
| `bondShortName` | 字符串 | 可转债简称，如 `"电气转债"`。 |
| `publishDate` | 字符串 | 公告日 YYYYMMDD |
| `endDate` | 字符串 | 截止日 YYYYMMDD（按 end_date 唯一） |
| `issueSize` | 数值(decimal) | 发行规模 |
| `convertPriceInitial` | 数值(decimal) | 初始转股价 |
| `convertPrice` | 数值(decimal) | 当前转股价 |
| `convertVal` | 数值(decimal) | 转股金额（区间内） |
| `convertVol` | 数值(decimal) | 转股数量 |
| `convertRatio` | 数值(decimal) | 转股比例（区间内） |
| `accConvertVal` | 数值(decimal) | 累计转股金额 |
| `accConvertVol` | 数值(decimal) | 累计转股数量 |
| `accConvertRatio` | 数值(decimal) | 累计转股比例 |
| `remainSize` | 数值(decimal) | 剩余规模 |
| `totalShares` | 数值(decimal) | 总股本（正股，万股） |

<a id="ep-bond-repo-daily"></a>

### `/openapi/v1/bond/repo/daily` — 国债逆回购日行情（repo_daily）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondDateRangeForm`（分页） · **响应 data** `List<RepoDailyModel>`

国债逆回购日行情（repo_daily）。tsCode 必填（如 204001.SH = GC001）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 | ✅ |  | 债券代码（带交易所后缀）。**必填**。<br>**示例**：<br>- 可转债：`"113008.SH"`（沪市）/ `"123100.SZ"` / `"127XXX.SH"`（深市）<br>- 国债逆回购：`"204001.SH"`（GC001）/ `"131810.SZ"`（R-001） |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |

**响应 `data`**：数组，每个元素为 `RepoDailyModel` — 债券回购日行情（repo_daily）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 回购代码（带交易所后缀），如 `"204001.SH"`（GC001）/ `"131810.SZ"`（R-001）。 |
| `tradeDate` | 字符串 | 交易日，格式 `YYYYMMDD`。 |
| `repoMaturity` | 字符串 | 回购期限。<br>- `"GC001"` —— 1 天（最常用，反映短期资金面）<br>- `"GC007"` —— 7 天<br>- `"GC014"` —— 14 天<br>- `"GC028"` —— 28 天<br>- `"GC091"` —— 91 天<br>- `"GC182"` —— 182 天 |
| `preClose` | 数值(decimal) | 前收盘价。 |
| `open` | 数值(decimal) | 开盘价。 |
| `high` | 数值(decimal) | 最高价。 |
| `low` | 数值(decimal) | 最低价。 |
| `close` | 数值(decimal) | 收盘价。 |
| `weight` | 数值(decimal) | 加权平均价 |
| `weightR` | 数值(decimal) | 加权平均利率（%） |
| `amount` | 数值(decimal) | 成交额（千元） |
| `num` | 整数 | 成交笔数 |

<a id="ep-bond-yc"></a>

### `/openapi/v1/bond/yc` — 国债收益率曲线（yc_cb）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondMarketForm`（分页） · **响应 data** `List<YcCbModel>`

国债收益率曲线（yc_cb）。

建议用法：单日全期限做"利率曲线快照"，区间单期限做"利率走势"。
curveType（0 到期 / 1 即期）+ curveTerm（年）可选过滤。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 单日，格式 `YYYYMMDD`。与 `startDate` / `endDate` 二选一。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。 |
| `tsCode` | 字符串 |  |  | 债券代码（精确匹配）。可选过滤单只。 |
| `curveType` | 字符串 |  |  | 收益率曲线类型（仅 `/bond/yc` 端点用）。<br>- `"0"` —— 到期收益率（最常用）<br>- `"1"` —— 即期收益率 |
| `curveTerm` | 字符串 |  |  | 收益率曲线期限（年，仅 `/bond/yc` 端点用）。<br>**常用值**：<br>- `"0.25"` —— 3 个月<br>- `"1"` —— 1 年<br>- `"5"` —— 5 年<br>- `"10"` —— 10 年（最常关注的长端基准）<br>可空 = 返回全期限曲线（画图用）；指定 = 取该期限的时间序列。 |

**响应 `data`**：数组，每个元素为 `YcCbModel` — 国债收益率曲线（yc_cb）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日 YYYYMMDD |
| `tsCode` | 字符串 | 曲线代码（如 1001=国债 / 1002=企业债 等） |
| `curveName` | 字符串 | 曲线名称 |
| `curveType` | 字符串 | 0 到期 / 1 即期 |
| `curveTerm` | 数值(decimal) | 期限（年），如 0.25 / 1 / 5 / 10 |
| `yieldRate` | 数值(decimal) | 收益率（%） |

<a id="ep-bond-blk"></a>

### `/openapi/v1/bond/blk` — 债券大宗交易（bond_blk，按 trade_date+ts_code+price 唯一）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondMarketForm`（分页） · **响应 data** `List<BondBlkModel>`

债券大宗交易（bond_blk，按 trade_date+ts_code+price 唯一）。
至少传 tradeDate 或 startDate/endDate；tsCode 可选。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 单日，格式 `YYYYMMDD`。与 `startDate` / `endDate` 二选一。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。 |
| `tsCode` | 字符串 |  |  | 债券代码（精确匹配）。可选过滤单只。 |
| `curveType` | 字符串 |  |  | 收益率曲线类型（仅 `/bond/yc` 端点用）。<br>- `"0"` —— 到期收益率（最常用）<br>- `"1"` —— 即期收益率 |
| `curveTerm` | 字符串 |  |  | 收益率曲线期限（年，仅 `/bond/yc` 端点用）。<br>**常用值**：<br>- `"0.25"` —— 3 个月<br>- `"1"` —— 1 年<br>- `"5"` —— 5 年<br>- `"10"` —— 10 年（最常关注的长端基准）<br>可空 = 返回全期限曲线（画图用）；指定 = 取该期限的时间序列。 |

**响应 `data`**：数组，每个元素为 `BondBlkModel` — 债券大宗交易（bond_blk）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日 YYYYMMDD |
| `tsCode` | 字符串 | 债券代码 |
| `name` | 字符串 | 简称 |
| `price` | 数值(decimal) | 成交价 |
| `vol` | 数值(decimal) | 成交量（手） |
| `amount` | 数值(decimal) | 成交额（千元） |

> 其中 1 个字段源码未写注释，说明补自 Tushare 接口 `bond_blk` 的同名列。

<a id="ep-bond-blk-detail"></a>

### `/openapi/v1/bond/blk-detail` — 债券大宗交易明细（bond_blk_detail，含买卖营业部）。

**方法** GET/POST · **scope** `bond`（ultra 起） · **请求 form** `BondMarketForm`（分页） · **响应 data** `List<BondBlkDetailModel>`

债券大宗交易明细（bond_blk_detail，含买卖营业部）。
至少传 tradeDate 或 startDate/endDate；tsCode 可选。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tradeDate` | 字符串 |  |  | 单日，格式 `YYYYMMDD`。与 `startDate` / `endDate` 二选一。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。 |
| `tsCode` | 字符串 |  |  | 债券代码（精确匹配）。可选过滤单只。 |
| `curveType` | 字符串 |  |  | 收益率曲线类型（仅 `/bond/yc` 端点用）。<br>- `"0"` —— 到期收益率（最常用）<br>- `"1"` —— 即期收益率 |
| `curveTerm` | 字符串 |  |  | 收益率曲线期限（年，仅 `/bond/yc` 端点用）。<br>**常用值**：<br>- `"0.25"` —— 3 个月<br>- `"1"` —— 1 年<br>- `"5"` —— 5 年<br>- `"10"` —— 10 年（最常关注的长端基准）<br>可空 = 返回全期限曲线（画图用）；指定 = 取该期限的时间序列。 |

**响应 `data`**：数组，每个元素为 `BondBlkDetailModel` — 债券大宗交易明细（bond_blk_detail）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeDate` | 字符串 | 交易日，格式 `YYYYMMDD`。 |
| `tsCode` | 字符串 | 债券代码（带交易所后缀）。 |
| `name` | 字符串 | 债券中文简称。 |
| `price` | 数值(decimal) | 大宗交易成交价（元）。 |
| `vol` | 数值(decimal) | 成交量（手）。 |
| `amount` | 数值(decimal) | 成交金额（千元）。 |
| `buyDp` | 字符串 | 买方营业部（如 `"中信证券股份有限公司北京呼家楼营业部"`）。 |
| `sellDp` | 字符串 | 卖方营业部。 |

<a id="scope-forex"></a>

## `forex` — 外汇基础 + 日线

> 最低套餐：🔒 **ultra**（含更高档）· 2 个端点

<a id="ep-forex-obasic"></a>

### `/openapi/v1/forex/obasic` — 外汇产品基础信息（`forex_obasic`）。

**方法** GET/POST · **scope** `forex`（ultra 起） · **请求 form** `ForexQueryForm`（分页） · **响应 data** `List<ForexObasicModel>`

外汇产品基础信息（`forex_obasic`）。

海外外汇 / CFD 产品的元数据：产品分类、交易商、最小 / 最大交易单位、
点 / 点值、目标点差、最小止损距离、交易时段、休市时段。

可按 `tsCode` / `classify` / `exchange` 任意组合过滤；
全部为空时按 `ts_code` 升序返回前 N 行。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 外汇代码，如 `"USDCNH.FXCM"` / `"EURUSD.FXCM"`。可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空（仅 daily 端点用）。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空（仅 daily 端点用）。 |
| `classify` | 字符串 |  |  | 分类（仅 obasic 端点用）：如 `"FX"` 外汇 / `"CFD"` 差价合约。可空。 |
| `exchange` | 字符串 |  |  | 交易商（仅 obasic 端点用）：如 `"FXCM"` / `"OANDA"`。可空。 |

**响应 `data`**：数组，每个元素为 `ForexObasicModel` — 外汇基础信息 OpenAPI 模型（对应 PG 表 `forex_obasic`，Tushare `fx_obasic` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 外汇代码（如 USDCNH.FXCM / EURUSD.FXCM） |
| `name` | 字符串 | 名称 |
| `classify` | 字符串 | 分类（如 FX 外汇 / CFD 差价合约） |
| `exchange` | 字符串 | 交易商（如 FXCM / OANDA） |
| `minUnit` | 数值(decimal) | 最小交易单位 |
| `maxUnit` | 数值(decimal) | 最大交易单位 |
| `pip` | 数值(decimal) | 点 |
| `pipCost` | 数值(decimal) | 点值 |
| `targetSpread` | 数值(decimal) | 目标点差 |
| `minStopDistance` | 数值(decimal) | 最小止损距离 |
| `tradingHours` | 字符串 | 交易时间 |
| `breakTime` | 字符串 | 休市时间 |

<a id="ep-forex-daily"></a>

### `/openapi/v1/forex/daily` — 外汇日线行情（`forex_daily`）。

**方法** GET/POST · **scope** `forex`（ultra 起） · **请求 form** `ForexQueryForm`（分页） · **响应 data** `List<ForexDailyModel>`

外汇日线行情（`forex_daily`）。

双边报价（bid 买价 / ask 卖价）的日 OHLC + 报价笔数 + 交易所。

`tsCode` 建议必填（不传则跨产品按 trade_date DESC 列），
`startDate` / `endDate` 可空，按 `YYYYMMDD`。

点差（spread）= ask_close − bid_close，由调用方按需计算。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `tsCode` | 字符串 |  |  | 外汇代码，如 `"USDCNH.FXCM"` / `"EURUSD.FXCM"`。可空。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空（仅 daily 端点用）。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空（仅 daily 端点用）。 |
| `classify` | 字符串 |  |  | 分类（仅 obasic 端点用）：如 `"FX"` 外汇 / `"CFD"` 差价合约。可空。 |
| `exchange` | 字符串 |  |  | 交易商（仅 obasic 端点用）：如 `"FXCM"` / `"OANDA"`。可空。 |

**响应 `data`**：数组，每个元素为 `ForexDailyModel` — 外汇日线行情 OpenAPI 模型（对应 PG 表 `forex_daily`，Tushare `fx_daily` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tsCode` | 字符串 | 外汇代码 |
| `tradeDate` | 整数(int64) | 交易日 （JSON 为 Unix epoch 毫秒时间戳） |
| `bidOpen` | 数值(decimal) | 买报价开盘价 |
| `bidClose` | 数值(decimal) | 买报价收盘价 |
| `bidHigh` | 数值(decimal) | 买报价最高价 |
| `bidLow` | 数值(decimal) | 买报价最低价 |
| `askOpen` | 数值(decimal) | 卖报价开盘价 |
| `askClose` | 数值(decimal) | 卖报价收盘价 |
| `askHigh` | 数值(decimal) | 卖报价最高价 |
| `askLow` | 数值(decimal) | 卖报价最低价 |
| `tickQty` | 整数(int64) | 报价笔数 |
| `exchange` | 字符串 | 交易所 |

<a id="scope-intl-macro"></a>

## `intl-macro` — 国际宏观（US 利率、HK HIBOR、国际 LIBOR、民间利率 GZ/WZ）

> 最低套餐：🔒 **ultra**（含更高档）· 9 个端点

<a id="ep-intl-macro-us-tycr"></a>

### `/openapi/v1/intl-macro/us-tycr` — 美国国债收益率曲线（`macro_us_tycr`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<UsTycrModel>`

美国国债收益率曲线（`macro_us_tycr`）。

1M / 2M / 3M / 4M / 6M / 1Y / 2Y / 3Y / 5Y / 7Y / 10Y / 20Y / 30Y 共 13 个期限。
用于判断曲线形态、计算期限利差（`y10 - m3`、`y10 - y2`）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `UsTycrModel` — 美国国债收益率曲线 OpenAPI 模型 （对应 PG 表 `macro_us_tycr`，Tushare `us_tycr` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `m1` | 数值(decimal) | 1 月期收益率 |
| `m2` | 数值(decimal) | 2 月期收益率 |
| `m3` | 数值(decimal) | 3 月期收益率 |
| `m4` | 数值(decimal) | 4 月期收益率 |
| `m6` | 数值(decimal) | 6 月期收益率 |
| `y1` | 数值(decimal) | 1 年期收益率 |
| `y2` | 数值(decimal) | 2 年期收益率 |
| `y3` | 数值(decimal) | 3 年期收益率 |
| `y5` | 数值(decimal) | 5 年期收益率 |
| `y7` | 数值(decimal) | 7 年期收益率 |
| `y10` | 数值(decimal) | 10 年期收益率 |
| `y20` | 数值(decimal) | 20 年期收益率 |
| `y30` | 数值(decimal) | 30 年期收益率 |

<a id="ep-intl-macro-us-trycr"></a>

### `/openapi/v1/intl-macro/us-trycr` — 美国国债实际收益率曲线（`macro_us_trycr`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<UsTrycrModel>`

美国国债实际收益率曲线（`macro_us_trycr`）。

5Y / 7Y / 10Y / 20Y / 30Y，TIPS 通胀调整后收益率。
与 us-tycr 同期限相减可估算市场隐含通胀。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `UsTrycrModel` — 美国国债实际收益率曲线 OpenAPI 模型 （对应 PG 表 `macro_us_trycr`，Tushare `us_trycr` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `y5` | 数值(decimal) | 5 年期实际收益率 |
| `y7` | 数值(decimal) | 7 年期实际收益率 |
| `y10` | 数值(decimal) | 10 年期实际收益率 |
| `y20` | 数值(decimal) | 20 年期实际收益率 |
| `y30` | 数值(decimal) | 30 年期实际收益率 |

<a id="ep-intl-macro-us-tbr"></a>

### `/openapi/v1/intl-macro/us-tbr` — 美国短期国债利率（`macro_us_tbr`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<UsTbrModel>`

美国短期国债利率（`macro_us_tbr`）。

4w / 8w / 13w / 17w / 26w / 52w 共 6 个期限，每期限两个口径：
Bd（银行贴现率）+ Ce（等价票面收益率）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `UsTbrModel` — 美国短期国债利率 OpenAPI 模型 （对应 PG 表 `macro_us_tbr`，Tushare `us_tbr` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `w4Bd` | 数值(decimal) | 4 周 Bank Discount |
| `w4Ce` | 数值(decimal) | 4 周 Coupon Equivalent |
| `w8Bd` | 数值(decimal) | 8 周 Bank Discount |
| `w8Ce` | 数值(decimal) | 8 周 Coupon Equivalent |
| `w13Bd` | 数值(decimal) | 13 周 Bank Discount |
| `w13Ce` | 数值(decimal) | 13 周 Coupon Equivalent |
| `w17Bd` | 数值(decimal) | 17 周 Bank Discount |
| `w17Ce` | 数值(decimal) | 17 周 Coupon Equivalent |
| `w26Bd` | 数值(decimal) | 26 周 Bank Discount |
| `w26Ce` | 数值(decimal) | 26 周 Coupon Equivalent |
| `w52Bd` | 数值(decimal) | 52 周 Bank Discount |
| `w52Ce` | 数值(decimal) | 52 周 Coupon Equivalent |

<a id="ep-intl-macro-us-tltr"></a>

### `/openapi/v1/intl-macro/us-tltr` — 美国国债长期利率（`macro_us_tltr`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<UsTltrModel>`

美国国债长期利率（`macro_us_tltr`）。

LTC（Long-Term Composite >10Y）/ CMT（Constant Maturity Treasury）/
Extrapolation Factor。在 30Y 缺失时段美联储用 LTC 替代长端基准。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `UsTltrModel` — 美国国债长期利率 OpenAPI 模型 （对应 PG 表 `macro_us_tltr`，Tushare `us_tltr` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `ltc` | 数值(decimal) | Long-Term Composite (>10Yrs) |
| `cmt` | 数值(decimal) | Constant Maturity Treasury |
| `eFactor` | 数值(decimal) | Extrapolation Factor |

<a id="ep-intl-macro-us-trltr"></a>

### `/openapi/v1/intl-macro/us-trltr` — 美国国债长期实际利率平均值（`macro_us_trltr`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<UsTrltrModel>`

美国国债长期实际利率平均值（`macro_us_trltr`）。

单一指标 Long-Term Real Rate Average，通胀调整后的长端平均实际利率。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `UsTrltrModel` — 美国国债长期实际利率平均值 OpenAPI 模型 （对应 PG 表 `macro_us_trltr`，Tushare `us_trltr` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `ltrAvg` | 数值(decimal) | Long-Term Real Rate Average |

<a id="ep-intl-macro-hibor"></a>

### `/openapi/v1/intl-macro/hibor` — 香港银行间同业拆借利率（`macro_hibor`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<HiborModel>`

香港银行间同业拆借利率（`macro_hibor`）。

ON / 1W / 2W / 1M / 2M / 3M / 6M / 12M 共 8 个期限的港元 HIBOR。
港元贷款与香港房贷的主流定价基准。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `HiborModel` — 香港银行间同业拆借利率（HIBOR）OpenAPI 模型 （对应 PG 表 `macro_hibor`，Tushare `hibor` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `onRate` | 数值(decimal) | 隔夜利率（API: on） |
| `w1` | 数值(decimal) | 1 周利率（API: 1w） |
| `w2` | 数值(decimal) | 2 周利率（API: 2w） |
| `m1` | 数值(decimal) | 1 月利率（API: 1m） |
| `m2` | 数值(decimal) | 2 月利率（API: 2m） |
| `m3` | 数值(decimal) | 3 月利率（API: 3m） |
| `m6` | 数值(decimal) | 6 月利率（API: 6m） |
| `m12` | 数值(decimal) | 12 月利率（API: 12m） |

<a id="ep-intl-macro-libor"></a>

### `/openapi/v1/intl-macro/libor` — 伦敦银行间同业拆借利率（`macro_libor`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<LiborModel>`

伦敦银行间同业拆借利率（`macro_libor`）。

多币种支持（`currType` = USD/EUR/JPY/GBP/CHF，可选，默认全部），
7 个期限：ON / 1W / 1M / 2M / 3M / 6M / 12M。

**历史说明**：LIBOR 2023-06 起多数币种 / 期限被 SOFR / ESTR / TONA / SONIA 替代退役。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `LiborModel` — 伦敦银行间同业拆借利率（LIBOR）OpenAPI 模型 （对应 PG 表 `macro_libor`，Tushare `libor` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `currType` | 字符串 | 币种（USD/EUR/JPY/GBP/CHF） |
| `onRate` | 数值(decimal) | 隔夜利率（API: on） |
| `w1` | 数值(decimal) | 1 周利率（API: 1w） |
| `m1` | 数值(decimal) | 1 月利率（API: 1m） |
| `m2` | 数值(decimal) | 2 月利率（API: 2m） |
| `m3` | 数值(decimal) | 3 月利率（API: 3m） |
| `m6` | 数值(decimal) | 6 月利率（API: 6m） |
| `m12` | 数值(decimal) | 12 月利率（API: 12m） |

<a id="ep-intl-macro-gz-index"></a>

### `/openapi/v1/intl-macro/gz-index` — 广州民间借贷利率（`macro_gz_index`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<GzIndexModel>`

广州民间借贷利率（`macro_gz_index`）。

10D / 1M / 3M / 6M / 12M / long 共 6 个期限。
反映珠三角民间资金成本，作为正规渠道外的影子利率参考。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `GzIndexModel` — 广州民间借贷利率 OpenAPI 模型 （对应 PG 表 `macro_gz_index`，Tushare `gz_index` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `d10Rate` | 数值(decimal) | 10 天期利率 |
| `m1Rate` | 数值(decimal) | 1 月期利率 |
| `m3Rate` | 数值(decimal) | 3 月期利率 |
| `m6Rate` | 数值(decimal) | 6 月期利率 |
| `m12Rate` | 数值(decimal) | 12 月期利率 |
| `longRate` | 数值(decimal) | 长期利率 |

<a id="ep-intl-macro-wz-index"></a>

### `/openapi/v1/intl-macro/wz-index` — 温州民间借贷利率指数（`macro_wz_index`）。

**方法** GET/POST · **scope** `intl-macro`（ultra 起） · **请求 form** `IntlMacroQueryForm`（分页） · **响应 data** `List<WzIndexModel>`

温州民间借贷利率指数（`macro_wz_index`）。

7 个市场主体口径（中心 / 微贷 / 资管 / 直接 / 农村互助 等）+ 4 个期限（1M/3M/6M/12M）
+ 长期 + 综合指数 `compRate`。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期，格式 `YYYYMMDD`。可空。 |
| `endDate` | 字符串 |  |  | 结束日期，格式 `YYYYMMDD`。可空。 |
| `currType` | 字符串 |  |  | 币种（仅 libor 端点用）：`USD` / `EUR` / `JPY` / `GBP` / `CHF`。可空（默认 USD）。 |

**响应 `data`**：数组，每个元素为 `WzIndexModel` — 温州民间借贷利率指数 OpenAPI 模型 （对应 PG 表 `macro_wz_index`，Tushare `wz_index` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `compRate` | 数值(decimal) | 温州民间融资综合利率指数 |
| `centerRate` | 数值(decimal) | 民间借贷服务中心利率 |
| `microRate` | 数值(decimal) | 小额贷款公司放款利率 |
| `cmRate` | 数值(decimal) | 民间资本管理公司融资价格 |
| `sdbRate` | 数值(decimal) | 社会直接借贷利率 |
| `omRate` | 数值(decimal) | 其他市场主体利率 |
| `aaRate` | 数值(decimal) | 农村互助会互助金费率 |
| `m1Rate` | 数值(decimal) | 1 月期利率 |
| `m3Rate` | 数值(decimal) | 3 月期利率 |
| `m6Rate` | 数值(decimal) | 6 月期利率 |
| `m12Rate` | 数值(decimal) | 12 月期利率 |
| `longRate` | 数值(decimal) | 长期借贷利率 |

<a id="scope-news"></a>

## `news` — 实时新闻 / 资讯（news_list，按类型 / 关键字 / 时间筛选）

> 最低套餐：🔒 **ultra**（含更高档）· 2 个端点

<a id="ep-market-news-list"></a>

### `/openapi/v1/market/news/list` — 新闻列表（按类型 / 关键字 / 时间范围筛选）。

**方法** GET/POST · **scope** `news`（ultra 起） · **请求 form** `MarketNewsForm`（分页） · **响应 data** `List<MarketNewsModel>`

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `type` | 整数 |  |  | 新闻类型 ID（整数）。<br>具体 type 字典见 `POST /openapi/v1/market/news/types` 端点返回结果。 |
| `titleKeyword` | 字符串 |  |  | 标题模糊匹配关键字（中文）。<br>例如 `"降息"` / `"宁德时代"` / `"关税"`。 |
| `startDate` | 字符串 |  |  | 起始时间，格式 `YYYYMMDD`（如 `"20260424"`）。按 news_time 过滤。 |
| `endDate` | 字符串 |  |  | 结束时间，格式 `YYYYMMDD`。 |

**响应 `data`**：数组，每个元素为 `MarketNewsModel` — 新闻列表模型（对应 news_list）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | 整数(int64) | 新闻记录 ID（站内主键）。 |
| `newsTimeStr` | 字符串 | 新闻时间（字符串原文，便于直接展示） |
| `newsTime` | 整数(int64) | 新闻时间（带时区，便于排序 / 算时间差） （JSON 为 Unix epoch 毫秒时间戳） |
| `title` | 字符串 | 新闻标题。 |
| `channels` | 字符串 | 频道（CSV，多个用逗号分隔） |
| `score` | 字符串 | 评分 |
| `src` | 字符串 | 来源 |
| `type` | 整数 | 类型 |

<a id="ep-market-news-types"></a>

### `/openapi/v1/market/news/types` — 新闻类型字典（type → name）。

**方法** GET/POST · **scope** `news`（ultra 起） · **请求参数** 无 · **响应 data** `List<Map<String, String>>`

**响应 `data`**：`List<Map<String, String>>`（键值对数组，键名即列名）

<a id="scope-tmt"></a>

## `tmt` — TMT 票房 / 影视备案 / TW 电子（数据待补齐，暂不外卖）

> 最低套餐：🔒 **ultra**（含更高档）· 8 个端点

<a id="ep-tmt-bo-daily"></a>

### `/openapi/v1/tmt/bo-daily` — 电影日票房（`tmt_bo_daily`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<BoDailyModel>`

电影日票房（`tmt_bo_daily`）。

单日电影维度票房榜（含 day_amount / total / list_day / wom_index / up_ratio / rank）。

过滤：`startDate` / `endDate`（YYYYMMDD）+ `name` 影片名模糊匹配。

排序：date DESC + rank ASC。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `BoDailyModel` — 电影日票房 OpenAPI 模型（对应 PG 表 `tmt_bo_daily`，Tushare `bo_daily` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 影片名称 |
| `avgPrice` | 数值(decimal) | 平均票价 |
| `dayAmount` | 数值(decimal) | 单日票房（万） |
| `total` | 数值(decimal) | 累计票房（万） |
| `listDay` | 整数 | 上映天数 |
| `pPc` | 整数 | 场均人次 |
| `womIndex` | 数值(decimal) | 口碑指数 |
| `upRatio` | 数值(decimal) | 排片占比 |
| `rank` | 整数 | 排名 |

<a id="ep-tmt-bo-weekly"></a>

### `/openapi/v1/tmt/bo-weekly` — 电影周票房（`tmt_bo_weekly`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<BoWeeklyModel>`

电影周票房（`tmt_bo_weekly`）。

单周电影维度票房榜（`date` = 周一日期），字段同 bo-daily（但 day_amount → week_amount）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `BoWeeklyModel` — 电影周票房 OpenAPI 模型（对应 PG 表 `tmt_bo_weekly`，Tushare `bo_weekly` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期（周一日期） （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 影片名称 |
| `avgPrice` | 数值(decimal) | 平均票价 |
| `weekAmount` | 数值(decimal) | 周票房（万） |
| `total` | 数值(decimal) | 累计票房（万） |
| `listDay` | 整数 | 上映天数 |
| `pPc` | 整数 | 场均人次 |
| `womIndex` | 数值(decimal) | 口碑指数 |
| `upRatio` | 数值(decimal) | 排片占比 |
| `rank` | 整数 | 排名 |

<a id="ep-tmt-bo-monthly"></a>

### `/openapi/v1/tmt/bo-monthly` — 电影月票房（`tmt_bo_monthly`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<BoMonthlyModel>`

电影月票房（`tmt_bo_monthly`）。

单月电影维度票房榜（`date` = 月初日期）。
含 `listDate` 上映日期（原始字符串）和 `mRatio` 月度环比。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `BoMonthlyModel` — 电影月票房 OpenAPI 模型（对应 PG 表 `tmt_bo_monthly`，Tushare `bo_monthly` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期（月初 1 号） （JSON 为 Unix epoch 毫秒时间戳） |
| `name` | 字符串 | 影片名称 |
| `listDate` | 字符串 | 上映日期（原始字符串） |
| `avgPrice` | 数值(decimal) | 平均票价 |
| `monthAmount` | 数值(decimal) | 月度票房（万） |
| `listDay` | 整数 | 上映天数 |
| `pPc` | 整数 | 场均人次 |
| `womIndex` | 数值(decimal) | 口碑指数 |
| `mRatio` | 数值(decimal) | 月度环比 |
| `rank` | 整数 | 排名 |

<a id="ep-tmt-bo-cinema"></a>

### `/openapi/v1/tmt/bo-cinema` — 影院日票房（`tmt_bo_cinema`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<BoCinemaModel>`

影院日票房（`tmt_bo_cinema`）。

单日影院维度票房榜（按影院汇总，含 aud_count 观影人次 / att_ratio 上座率 /
day_showcount 排片场次）。单位：元。

过滤：`startDate` / `endDate` + `cName` 影院名称模糊匹配。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `BoCinemaModel` — 影院日票房 OpenAPI 模型（对应 PG 表 `tmt_bo_cinema`，Tushare `bo_cinema` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 整数(int64) | 日期 （JSON 为 Unix epoch 毫秒时间戳） |
| `cName` | 字符串 | 影院名称 |
| `audCount` | 整数 | 观影人次 |
| `attRatio` | 数值(decimal) | 上座率 |
| `dayAmount` | 数值(decimal) | 票房（元） |
| `dayShowcount` | 数值(decimal) | 排片场次 |
| `avgPrice` | 数值(decimal) | 平均票价 |
| `pPc` | 数值(decimal) | 单场人次 |
| `rank` | 整数 | 排名 |

<a id="ep-tmt-film-record"></a>

### `/openapi/v1/tmt/film-record` — 全国电影剧本备案（`tmt_film_record`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<FilmRecordModel>`

全国电影剧本备案（`tmt_film_record`）。

电影年度备案制信息（备案号 / 影片名 / 备案单位 / 编剧 / 备案结果 / 备案地等）。

过滤：`startDate` / `endDate` 公示日期范围（YYYYMMDD）+ `recNo` 精确备案号 +
`name` 影片名模糊匹配。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `FilmRecordModel` — 电影备案 OpenAPI 模型（对应 PG 表 `tmt_film_record`，Tushare `film_record` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `recNo` | 字符串 | 备案号 |
| `filmName` | 字符串 | 影片名 |
| `recOrg` | 字符串 | 备案单位 |
| `scriptWriter` | 字符串 | 编剧 |
| `recResult` | 字符串 | 备案结果 |
| `recArea` | 字符串 | 备案地（省） |
| `classified` | 字符串 | 备案类型 |
| `dateRange` | 字符串 | 备案期间（原始字符串） |
| `annDate` | 整数(int64) | 公示日期 （JSON 为 Unix epoch 毫秒时间戳） |

<a id="ep-tmt-teleplay-record"></a>

### `/openapi/v1/tmt/teleplay-record` — 全国电视剧备案（`tmt_teleplay_record`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<TeleplayRecordModel>`

全国电视剧备案（`tmt_teleplay_record`）。

电视剧备案登记表（许可证号 / 剧目名称 / 题材分类 / 类型 / 制作机构 / 集数 / 拍摄日期等）。
所有业务字段为 TEXT，原样保存。

过滤：`licenseKey` 精确许可证号 + `name` 剧目名模糊匹配。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `TeleplayRecordModel` — 电视剧备案 OpenAPI 模型（对应 PG 表 `tmt_teleplay_record`，Tushare `teleplay_record` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `licenseKey` | 字符串 | 许可证号（UK） |
| `name` | 字符串 | 剧目名称 |
| `classify` | 字符串 | 题材分类 |
| `types` | 字符串 | 类型 |
| `org` | 字符串 | 制作机构 |
| `reportDate` | 字符串 | 备案月份（原始字符串） |
| `episodes` | 字符串 | 集数 |
| `shootingDate` | 字符串 | 拍摄日期 |
| `prodCycle` | 字符串 | 制作周期 |
| `content` | 字符串 | 内容提要 |
| `proOpi` | 字符串 | 省局意见 |
| `deptOpi` | 字符串 | 总局意见 |
| `remarks` | 字符串 | 备注 |

<a id="ep-tmt-twincome"></a>

### `/openapi/v1/tmt/twincome` — 台湾电子产品月营收合计（`tmt_twincome`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<TwincomeModel>`

台湾电子产品月营收合计（`tmt_twincome`）。

台湾电子产品分类营收月度数据，`date` 格式 `YYYYMM`（VARCHAR 字符串比较）。
`item` 为产品代码（`8001` 合计 / `8002` 子分类等）。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `TwincomeModel` — 台湾电子月营收合计 OpenAPI 模型（对应 PG 表 `tmt_twincome`，Tushare `tmt_twincome` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 字符串 | 报告期 YYYYMM |
| `item` | 字符串 | 产品代码（8001/8002 等） |
| `opIncome` | 字符串 | 营业收入 |

<a id="ep-tmt-twincome-detail"></a>

### `/openapi/v1/tmt/twincome-detail` — 台湾电子月营收明细（`tmt_twincome_detail`）。

**方法** GET/POST · **scope** `tmt`（ultra 起） · **请求 form** `TmtQueryForm`（分页） · **响应 data** `List<TwincomeDetailModel>`

台湾电子月营收明细（`tmt_twincome_detail`）。

细化到公司代码 `symbol` 的月度营收 + 合并营业收入。
`date` 格式 `YYYYMM`。

**请求参数**

| 参数 | 类型 | 必填 | 默认 | 说明 |
|---|---|---|---|---|
| `page` | 整数 |  | `1` | 第几页，从 1 起。默认 1。0 / 负数会被当成 1。 |
| `size` | 整数 |  | `50` | 每页记录数。默认 50，硬上限 100。<br>传入超过 100 时会被自动截断到 100（不报错）。 |
| `startDate` | 字符串 |  |  | 起始日期。可空。<br>BO / film-record 用 `YYYYMMDD`；twincome / twincome-detail 用 `YYYYMM`。 |
| `endDate` | 字符串 |  |  | 结束日期。可空。同上。 |
| `name` | 字符串 |  |  | 影片 / 影院 / 剧目名称模糊匹配（BO 端点 + teleplay-record / film-record 用，可空）。 |
| `cName` | 字符串 |  |  | 影院名称模糊匹配（仅 bo-cinema 端点用，可空，与 name 互斥）。 |
| `recNo` | 字符串 |  |  | 备案号（仅 film-record 端点用，精确匹配，可空）。 |
| `licenseKey` | 字符串 |  |  | 许可证号（仅 teleplay-record 端点用，精确匹配，可空）。 |
| `item` | 字符串 |  |  | 台湾电子产品代码（仅 twincome / twincome-detail 端点用，可空），如 `8001` 合计 / `8002` 子分类。 |
| `symbol` | 字符串 |  |  | 台湾电子公司代码（仅 twincome-detail 端点用，可空）。 |

**响应 `data`**：数组，每个元素为 `TwincomeDetailModel` — 台湾电子月营收明细 OpenAPI 模型（对应 PG 表 `tmt_twincome_detail`，Tushare `tmt_twincomedetail` 接口）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `date` | 字符串 | 报告期 YYYYMM |
| `item` | 字符串 | 产品代码 |
| `symbol` | 字符串 | 公司代码 |
| `opIncome` | 字符串 | 营业收入 |
| `consopIncome` | 字符串 | 合并营业收入 |

<a id="scope-none"></a>

## （无需 scope · 任何有效 token）

<a id="ep-whoami"></a>

### `/openapi/v1/whoami` — Token 自查：返回当前 token 的所有者、套餐档位、已展开的 scope 列表、限速、到期与体验期状态， 以及一段给 LLM 用的中文权限说明。

**方法** GET/POST · **scope** 无（任何有效 token） · **请求参数** 无 · **响应 data** `WhoamiModel` · **别名** `/openapi/v1/token/info`

Token 自查：返回当前 token 的所有者、套餐档位、已展开的 scope 列表、限速、到期与体验期状态，
以及一段给 LLM 用的中文权限说明。任何有效 token 都能调（不校验 scope），agent 启动时先调它再取数。

`/token/info` 为 `/whoami` 的别名：部分 agent 习惯按 OpenAI 风格拼 token/info，统一指向 whoami（仍受 token 校验）。

**响应 `data`**：对象 `WhoamiModel` — Token 自查模型 —— 给 LLM Agent / 客户端在启动时感知"我能调什么"。

| 字段 | 类型 | 说明 |
|---|---|---|
| `ownerName` | 字符串 | 调用方名称（签发时录入） |
| `tokenPrefix` | 字符串 | Token 前缀（脱敏，不含完整 token） |
| `tier` | 字符串 | 套餐档位（由持有的 scope 集合推导）：`FREE` / `PLUS` / `PRO` / `MAX` /<br>`ULTRA`（内部）/ `ADMIN`（通配 "*"）/ `CUSTOM`（scope 组合不属于任何标准档）。<br>对外 4 档 free < plus < pro < max，详见 docs/openapi-packages.md。 |
| `tierLabel` | 字符串 | 套餐中文名 |
| `scopes` | 数组<字符串> | 拥有的 scope 列表（已展开通配符 stock.* → 全部 stock.xxx） |
| `adminWildcard` | 布尔 | 是否含管理员通配（"*"） |
| `rateLimitPerMin` | 整数 | 每分钟请求上限 |
| `allowedPaths` | 字符串 | 单接口级路径白/黑名单 CSV（方案 B）。null/空 = 不限路径（仅 scope 控制）；<br>非空时即便 scope 覆盖某接口，仍仅放开 / 排除这些具体路径。普通项=允许、`!` 前缀=拒绝。 |
| `clientIp` | 字符串 | 当前请求来源 IP（确认 IP 校验已通过） |
| `expireAt` | 整数(int64) | token 到期时间（毫秒时间戳序列化）。免费档 15 天、付费档按购买时长。 （JSON 为 Unix epoch 毫秒时间戳） |
| `trialActive` | 布尔 | 是否正处于「首次免费体验」期（体验档 scope，到期回落真实套餐）。 |
| `trialDaysLeft` | 整数 | 体验剩余天数（向上取整）；非体验期为 0。 |
| `llmHint` | 字符串 | 给 LLM 的中文权限说明（直接拼到 system prompt 用） |

## 附录：嵌套模型

以下模型作为上面某些返回字段的子对象出现，各只列一次。

<a id="model-MinuteBarVO"></a>

### `MinuteBarVO` — 一根 1 分钟 K 线（对外输出）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `tradeTime` | 字符串 | K 线时间标签，北京时间 `yyyy-MM-dd HH:mm:ss`（字符串，不是毫秒时间戳）。A 股首根 09:30:00、末根 15:00:00，原样返回上游标签。 |
| `open` | 数值(decimal) | 开盘价。 |
| `high` | 数值(decimal) | 最高价。 |
| `low` | 数值(decimal) | 最低价。 |
| `close` | 数值(decimal) | 收盘价。 |
| `vol` | 数值(decimal) | 成交量。A 股为股；期货 / 期权按库内值透传（上游口径）。 |
| `amount` | 数值(decimal) | 成交额。A 股为元；期货 / 期权按库内值透传（上游口径）。 |
| `oi` | 数值(decimal) | 持仓量（仅期货 / 期权返回；股票没有这个字段）。 |

<a id="model-MinuteBarFreshness"></a>

### `MinuteBarFreshness` — 分钟线数据新鲜度说明（对外输出）。

| 字段 | 类型 | 说明 |
|---|---|---|
| `serverTime` | 字符串 | 服务端当前时间，北京时间 `yyyy-MM-dd HH:mm:ss`。 |
| `latestBarTime` | 字符串 | 该标的库里最新一根 K 线的时间，北京时间 `yyyy-MM-dd HH:mm:ss`；回看范围内没有数据时不输出。 |
| `ageSeconds` | 整数(int64) | `serverTime − latestBarTime` 的秒数（不小于 0）；没有最新一根时不输出。 |
| `sessionState` | 字符串 | 交易时段粗判：`OPEN`（盘中）/ `BREAK`（盘间休息）/ `CLOSED`（休市）/ `NON_TRADING_DAY`（非交易日）。 |
| `realtime` | 布尔 | 该类标的是否有盘中实时采集：股票 / 期货为 true，期权为 false。 |
| `stale` | 布尔 | 是否过期：仅盘中、有实时采集、且无最新一根或落后超过阈值时为 true。为 true 时不要当作实时数据使用。 |
| `note` | 字符串 | 一句中文说明（必有），直接告诉调用方当前数据能不能当实时用。 |
