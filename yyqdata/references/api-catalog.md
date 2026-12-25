# yyqdata OpenAPI v1 端点清单（自动生成）

> 生成于 2026-11-25 · 来源 `stock/controller/.../openapi/OpenApiV1*Controller.java + ScopeRegistry.java` · **210 个接口（含权限自查） / 23 个 scope / 5 档套餐**
> 本文由 `stock/skill/gen-api-docs.py` 从 Java 源码生成，**请勿手改**；改了控制器 / Form / Model 后重跑生成即可。
> 字段级说明（每个参数、每个返回字段的含义与单位）见 [api-full-spec.md](./api-full-spec.md)；机器可读版见 [openapi.json](./openapi.json)。

## 调用约定

- Base URL 使用 `YYQDATA_API_BASE_URL`，由服务方提供 HTTPS 接口根地址。
- 使用 `Authorization: Bearer <token>` 或 `X-Api-Key: <token>` 请求头鉴权。

- 同一端点 **GET / POST 都能调**：GET 把字段拼成查询参数；POST 用 `Content-Type: application/json` 传 JSON。字段名严格 **camelCase**（`tsCode` / `startDate` / `endDate` / `tradeDate`）。
- 统一信封：`{code, msg, data, traceId}`，`code` 为 `0` 或 `200` 表示成功，业务数据在 `data`。
- 分页：请求 form 继承 `OpenApiPageForm` 的端点接受 `page`（默认 1）+ `size`（默认 50，硬上限 100，超出静默截断）；继承 `OpenApiBaseForm` 的端点不分页，传了 page/size 也无效。
- 套餐累进：`free ⊂ plus ⊂ pro ⊂ max ⊂ ultra`，高档自动含低档全部 scope；token 自查用 `/openapi/v1/whoami`。
- 鉴权 / 限流失败 HTTP 一律 401，看信封 `code`：205 = 超限速、206 = 缺 scope（不是没数据）、203 = 过期，完整表见 [api-full-spec.md](./api-full-spec.md#共享约定)。

## 套餐 → scope → 端点数

| 套餐 | 默认限速 | 本档新增 scope | 累计 scope | 累计端点 | 说明 |
|---|---|---|---|---|---|
| 🟢 **free** | 30 次/分钟 | `stock.basic`(6) `stock.kline`(8) `stock.indicator`(11) | 3 | 25 | 免费 · 行情技术面（指数及以上需付费/订阅智能体） |
| 🔵 **plus** | 60 次/分钟 | `stock.index`(12) `stock.minute`(3) `stock.financial`(12) `stock.research`(3) `stock.shareholder`(9) | 8 | 64 | Plus（入门）· A 股个股基本面：分钟 K + 财务 + 研报 + 股东 |
| 🟣 **pro** | 120 次/分钟 | `stock.plate`(15) `stock.lhb`(8) `stock.moneyflow`(7) `stock.sentiment`(15) | 12 | 109 | Pro（中级）· Plus + A 股盘口资金面四细分：板块 + 龙虎榜 + 资金流 + 情绪/筹码/涨停 |
| 🟡 **max** | 300 次/分钟 | `stock.hk`(10) `stock.us`(9) | 14 | 128 | Max（高级）· Pro + 全球股票：港股 + 美股（plus/pro/max 只含股票数据） |
| 🔒 **ultra** | 600 次/分钟 | `stock.selection`(6) `market`(11) `derivative`(19) `fund`(12) `bond`(12) `forex`(2) `intl-macro`(9) `news`(2) `tmt`(8) | 23 | 209 | Ultra（内部 · 不外卖）· 全开 23 scope（Max + ML 选股 + 全部非股票数据：宏观/期货期权/基金/债券/外汇/国际宏观/新闻/TMT） |

> 每 scope 端点数：`stock.basic` 6 / `stock.kline` 8 / `stock.indicator` 11 / `stock.index` 12 / `stock.minute` 3 / `stock.financial` 12 / `stock.research` 3 / `stock.shareholder` 9 / `stock.plate` 15 / `stock.lhb` 8 / `stock.moneyflow` 7 / `stock.sentiment` 15 / `stock.hk` 10 / `stock.us` 9 / `stock.selection` 6 / `market` 11 / `derivative` 19 / `fund` 12 / `bond` 12 / `forex` 2 / `intl-macro` 9 / `news` 2 / `tmt` 8 / 无 scope 1（whoami）。累计端点 = 该档 scope 各自端点数之和。

## 端点总表

每行：HTTP 方法 · 路径 · 一句话说明 · 请求字段（`*` = 说明里标了必填；`page,size` 表示分页）· 响应 `data` 类型。点路径可跳到字段说明。

### 🟢 free — 免费 · 行情技术面（指数及以上需付费/订阅智能体）（30 次/分钟）

#### （无需 scope · 任何有效 token）（1 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/whoami`](./api-full-spec.md#ep-whoami)<br>别名 `/openapi/v1/token/info` | Token 自查：返回当前 token 的所有者、套餐档位、已展开的 scope 列表、限速、到期与体验期状态， 以及一段给 LLM 用的中文权限说明。 | （无参数） | `WhoamiModel` |

#### `stock.basic` — 股票/公司基础、交易日历、停复牌、IPO、管理层、调研、BSE 映射（6 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/basic/search`](./api-full-spec.md#ep-stock-basic-search) | 按代码 / 简称 / 拼音模糊搜索股票。 | `nameOrCode` | `List<StockSimpleModel>` |
| GET/POST | [`/openapi/v1/stock/basic/list`](./api-full-spec.md#ep-stock-basic-list) | 全市场股票精简列表（通常 5000+ 条；MCP 端会截断到 200）。 | — | `List<StockSimpleModel>` |
| GET/POST | [`/openapi/v1/stock/basic/detail`](./api-full-spec.md#ep-stock-basic-detail) | 单只股票详情（公司简介级：名称、上市日、注册地、行业、交易所、currType）。 | `tsCode` | `StockBaseInfoModel` |
| GET/POST | [`/openapi/v1/stock/basic/classify`](./api-full-spec.md#ep-stock-basic-classify) | 行业 / 主题分类目录（一级 / 二级）。 | — | `List<StockClassifyModel>` |
| GET/POST | [`/openapi/v1/stock/basic/classify/list`](./api-full-spec.md#ep-stock-basic-classify-list) | 按分类拿成分股（id + level）。 | `id`, `level` | `List<StockSwClassifyNameModel>` |
| GET/POST | [`/openapi/v1/stock/basic/bse-mapping`](./api-full-spec.md#ep-stock-basic-bse-mapping) | 北交所新旧代码对照（`bse_mapping`）。 | `keyword`, `year`, `startYear`, `endYear`, `quarter`, `startDate`, `endDate`, `country`, `currency`, `ptype`, `puborg`, `exchange`, `prd`，`page`,`size` | `List<BseMappingModel>` |

#### `stock.kline` — 日/周/月 K 线、复权因子、多周期涨跌幅、涨跌停、形态匹配、备用日线（8 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/kline/daily`](./api-full-spec.md#ep-stock-kline-daily) | 日 / 周 / 月 K 线 —— 最常用的只读端点。 | `startDate`, `endDate`, `type`, `tsCode`\*，`page`,`size` | `List<StockCandlesDailyModel>` |
| GET/POST | [`/openapi/v1/stock/kline/adj-factor`](./api-full-spec.md#ep-stock-kline-adj-factor) | 股票复权因子（adj_factor）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<StockAdjFactorModel>` |
| GET/POST | [`/openapi/v1/stock/kline/limits`](./api-full-spec.md#ep-stock-kline-limits) | 股票每日涨跌停价（stock_limits）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<StockLimitsModel>` |
| GET/POST | [`/openapi/v1/stock/kline/percentage-change`](./api-full-spec.md#ep-stock-kline-percentage-change) | 多周期涨跌幅（stock_percentage_change）。 | `tsCode`, `orderBy`, `direction`, `exchange`，`page`,`size` | `List<StockPercentageChangeModel>` |
| GET/POST | [`/openapi/v1/stock/kline/limit-up`](./api-full-spec.md#ep-stock-kline-limit-up) | 涨停股票筛选（按近 N 个交易日内连板数）。 | `tadeDays`, `limitUpNum`, `type`, `lineType` | `List<String>` |
| GET/POST | [`/openapi/v1/stock/kline/graph-type`](./api-full-spec.md#ep-stock-kline-graph-type) | 按 K 线形态查找股票（箱体震荡 / 突破等）。 | `tadeDays`, `limitUpNum`, `type`, `lineType` | `List<StockKLineTypeInfoModel>` |
| GET/POST | [`/openapi/v1/stock/kline/weekly-monthly`](./api-full-spec.md#ep-stock-kline-weekly-monthly) | 股票周/月线一体（`stk_weekly_monthly`）—— 不复权。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<WeeklyMonthlyModel>` |
| GET/POST | [`/openapi/v1/stock/kline/week-month-adj`](./api-full-spec.md#ep-stock-kline-week-month-adj) | 股票周/月线复权一体（`stk_week_month_adj`）—— 同时含 BFQ / QFQ / HFQ 三套 OHLC。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<WeekMonthAdjModel>` |

#### `stock.indicator` — 技术指标 (MA/MACD/KDJ/RSI 等) + 估值 (PE/PB/换手/市值) + 短线因子 + 九转 + 指数因子宽表（11 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/indicator/latest`](./api-full-spec.md#ep-stock-indicator-latest) | 批量获取最新估值指标快照（PE / PB / 换手 / 市值 / ROE 等）。 | `tsCodes`, `tradeDate` | `List<StockIndicatorModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/ma-channel`](./api-full-spec.md#ep-stock-indicator-ma-channel) | MA / EMA / BOLL / BBI / KTN / TAQ / EXPMA 均线与通道指标。 | `tsCode`\*, `startDate`, `endDate`, `adjType`，`page`,`size` | `List<StockTechMaChannelModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/oscillator`](./api-full-spec.md#ep-stock-indicator-oscillator) | MACD / KDJ / RSI / BIAS / DMI / CCI / WR / BRAR / CR 振荡与情绪指标。 | `tsCode`\*, `startDate`, `endDate`, `adjType`，`page`,`size` | `List<StockTechOscillatorModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/trend-volume`](./api-full-spec.md#ep-stock-indicator-trend-volume) | ATR / OBV / ASI / TRIX / VR / PSY / MTM / ROC / EMV / DFMA / DPO / MASS / MFI / XSII 趋势、量… | `tsCode`\*, `startDate`, `endDate`, `adjType`，`page`,`size` | `List<StockTechTrendVolumeModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/short-term`](./api-full-spec.md#ep-stock-indicator-short-term) | 19 个短线量化因子（动量、波动、量能、位置、情绪、盘中）。 | `tsCode`\*, `startDate`, `endDate`, `adjType`，`page`,`size` | `List<StockShortTermTechModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/valuation/history`](./api-full-spec.md#ep-stock-indicator-valuation-history) | 估值指标历史时间序列（PE / PB / 换手率 / 市值 等）。 | `tsCode`\*, `startDate`, `endDate`, `adjType`，`page`,`size` | `List<StockIndicatorModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/nine-turn`](./api-full-spec.md#ep-stock-indicator-nine-turn) | DeMark 九转序列信号（识别趋势衰竭与反转点）。 | `tsCode`\*, `startDate`, `endDate`, `adjType`，`page`,`size` | `List<StockNineTurnModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/last`](./api-full-spec.md#ep-stock-indicator-last) | 估值 / 资金面最新快照（按板块或行业拿全部成分股的当前 PE/PB/换手率/市值/量比/涨跌幅 等）。 | `id`, `name`, `level`，`page`,`size` | `List<StockIndicatorModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/last/by-codes`](./api-full-spec.md#ep-stock-indicator-last-by-codes) | 估值最新快照（按精确 tsCodes 列表批量查询，最多 100 只）。 | `tsCodes`, `tradeDate` | `List<StockIndicatorModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/roe`](./api-full-spec.md#ep-stock-indicator-roe) | 单只股票 ROE 历史时间序列。 | `startDate`, `endDate`, `type`, `tsCode`\*，`page`,`size` | `List<RoeDataModel>` |
| GET/POST | [`/openapi/v1/stock/indicator/idx-factor-pro`](./api-full-spec.md#ep-stock-indicator-idx-factor-pro) | 指数因子（专业版）—— 88 列宽表（OHLCV + 88 个技术指标，全部 BFQ 不复权）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<IdxFactorProModel>` |

### 🔵 plus — Plus（入门）· A 股个股基本面：分钟 K + 财务 + 研报 + 股东（60 次/分钟）

#### `stock.index` — 指数 K 线、申万行业、指数估值、申万周月、权重、国际指数（12 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/index/list`](./api-full-spec.md#ep-stock-index-list) | 指数列表筛选（按代码 / 名称 / 市场 / 类型 / 发布机构）。 | `tsCode`, `nameKeyword`, `market`, `indexType`, `category`, `publisher`，`page`,`size` | `List<StockIndexInfoModel>` |
| GET/POST | [`/openapi/v1/stock/index/kline/daily`](./api-full-spec.md#ep-stock-index-kline-daily) | 指数日 K 线。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<StockIndexCandlesDailyModel>` |
| GET/POST | [`/openapi/v1/stock/index/kline/minutes`](./api-full-spec.md#ep-stock-index-kline-minutes) | 指数分钟 K 线。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<StockIndexCandlesMinuteModel>` |
| GET/POST | [`/openapi/v1/stock/index/sw-industry-quo`](./api-full-spec.md#ep-stock-index-sw-industry-quo) | 申万行业日 K 线 + 估值（pe/pb/total_mv/float_mv/weight）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<SwIndustryQuoDailyModel>` |
| GET/POST | [`/openapi/v1/stock/index/main/snapshot`](./api-full-spec.md#ep-stock-index-main-snapshot) | 主要指数最新行情快照（上证 / 深证 / 沪深 300 / 中证 500 / 创业板等约 8-10 个）。 | — | `List<StockIndexKLineModel>` |
| GET/POST | [`/openapi/v1/stock/index/main/history`](./api-full-spec.md#ep-stock-index-main-history) | 主要指数历史 K 线（外层 list 是不同指数，内层 list 是该指数的近期 K 线序列）。 | — | `List<List<StockIndexKLineModel>>` |
| GET/POST | [`/openapi/v1/stock/index/sw-heatmap`](./api-full-spec.md#ep-stock-index-sw-heatmap) | 申万一级行业涨跌热力图（28 个一级行业，每个含名称 + 当日涨跌幅 + 资金净流入）。 | — | `List<StockSwClassifyHeatMapModel>` |
| GET/POST | [`/openapi/v1/stock/index/dailybasic`](./api-full-spec.md#ep-stock-index-dailybasic) | 指数每日估值快照（`index_dailybasic`）。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<IndexDailybasicModel>` |
| GET/POST | [`/openapi/v1/stock/index/kline/weekly`](./api-full-spec.md#ep-stock-index-kline-weekly) | 指数周线行情（`index_weekly`）。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<IndexWeeklyModel>` |
| GET/POST | [`/openapi/v1/stock/index/kline/monthly`](./api-full-spec.md#ep-stock-index-kline-monthly) | 指数月线行情（`index_monthly`）。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<IndexMonthlyModel>` |
| GET/POST | [`/openapi/v1/stock/index/weight`](./api-full-spec.md#ep-stock-index-weight) | 指数成分股与权重（`index_weight`）。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<IndexWeightModel>` |
| GET/POST | [`/openapi/v1/stock/index/global`](./api-full-spec.md#ep-stock-index-global) | 全球指数日 K 线（`index_global`）。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<IndexGlobalModel>` |

#### `stock.minute` — 分钟 K 线（实时 + 历史）、分钟成交快照、盘前数据、指数分钟（3 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/kline/minute-bars`](./api-full-spec.md#ep-stock-kline-minute-bars) | A 股 1 分钟历史 K 线（本地库 `stock_candles_minutes`，2016-08 起）。 | `tsCode`\*, `date`, `startTime`, `endTime`, `order`, `limit`, `cursor`, `latest` | `MinuteBarPageVO` |
| GET/POST | [`/openapi/v1/stock/kline/minute`](./api-full-spec.md#ep-stock-kline-minute) | 分钟 K 线（1min / 5min / 15min / 30min / 60min）。 | `tsCode`\*, `freq`\*, `startDate`, `endDate`，`page`,`size` | `List<StockCandlesMinutesModel>` |
| GET/POST | [`/openapi/v1/stock/kline/index-minute`](./api-full-spec.md#ep-stock-kline-index-minute) | 指数历史分钟 K 线（PG `index-minute`，上游 Tushare `idx_mins`）—— 10 核心指数，2026-06-05 起逐日积累（更早历史暂缺）。 | `tsCode`, `conCode`, `tradeDate`, `startDate`, `endDate`, `freq`，`page`,`size` | `List<IdxMinsModel>` |

#### `stock.financial` — 利润表 / 资产负债表 / 现金流 / 财务指标 / 分红 / 回购 / 质押（12 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/financial/income-statement`](./api-full-spec.md#ep-stock-financial-income-statement) | 利润表（22 列）：基本/稀释 EPS + 收入 + 三项费用 + 研发 + 营业利润 + 净利润 + EBIT/EBITDA。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<IncomeStatementModel>` |
| GET/POST | [`/openapi/v1/stock/financial/balance-sheet`](./api-full-spec.md#ep-stock-financial-balance-sheet) | 资产负债表（28 列）：流动资产 / 非流动资产 / 总资产 / 流动负债 / 非流动负债 / 总负债 / 股本 / 公积金 / 未分配利润 / 股东权益。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<BalanceSheetModel>` |
| GET/POST | [`/openapi/v1/stock/financial/cash-flow`](./api-full-spec.md#ep-stock-financial-cash-flow) | 现金流量表（20 列）：经营 / 投资 / 筹资 三大活动现金流 + 期初 / 期末现金 + 自由现金流。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<CashFlowStatementModel>` |
| GET/POST | [`/openapi/v1/stock/financial/indicator`](./api-full-spec.md#ep-stock-financial-indicator) | 综合财务指标（26 列）：每股 / 盈利能力 / 现金流质量 / 增长 / 单季度。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<FinancialIndicatorDetailModel>` |
| GET/POST | [`/openapi/v1/stock/financial/business-segment`](./api-full-spec.md#ep-stock-financial-business-segment) | 分业务营收（按报告期切片，每个业务一行）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<BusinessSegmentModel>` |
| GET/POST | [`/openapi/v1/stock/financial/repurchase`](./api-full-spec.md#ep-stock-financial-repurchase) | 股票回购记录（按公告日倒序）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<RepurchaseModel>` |
| GET/POST | [`/openapi/v1/stock/financial/pledge`](./api-full-spec.md#ep-stock-financial-pledge) | 股权质押统计（pledge_ratio 高 → 平仓风险，重要风控信号）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<PledgeStatModel>` |
| GET/POST | [`/openapi/v1/stock/financial/core`](./api-full-spec.md#ep-stock-financial-core) | 核心财务数据精简版（最近 N 期，仅 26 列摘要：EPS/BPS/ROE/毛利/净利等核心指标）。 | `tsCode`\*，`page`,`size` | `List<StockCoreFinancialsModel>` |
| GET/POST | [`/openapi/v1/stock/financial/dividend`](./api-full-spec.md#ep-stock-financial-dividend) | 分红派息历史（送股 / 转股 / 现金分红 / 除权除息日 / 分红税）。 | `tsCode`\*，`page`,`size` | `List<StockDividendModel>` |
| GET/POST | [`/openapi/v1/stock/financial/disclosure-date`](./api-full-spec.md#ep-stock-financial-disclosure-date) | 业绩披露日历（stock_disclosure_date）—— 财报披露时间预判。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<DisclosureDateModel>` |
| GET/POST | [`/openapi/v1/stock/financial/express`](./api-full-spec.md#ep-stock-financial-express) | 业绩快报（stock_express）—— 正式财报前的预披露数据。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<ExpressModel>` |
| GET/POST | [`/openapi/v1/stock/financial/forecast`](./api-full-spec.md#ep-stock-financial-forecast) | 业绩预告（stock_forecast）—— 未来 1 个报告期业绩预测。 | `tsCode`\*, `startDate`, `endDate`, `reportType`，`page`,`size` | `List<ForecastModel>` |

#### `stock.research` — 券商研报 + 卖方评级 + 月度推荐（3 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/research/report`](./api-full-spec.md#ep-stock-research-report) | 券商研究报告（`stock_research_report`）。 | `tsCode`, `startDate`, `endDate`, `org`, `rating`，`page`,`size` | `List<ResearchReportModel>` |
| GET/POST | [`/openapi/v1/stock/research/report-rc`](./api-full-spec.md#ep-stock-research-report-rc) | 券商盈利预测 + 评级 + 目标价（`stock_report_rc`）。 | `tsCode`, `startDate`, `endDate`, `org`, `rating`，`page`,`size` | `List<ReportRcModel>` |
| GET/POST | [`/openapi/v1/stock/research/broker-recommend`](./api-full-spec.md#ep-stock-research-broker-recommend) | 券商月度金股推荐（`stock_broker_recommend`）。 | `tsCode`, `startDate`, `endDate`, `org`, `rating`，`page`,`size` | `List<BrokerRecommendModel>` |

#### `stock.shareholder` — 股东持仓、机构持仓、流通股东、增减持、港股通持股（9 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/shareholder/holder/find-stocks`](./api-full-spec.md#ep-stock-shareholder-holder-find-stocks) | 通过股东名反查持仓股票列表（支持多名联合查询）。 | `holders`\*, `endDate`\* | `List<StockBaseInfoModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/holder/holdings`](./api-full-spec.md#ep-stock-shareholder-holder-holdings) | 某股东在指定报告期的全量持仓明细（个股 + 持股数 + 比例）。 | `holder`\*, `endDate`\*, `calAvgPrice` | `List<StockShareholderHoldingModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/classify/list`](./api-full-spec.md#ep-stock-shareholder-classify-list) | 股东类别分组目录（用于 holder filter 字典）。 | — | `List<StockShareholderClassifyGroupedModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/ccass-hold`](./api-full-spec.md#ep-stock-shareholder-ccass-hold) | CCASS 持股统计（按股票汇总）。 | `tsCode`\*, `startDate`, `endDate`, `type`, `exchange`，`page`,`size` | `List<CcassHoldModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/ccass-detail`](./api-full-spec.md#ep-stock-shareholder-ccass-detail) | CCASS 持股明细（按机构维度展开）。 | `tsCode`\*, `startDate`, `endDate`, `type`, `exchange`，`page`,`size` | `List<CcassHoldDetailModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/hk-hold`](./api-full-spec.md#ep-stock-shareholder-hk-hold) | 沪深港通持股明细（北向 / 南向资金对个股的持仓）。 | `tsCode`\*, `startDate`, `endDate`, `type`, `exchange`，`page`,`size` | `List<HkHoldModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/hsgt-list`](./api-full-spec.md#ep-stock-shareholder-hsgt-list) | 沪深港通可交易股票名单（4 通道：HK_SH/HK_SZ/SH_HK/SZ_HK）。 | `tsCode`\*, `startDate`, `endDate`, `type`, `exchange`，`page`,`size` | `List<HsgtListModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/ggt-daily`](./api-full-spec.md#ep-stock-shareholder-ggt-daily) | 港股通每日成交统计（市场级，无 tsCode）。 | `tsCode`\*, `startDate`, `endDate`, `type`, `exchange`，`page`,`size` | `List<GgtDailyModel>` |
| GET/POST | [`/openapi/v1/stock/shareholder/ggt-monthly`](./api-full-spec.md#ep-stock-shareholder-ggt-monthly) | 港股通每月成交统计（市场级，无 tsCode）。 | `tsCode`\*, `startDate`, `endDate`, `type`, `exchange`，`page`,`size` | `List<GgtMonthlyModel>` |

### 🟣 pro — Pro（中级）· Plus + A 股盘口资金面四细分：板块 + 龙虎榜 + 资金流 + 情绪/筹码/涨停（120 次/分钟）

#### `stock.plate` — 板块/概念/行业分类（东财 DC / 申万 SW / 同花顺 THS / 通达信 TDX / 中信 CI / 开盘啦 KPL）+ 成分股 + 板块行情（15 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/market/hot-rank`](./api-full-spec.md#ep-stock-market-hot-rank) | 东财热榜（dc_hot）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<HotRankModel>` |
| GET/POST | [`/openapi/v1/stock/market/ths-concept`](./api-full-spec.md#ep-stock-market-ths-concept) | 同花顺概念成分股。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<ThsMemberModel>` |
| GET/POST | [`/openapi/v1/stock/market/plate`](./api-full-spec.md#ep-stock-market-plate) | 板块列表（涨跌幅 / 资金净流入）。 | （无参数） | `List<StockDcPlateInfoModel>` |
| GET/POST | [`/openapi/v1/stock/market/plate/list`](./api-full-spec.md#ep-stock-market-plate-list) | 板块详情时间序列（按日期 + 类型）。 | `type`, `tradeDate`，`page`,`size` | `List<StockDcPlateModel>` |
| GET/POST | [`/openapi/v1/stock/market/plate/stocks-indicator`](./api-full-spec.md#ep-stock-market-plate-stocks-indicator) | 板块成分股估值快照。 | `code`, `tradeDate` | `List<StockIndicatorModel>` |
| GET/POST | [`/openapi/v1/stock/market/plates-by-stock`](./api-full-spec.md#ep-stock-market-plates-by-stock) | 个股所属板块反查（一只股票挂在哪些板块 / 概念下）。 | `conCode`\* | `List<StockPlateOfStockModel>` |
| GET/POST | [`/openapi/v1/stock/market/ths-index`](./api-full-spec.md#ep-stock-market-ths-index) | 同花顺行业 / 概念板块列表（`stock_ths_index`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<ThsIndexModel>` |
| GET/POST | [`/openapi/v1/stock/market/ths-daily`](./api-full-spec.md#ep-stock-market-ths-daily) | 同花顺板块日行情（`stock_ths_daily`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<ThsDailyModel>` |
| GET/POST | [`/openapi/v1/stock/market/ths-hot`](./api-full-spec.md#ep-stock-market-ths-hot) | 同花顺 App 热榜（`stock_ths_hot`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<ThsHotModel>` |
| GET/POST | [`/openapi/v1/stock/market/tdx-index`](./api-full-spec.md#ep-stock-market-tdx-index) | 通达信板块基础信息（`stock_tdx_index`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<TdxIndexModel>` |
| GET/POST | [`/openapi/v1/stock/market/tdx-daily`](./api-full-spec.md#ep-stock-market-tdx-daily) | 通达信板块日行情（`stock_tdx_daily`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<TdxDailyModel>` |
| GET/POST | [`/openapi/v1/stock/market/tdx-member`](./api-full-spec.md#ep-stock-market-tdx-member) | 通达信板块成分股（`stock_tdx_member`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<TdxMemberModel>` |
| GET/POST | [`/openapi/v1/stock/market/ci-daily`](./api-full-spec.md#ep-stock-market-ci-daily) | 中信行业指数日行情（`stock_ci_daily`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<CiDailyModel>` |
| GET/POST | [`/openapi/v1/stock/market/ci-index-member`](./api-full-spec.md#ep-stock-market-ci-index-member) | 中信行业成分（`stock_ci_index_member`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<CiIndexMemberModel>` |
| GET/POST | [`/openapi/v1/stock/market/kpl-concept-cons`](./api-full-spec.md#ep-stock-market-kpl-concept-cons) | 开盘啦题材成分（`stock_kpl_concept_cons`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<KplConceptConsModel>` |

#### `stock.lhb` — 龙虎榜（上榜清单/单股详情）+ 机构席位 + 券商营业部 + 游资名录/明细 + 开盘啦榜单（8 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/market/hm-list`](./api-full-spec.md#ep-stock-market-hm-list) | 游资名录（hm_list）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<HmListModel>` |
| GET/POST | [`/openapi/v1/stock/market/kpl-list`](./api-full-spec.md#ep-stock-market-kpl-list) | 开盘啦榜单（kpl_list）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<KplListModel>` |
| GET/POST | [`/openapi/v1/stock/market/institution-trading`](./api-full-spec.md#ep-stock-market-institution-trading) | 龙虎榜机构席位明细（与 kpl/lhb 互补）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<InstitutionTradingModel>` |
| GET/POST | [`/openapi/v1/stock/market/broker-trade`](./api-full-spec.md#ep-stock-market-broker-trade) | 龙虎榜券商营业部明细。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<BrokerTradeModel>` |
| GET/POST | [`/openapi/v1/stock/market/lhb/latest-dates`](./api-full-spec.md#ep-stock-market-lhb-latest-dates) | 龙虎榜最新可用日期列表。 | — | `List<String>` |
| GET/POST | [`/openapi/v1/stock/market/lhb/list`](./api-full-spec.md#ep-stock-market-lhb-list) | 按日期拉龙虎榜上榜股票清单。 | `tradeDate`\* | `List<StockLhbStockModel>` |
| GET/POST | [`/openapi/v1/stock/market/lhb/details`](./api-full-spec.md#ep-stock-market-lhb-details) | 龙虎榜单股详情（按日期 + 股票代码）。 | `tradeDate`\*, `tsCode`\* | `List<StockLhbDetailModel>` |
| GET/POST | [`/openapi/v1/stock/market/hm-detail`](./api-full-spec.md#ep-stock-market-hm-detail) | 游资交易明细（`stock_hm_detail`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<HmDetailModel>` |

#### `stock.moneyflow` — 个股资金流（东财/Tushare 多口径）+ 板块资金流 + 板块连续净流入 + 北向/沪深港通资金（7 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/market/hsgt-top10`](./api-full-spec.md#ep-stock-market-hsgt-top10) | 沪深股通十大成交股。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<HsgtTop10Model>` |
| GET/POST | [`/openapi/v1/stock/market/hsgt-moneyflow`](./api-full-spec.md#ep-stock-market-hsgt-moneyflow) | 沪深港通资金流向汇总（北向 / 南向每日总额）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<HsgtMoneyflowModel>` |
| GET/POST | [`/openapi/v1/stock/market/moneyflow-dc`](./api-full-spec.md#ep-stock-market-moneyflow-dc) | 个股资金流（东方财富口径）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<MoneyflowDcModel>` |
| GET/POST | [`/openapi/v1/stock/market/mainboard`](./api-full-spec.md#ep-stock-market-mainboard) | 大盘整体行情 + 资金流（沪深合并）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<MainboardMarketDataModel>` |
| GET/POST | [`/openapi/v1/stock/market/moneyflow`](./api-full-spec.md#ep-stock-market-moneyflow) | 个股资金流向（近 N 天，按金额分大单 / 中单 / 小单）。 | `tsCode`\*，`page`,`size` | `List<StockMoneyFlowModel>` |
| GET/POST | [`/openapi/v1/stock/market/plate/cash-flow`](./api-full-spec.md#ep-stock-market-plate-cash-flow) | 板块资金流（按内容类型 + 排序）。 | `tsCode`, `tradeDate`, `contentType`, `netInflowAndPctChangeGtZero`，`page`,`size` | `List<StockDcPlateMarketCashFlowModel>` |
| GET/POST | [`/openapi/v1/stock/market/plate/continue-net`](./api-full-spec.md#ep-stock-market-plate-continue-net) | 板块连续净流入榜（lastDate 持续天数 + 累计净流入 + 日均流入）。 | `continueNum`, `type` | `List<StockDcPlateContinueNetAmountModel>` |

#### `stock.sentiment` — 热度榜/股吧排名/新闻情绪 + 筹码 cyq + 涨跌停连板天梯 + ST 警示 + 集合竞价 + 大宗交易 + 备用行情 + 放量突破（15 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/market/limit-analysis`](./api-full-spec.md#ep-stock-market-limit-analysis) | 涨跌停分析。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<LimitAnalysisModel>` |
| GET/POST | [`/openapi/v1/stock/market/block-trade`](./api-full-spec.md#ep-stock-market-block-trade) | 大宗交易（block trade）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<BlockTradeModel>` |
| GET/POST | [`/openapi/v1/stock/market/auction-open`](./api-full-spec.md#ep-stock-market-auction-open) | 开盘集合竞价（盘前情绪）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<AuctionOpenModel>` |
| GET/POST | [`/openapi/v1/stock/market/cyq-perf`](./api-full-spec.md#ep-stock-market-cyq-perf) | 每日筹码胜率（cyq）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<CyqPerfModel>` |
| GET/POST | [`/openapi/v1/stock/market/auction-close`](./api-full-spec.md#ep-stock-market-auction-close) | 收盘集合竞价（15:00）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<AuctionCloseModel>` |
| GET/POST | [`/openapi/v1/stock/market/guba-rank`](./api-full-spec.md#ep-stock-market-guba-rank) | 东财股吧排名（关注度榜单 / 个股历史）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<GubaRankModel>` |
| GET/POST | [`/openapi/v1/stock/market/news-sentiment`](./api-full-spec.md#ep-stock-market-news-sentiment) | 新闻日度情绪聚合（全市场）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `nameKeyword`, `dataType`, `limitStat`，`page`,`size` | `List<NewsSentimentModel>` |
| GET/POST | [`/openapi/v1/stock/market/volume-breakout`](./api-full-spec.md#ep-stock-market-volume-breakout) | 实时放量上涨突破信号。 | （无参数） | `List<VolumeBreakoutSignal>` |
| GET/POST | [`/openapi/v1/stock/market/limit-step`](./api-full-spec.md#ep-stock-market-limit-step) | 涨停股票连板天梯（`stock_limit_step`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<LimitStepModel>` |
| GET/POST | [`/openapi/v1/stock/market/limit-cpt-list`](./api-full-spec.md#ep-stock-market-limit-cpt-list) | 涨停最强板块统计（`stock_limit_cpt_list`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<LimitCptListModel>` |
| GET/POST | [`/openapi/v1/stock/market/cyq-chips`](./api-full-spec.md#ep-stock-market-cyq-chips) | 每日筹码分布明细（`stock_cyq_chips`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<CyqChipsModel>` |
| GET/POST | [`/openapi/v1/stock/market/st-daily`](./api-full-spec.md#ep-stock-market-st-daily) | ST 股票每日列表（`stock_st_daily`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<StDailyModel>` |
| GET/POST | [`/openapi/v1/stock/market/st-warning`](./api-full-spec.md#ep-stock-market-st-warning) | ST 风险警示事件（`stock_st_warning`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<StWarningModel>` |
| GET/POST | [`/openapi/v1/stock/market/bak-basic`](./api-full-spec.md#ep-stock-market-bak-basic) | 备用基础数据（`stock_bak_basic`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<BakBasicModel>` |
| GET/POST | [`/openapi/v1/stock/market/bak-daily`](./api-full-spec.md#ep-stock-market-bak-daily) | 备用行情（`stock_bak_daily`）。 | `tsCode`, `tradeDate`, `startDate`, `endDate`, `dataType`, `nameKeyword`，`page`,`size` | `List<BakDailyModel>` |

### 🟡 max — Max（高级）· Pro + 全球股票：港股 + 美股（plus/pro/max 只含股票数据）（300 次/分钟）

#### `stock.hk` — 港股基础 / 日线 / 复权 / 财务 / 指标 / AH 比价（10 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/hk/basic`](./api-full-spec.md#ep-stock-hk-basic) | 港股基础信息（`stock_hk_basic`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkBasicModel>` |
| GET/POST | [`/openapi/v1/stock/hk/tradecal`](./api-full-spec.md#ep-stock-hk-tradecal) | 港股交易日历（`stock_hk_tradecal`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkTradecalModel>` |
| GET/POST | [`/openapi/v1/stock/hk/kline`](./api-full-spec.md#ep-stock-hk-kline) | 港股日 K 线（不复权，`stock_hk_daily`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkDailyModel>` |
| GET/POST | [`/openapi/v1/stock/hk/kline-adj`](./api-full-spec.md#ep-stock-hk-kline-adj) | 港股日 K 线（复权 + 估值快照，`stock_hk_daily_adj`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkDailyAdjModel>` |
| GET/POST | [`/openapi/v1/stock/hk/adj-factor`](./api-full-spec.md#ep-stock-hk-adj-factor) | 港股复权因子（`stock_hk_adjfactor`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkAdjFactorModel>` |
| GET/POST | [`/openapi/v1/stock/hk/minute`](./api-full-spec.md#ep-stock-hk-minute) | 港股分钟 K 线（`stock_hk_mins`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkMinuteModel>` |
| GET/POST | [`/openapi/v1/stock/hk/income`](./api-full-spec.md#ep-stock-hk-income) | 港股利润表（long format，`stock_hk_income`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkFinanceItemModel>` |
| GET/POST | [`/openapi/v1/stock/hk/balance-sheet`](./api-full-spec.md#ep-stock-hk-balance-sheet) | 港股资产负债表（long format，`stock_hk_balancesheet`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkFinanceItemModel>` |
| GET/POST | [`/openapi/v1/stock/hk/cash-flow`](./api-full-spec.md#ep-stock-hk-cash-flow) | 港股现金流量表（long format，`stock_hk_cashflow`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkFinanceItemModel>` |
| GET/POST | [`/openapi/v1/stock/hk/fina-indicator`](./api-full-spec.md#ep-stock-hk-fina-indicator) | 港股财务指标（精简 30 核心列，`stock_hk_fina_indicator`）。 | `tsCode`\*, `startDate`, `endDate`, `startTime`, `endTime`, `freq`, `reportType`, `listStatus`，`page`,`size` | `List<HkFinaIndicatorModel>` |

#### `stock.us` — 美股基础 / 日线 / 复权 / 财务 / 指标（9 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/us/basic`](./api-full-spec.md#ep-stock-us-basic) | 美股基础信息（`stock_us_basic`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsBasicModel>` |
| GET/POST | [`/openapi/v1/stock/us/tradecal`](./api-full-spec.md#ep-stock-us-tradecal) | 美股交易日历（`stock_us_tradecal`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsTradecalModel>` |
| GET/POST | [`/openapi/v1/stock/us/kline`](./api-full-spec.md#ep-stock-us-kline) | 美股日 K 线（不复权 + 估值快照，`stock_us_daily`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsDailyModel>` |
| GET/POST | [`/openapi/v1/stock/us/kline-adj`](./api-full-spec.md#ep-stock-us-kline-adj) | 美股日 K 线（复权 + 估值快照，`stock_us_daily_adj`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsDailyAdjModel>` |
| GET/POST | [`/openapi/v1/stock/us/adj-factor`](./api-full-spec.md#ep-stock-us-adj-factor) | 美股复权因子（`stock_us_adjfactor`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsAdjFactorModel>` |
| GET/POST | [`/openapi/v1/stock/us/income`](./api-full-spec.md#ep-stock-us-income) | 美股利润表（long format，`stock_us_income`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsFinanceItemModel>` |
| GET/POST | [`/openapi/v1/stock/us/balance-sheet`](./api-full-spec.md#ep-stock-us-balance-sheet) | 美股资产负债表（long format，`stock_us_balancesheet`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsFinanceItemModel>` |
| GET/POST | [`/openapi/v1/stock/us/cash-flow`](./api-full-spec.md#ep-stock-us-cash-flow) | 美股现金流量表（long format，`stock_us_cashflow`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsFinanceItemModel>` |
| GET/POST | [`/openapi/v1/stock/us/fina-indicator`](./api-full-spec.md#ep-stock-us-fina-indicator) | 美股财务指标（精简 22 核心列，`stock_us_fina_indicator`）。 | `tsCode`\*, `startDate`, `endDate`, `reportType`, `listStatus`, `classify`，`page`,`size` | `List<UsFinaIndicatorModel>` |

### 🔒 ultra — Ultra（内部 · 不外卖）· 全开 23 scope（Max + ML 选股 + 全部非股票数据：宏观/期货期权/基金/债券/外汇/国际宏观/新闻/TMT）（600 次/分钟）

#### `stock.selection` — ML 智能选股 / 价值选股 / 动量选股 / 回测摘要（内部）（6 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/stock/selection/ml/execute`](./api-full-spec.md#ep-stock-selection-ml-execute) | 触发 Python ML 服务执行选股（异步）。 | `tradeDate`, `horizon`, `includeShadow`, `minScore`, `signalType`，`page`,`size` | `Void` |
| GET/POST | [`/openapi/v1/stock/selection/ml/results`](./api-full-spec.md#ep-stock-selection-ml-results) | 拉取 ML 选股结果。 | `tradeDate`, `horizon`, `includeShadow`, `minScore`, `signalType`，`page`,`size` | `List<StockMlSelectionResultModel>` |
| GET/POST | [`/openapi/v1/stock/selection/momentum/execute`](./api-full-spec.md#ep-stock-selection-momentum-execute) | 触发动量博弈选股。 | `tradeDate`, `minScore`, `minConceptCount`，`page`,`size` | `Void` |
| GET/POST | [`/openapi/v1/stock/selection/momentum/results`](./api-full-spec.md#ep-stock-selection-momentum-results) | 拉取动量选股结果。 | `tradeDate`, `minScore`, `minConceptCount`，`page`,`size` | `List<StockMomentumSelectionResultModel>` |
| GET/POST | [`/openapi/v1/stock/selection/value/execute`](./api-full-spec.md#ep-stock-selection-value-execute) | 触发价值选股。 | `tradeDate`, `l1Code`, `minScore`，`page`,`size` | `Void` |
| GET/POST | [`/openapi/v1/stock/selection/value/results`](./api-full-spec.md#ep-stock-selection-value-results) | 拉取价值选股结果。 | `tradeDate`, `l1Code`, `minScore`，`page`,`size` | `List<StockValueSelectionResultModel>` |

#### `market` — 宏观经济（CPI/PPI/PMI/GDP/M0M1M2/社融/Shibor/LPR）+ 政策档案 + 经济事件日历（11 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/market/macro/cpi`](./api-full-spec.md#ep-market-macro-cpi) | CPI 居民消费价格指数（月度，YYYYMM 字符串）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroCpiModel>` |
| GET/POST | [`/openapi/v1/market/macro/ppi`](./api-full-spec.md#ep-market-macro-ppi) | PPI 工业生产者出厂价格指数（月度）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroPpiModel>` |
| GET/POST | [`/openapi/v1/market/macro/pmi`](./api-full-spec.md#ep-market-macro-pmi) | PMI 采购经理指数（月度，35 列细分）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroPmiModel>` |
| GET/POST | [`/openapi/v1/market/macro/gdp`](./api-full-spec.md#ep-market-macro-gdp) | GDP 国内生产总值（季度，YYYYQX 字符串如 2024Q1）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroGdpModel>` |
| GET/POST | [`/openapi/v1/market/macro/money-supply`](./api-full-spec.md#ep-market-macro-money-supply) | M0/M1/M2 货币供应量（月度）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroMoneySupplyModel>` |
| GET/POST | [`/openapi/v1/market/macro/social-finance`](./api-full-spec.md#ep-market-macro-social-finance) | 社会融资规模增量（月度）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroSocialFinanceModel>` |
| GET/POST | [`/openapi/v1/market/macro/shibor`](./api-full-spec.md#ep-market-macro-shibor) | Shibor 上海银行间同业拆放利率（日度，YYYYMMDD 字符串）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroShiborModel>` |
| GET/POST | [`/openapi/v1/market/macro/lpr`](./api-full-spec.md#ep-market-macro-lpr) | LPR 贷款基础利率（每月公布，YYYYMMDD 字符串）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroLprModel>` |
| GET/POST | [`/openapi/v1/market/macro/monthly`](./api-full-spec.md#ep-market-macro-monthly) | 宏观月度综合（CPI/PPI/PMI/M2/LPR/社融拼一行）。 | `startDate`, `endDate`，`page`,`size` | `List<MacroMonthlyModel>` |
| GET/POST | [`/openapi/v1/market/macro/eco-cal`](./api-full-spec.md#ep-market-macro-eco-cal) | 全球财经事件日历（`macro_eco_cal`）。 | `keyword`, `year`, `startYear`, `endYear`, `quarter`, `startDate`, `endDate`, `country`, `currency`, `ptype`, `puborg`, `exchange`, `prd`，`page`,`size` | `List<EcoCalModel>` |
| GET/POST | [`/openapi/v1/market/macro/policy-npr`](./api-full-spec.md#ep-market-macro-policy-npr) | 国家政策档案（`macro_policy_npr`）。 | `keyword`, `year`, `startYear`, `endYear`, `quarter`, `startDate`, `endDate`, `country`, `currency`, `ptype`, `puborg`, `exchange`, `prd`，`page`,`size` | `List<PolicyNprModel>` |

#### `derivative` — 期货 + 期权 + SGE 上海黄金（不含可转债，可转债在 bond）（19 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/derivative/futures/list`](./api-full-spec.md#ep-derivative-futures-list) | 期货合约基础信息列表筛选（按代码 / 名称 / 交易所 / 品种）。 | `tsCode`, `nameKeyword`, `exchange`, `futCode`, `listStatus`，`page`,`size` | `List<FuturesBasicModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/kline/daily`](./api-full-spec.md#ep-derivative-futures-kline-daily) | 期货日 K 线（含 settle / oi / oi_chg / 交割结算价）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesDailyModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/kline/daily-adj`](./api-full-spec.md#ep-derivative-futures-kline-daily-adj) | 主力连续合约复权日 K 线（Tushare fut_daily_adj）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesDailyAdjModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/kline/weekly-monthly`](./api-full-spec.md#ep-derivative-futures-kline-weekly-monthly) | 期货周/月 K 线。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesWeeklyMonthlyModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/kline/minutes`](./api-full-spec.md#ep-derivative-futures-kline-minutes) | 期货分钟 K 线。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesMinuteModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/holding`](./api-full-spec.md#ep-derivative-futures-holding) | 期货会员持仓排名（按品种 symbol，非合约 ts_code）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesHoldingModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/wsr`](./api-full-spec.md#ep-derivative-futures-wsr) | 期货仓单日报（按品种 symbol）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesWsrModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/main-contract`](./api-full-spec.md#ep-derivative-futures-main-contract) | 期货主力连续合约映射（连续合约 ts_code → 当日真实合约 mapping_ts_code）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesMappingModel>` |
| GET/POST | [`/openapi/v1/derivative/option/contracts`](./api-full-spec.md#ep-derivative-option-contracts) | 期权合约列表筛选（含行权价 / 到期日 / call/put / 标的）。 | `tsCode`, `optCodes`, `exchanges`, `exchange`, `dates`, `optType`，`page`,`size` | `List<OptionContractModel>` |
| GET/POST | [`/openapi/v1/derivative/option/kline/daily`](./api-full-spec.md#ep-derivative-option-kline-daily) | 期权日 K 线（含 settle）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<OptionDailyModel>` |
| GET/POST | [`/openapi/v1/derivative/option/kline/daily-by-date`](./api-full-spec.md#ep-derivative-option-kline-daily-by-date) | 期权**全市场**日 K 线（按交易日，不限合约）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<OptionDailyModel>` |
| GET/POST | [`/openapi/v1/derivative/option/kline/minutes`](./api-full-spec.md#ep-derivative-option-kline-minutes) | 期权分钟 K 线。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<OptionMinuteModel>` |
| GET/POST | [`/openapi/v1/derivative/sge/list`](./api-full-spec.md#ep-derivative-sge-list) | SGE 现货合约列表（金 Au9999 / Au100g / iAu99.99 / mAu(T+D) / Pt9995 等）。 | `tsCode`, `nameKeyword`, `exchange`, `futCode`, `listStatus`，`page`,`size` | `List<SgeBasicModel>` |
| GET/POST | [`/openapi/v1/derivative/sge/kline/daily`](./api-full-spec.md#ep-derivative-sge-kline-daily) | SGE 上海黄金日行情。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<SgeDailyModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/settle`](./api-full-spec.md#ep-derivative-futures-settle) | 期货结算费用 + 保证金率（futures_settle）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesSettleModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/limit`](./api-full-spec.md#ep-derivative-futures-limit) | 期货合约每日涨跌停 + 保证金率（futures_limit）。 | `tsCode`, `symbol`, `startDate`, `endDate`, `freq`, `exchange`，`page`,`size` | `List<FuturesLimitModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/weekly-detail`](./api-full-spec.md#ep-derivative-futures-weekly-detail) | 期货主要品种交易周报（`futures_weekly_detail`）。 | `keyword`, `year`, `startYear`, `endYear`, `quarter`, `startDate`, `endDate`, `country`, `currency`, `ptype`, `puborg`, `exchange`, `prd`，`page`,`size` | `List<FuturesWeeklyDetailModel>` |
| GET/POST | [`/openapi/v1/derivative/futures/kline/minute-bars`](./api-full-spec.md#ep-derivative-futures-kline-minute-bars) | 期货 1 分钟历史 K 线（历史表 `futures_minutes` 2022-09 起 + 盘中实时表 `futures_rt_min`，同一分钟实时表优先）。 | `tsCode`\*, `date`, `startTime`, `endTime`, `order`, `limit`, `cursor`, `latest` | `MinuteBarPageVO` |
| GET/POST | [`/openapi/v1/derivative/option/kline/minute-bars`](./api-full-spec.md#ep-derivative-option-kline-minute-bars) | 期权 1 分钟历史 K 线（本地库 `option_minutes`，2026-08 起逐步回填；区间内为空不等于上游无行情）。 | `tsCode`\*, `date`, `startTime`, `endTime`, `order`, `limit`, `cursor`, `latest` | `MinuteBarPageVO` |

#### `fund` — ETF + 公募基金（NAV / 持仓 / 规模 / 因子 / 分红 / 销售）（12 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/fund/etf/list`](./api-full-spec.md#ep-fund-etf-list) | ETF 列表筛选（按代码 / 名称 / 跟踪指数 / ETF 类型 / 上市状态 / 交易所）。 | `tsCode`, `nameKeyword`, `fundType`, `status`, `market`, `exchange`, `indexCode`, `managerName`，`page`,`size` | `List<EtfBasicModel>` |
| GET/POST | [`/openapi/v1/fund/etf/kline/daily`](./api-full-spec.md#ep-fund-etf-kline-daily) | ETF 日 K 线（含复权因子）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<EtfKlineModel>` |
| GET/POST | [`/openapi/v1/fund/etf/kline/minutes`](./api-full-spec.md#ep-fund-etf-kline-minutes) | ETF 本地分钟 K 线。 | `tsCode`, `startTime`, `endTime`, `freq`，`page`,`size` | `List<EtfMinuteModel>` |
| GET/POST | [`/openapi/v1/fund/etf/share-history`](./api-full-spec.md#ep-fund-etf-share-history) | ETF 份额 / 规模历史（含当日 NAV 与收盘价，便于评估折溢价）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<EtfShareModel>` |
| GET/POST | [`/openapi/v1/fund/list`](./api-full-spec.md#ep-fund-list) | 公募基金列表筛选（按代码 / 名称 / 类型 / 状态 / 市场 / 管理人）。 | `tsCode`, `nameKeyword`, `fundType`, `status`, `market`, `exchange`, `indexCode`, `managerName`，`page`,`size` | `List<FundBasicModel>` |
| GET/POST | [`/openapi/v1/fund/nav/history`](./api-full-spec.md#ep-fund-nav-history) | 基金净值历史（单位 / 累计 / 复权）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<FundNavModel>` |
| GET/POST | [`/openapi/v1/fund/dividend`](./api-full-spec.md#ep-fund-dividend) | 基金分红记录（按公告日倒序）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<FundDividendModel>` |
| GET/POST | [`/openapi/v1/fund/portfolio`](./api-full-spec.md#ep-fund-portfolio) | 基金持仓（前十大重仓股，按报告期）。 | `tsCode`\*, `endDate`，`page`,`size` | `List<FundPortfolioModel>` |
| GET/POST | [`/openapi/v1/fund/manager/list`](./api-full-spec.md#ep-fund-manager-list) | 基金经理列表。 | `tsCode`, `nameKeyword`, `fundType`, `status`, `market`, `exchange`, `indexCode`, `managerName`，`page`,`size` | `List<FundManagerModel>` |
| GET/POST | [`/openapi/v1/fund/share/history`](./api-full-spec.md#ep-fund-share-history) | 基金规模份额历史（fund_share）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<FundShareModel>` |
| GET/POST | [`/openapi/v1/fund/sales/ratio`](./api-full-spec.md#ep-fund-sales-ratio) | 各渠道公募基金销售保有规模占比（`fund_sales_ratio`，年度）。 | `keyword`, `year`, `startYear`, `endYear`, `quarter`, `startDate`, `endDate`, `country`, `currency`, `ptype`, `puborg`, `exchange`, `prd`，`page`,`size` | `List<FundSalesRatioModel>` |
| GET/POST | [`/openapi/v1/fund/sales/vol`](./api-full-spec.md#ep-fund-sales-vol) | 销售机构公募基金保有规模 + 排名（`fund_sales_vol`，季度）。 | `keyword`, `year`, `startYear`, `endYear`, `quarter`, `startDate`, `endDate`, `country`, `currency`, `ptype`, `puborg`, `exchange`, `prd`，`page`,`size` | `List<FundSalesVolModel>` |

#### `bond` — 可转债 + 国债逆回购 + 国债收益率曲线 + 债券大宗（12 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/bond/cb/list`](./api-full-spec.md#ep-bond-cb-list) | 可转债列表筛选（按代码 / 正股代码 / 简称关键字 / 评级）。 | `tsCode`, `stkCode`, `nameKeyword`, `issueRating`，`page`,`size` | `List<CbBasicInfoModel>` |
| GET/POST | [`/openapi/v1/bond/cb/daily`](./api-full-spec.md#ep-bond-cb-daily) | 可转债日 K 线（含纯债价值 / 转股价值 / 溢价率）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbDailyModel>` |
| GET/POST | [`/openapi/v1/bond/cb/factor`](./api-full-spec.md#ep-bond-cb-factor) | 可转债技术因子（cb_factor_pro，含 OHLCV 与 JSONB 动态因子）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbFactorProModel>` |
| GET/POST | [`/openapi/v1/bond/cb/issue`](./api-full-spec.md#ep-bond-cb-issue) | 可转债发行（cb_issue）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbIssueModel>` |
| GET/POST | [`/openapi/v1/bond/cb/call`](./api-full-spec.md#ep-bond-cb-call) | 可转债赎回信息（cb_call）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbCallModel>` |
| GET/POST | [`/openapi/v1/bond/cb/rate`](./api-full-spec.md#ep-bond-cb-rate) | 可转债票面利率分档（cb_rate，每只转债 5–7 行）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbRateModel>` |
| GET/POST | [`/openapi/v1/bond/cb/price-chg`](./api-full-spec.md#ep-bond-cb-price-chg) | 可转债转股价变动（cb_price_chg）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbPriceChgModel>` |
| GET/POST | [`/openapi/v1/bond/cb/share`](./api-full-spec.md#ep-bond-cb-share) | 可转债转股结果（cb_share）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<CbShareModel>` |
| GET/POST | [`/openapi/v1/bond/repo/daily`](./api-full-spec.md#ep-bond-repo-daily) | 国债逆回购日行情（repo_daily）。 | `tsCode`\*, `startDate`, `endDate`，`page`,`size` | `List<RepoDailyModel>` |
| GET/POST | [`/openapi/v1/bond/yc`](./api-full-spec.md#ep-bond-yc) | 国债收益率曲线（yc_cb）。 | `tradeDate`, `startDate`, `endDate`, `tsCode`, `curveType`, `curveTerm`，`page`,`size` | `List<YcCbModel>` |
| GET/POST | [`/openapi/v1/bond/blk`](./api-full-spec.md#ep-bond-blk) | 债券大宗交易（bond_blk，按 trade_date+ts_code+price 唯一）。 | `tradeDate`, `startDate`, `endDate`, `tsCode`, `curveType`, `curveTerm`，`page`,`size` | `List<BondBlkModel>` |
| GET/POST | [`/openapi/v1/bond/blk-detail`](./api-full-spec.md#ep-bond-blk-detail) | 债券大宗交易明细（bond_blk_detail，含买卖营业部）。 | `tradeDate`, `startDate`, `endDate`, `tsCode`, `curveType`, `curveTerm`，`page`,`size` | `List<BondBlkDetailModel>` |

#### `forex` — 外汇基础 + 日线（2 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/forex/obasic`](./api-full-spec.md#ep-forex-obasic) | 外汇产品基础信息（`forex_obasic`）。 | `tsCode`, `startDate`, `endDate`, `classify`, `exchange`，`page`,`size` | `List<ForexObasicModel>` |
| GET/POST | [`/openapi/v1/forex/daily`](./api-full-spec.md#ep-forex-daily) | 外汇日线行情（`forex_daily`）。 | `tsCode`, `startDate`, `endDate`, `classify`, `exchange`，`page`,`size` | `List<ForexDailyModel>` |

#### `intl-macro` — 国际宏观（US 利率、HK HIBOR、国际 LIBOR、民间利率 GZ/WZ）（9 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/intl-macro/us-tycr`](./api-full-spec.md#ep-intl-macro-us-tycr) | 美国国债收益率曲线（`macro_us_tycr`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<UsTycrModel>` |
| GET/POST | [`/openapi/v1/intl-macro/us-trycr`](./api-full-spec.md#ep-intl-macro-us-trycr) | 美国国债实际收益率曲线（`macro_us_trycr`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<UsTrycrModel>` |
| GET/POST | [`/openapi/v1/intl-macro/us-tbr`](./api-full-spec.md#ep-intl-macro-us-tbr) | 美国短期国债利率（`macro_us_tbr`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<UsTbrModel>` |
| GET/POST | [`/openapi/v1/intl-macro/us-tltr`](./api-full-spec.md#ep-intl-macro-us-tltr) | 美国国债长期利率（`macro_us_tltr`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<UsTltrModel>` |
| GET/POST | [`/openapi/v1/intl-macro/us-trltr`](./api-full-spec.md#ep-intl-macro-us-trltr) | 美国国债长期实际利率平均值（`macro_us_trltr`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<UsTrltrModel>` |
| GET/POST | [`/openapi/v1/intl-macro/hibor`](./api-full-spec.md#ep-intl-macro-hibor) | 香港银行间同业拆借利率（`macro_hibor`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<HiborModel>` |
| GET/POST | [`/openapi/v1/intl-macro/libor`](./api-full-spec.md#ep-intl-macro-libor) | 伦敦银行间同业拆借利率（`macro_libor`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<LiborModel>` |
| GET/POST | [`/openapi/v1/intl-macro/gz-index`](./api-full-spec.md#ep-intl-macro-gz-index) | 广州民间借贷利率（`macro_gz_index`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<GzIndexModel>` |
| GET/POST | [`/openapi/v1/intl-macro/wz-index`](./api-full-spec.md#ep-intl-macro-wz-index) | 温州民间借贷利率指数（`macro_wz_index`）。 | `startDate`, `endDate`, `currType`，`page`,`size` | `List<WzIndexModel>` |

#### `news` — 实时新闻 / 资讯（news_list，按类型 / 关键字 / 时间筛选）（2 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/market/news/list`](./api-full-spec.md#ep-market-news-list) | 新闻列表（按类型 / 关键字 / 时间范围筛选）。 | `type`, `titleKeyword`, `startDate`, `endDate`，`page`,`size` | `List<MarketNewsModel>` |
| GET/POST | [`/openapi/v1/market/news/types`](./api-full-spec.md#ep-market-news-types) | 新闻类型字典（type → name）。 | （无参数） | `List<Map<String, String>>` |

#### `tmt` — TMT 票房 / 影视备案 / TW 电子（数据待补齐，暂不外卖）（8 端点）

| 方法 | 路径 | 说明 | 请求字段 | 响应 data |
|---|---|---|---|---|
| GET/POST | [`/openapi/v1/tmt/bo-daily`](./api-full-spec.md#ep-tmt-bo-daily) | 电影日票房（`tmt_bo_daily`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<BoDailyModel>` |
| GET/POST | [`/openapi/v1/tmt/bo-weekly`](./api-full-spec.md#ep-tmt-bo-weekly) | 电影周票房（`tmt_bo_weekly`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<BoWeeklyModel>` |
| GET/POST | [`/openapi/v1/tmt/bo-monthly`](./api-full-spec.md#ep-tmt-bo-monthly) | 电影月票房（`tmt_bo_monthly`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<BoMonthlyModel>` |
| GET/POST | [`/openapi/v1/tmt/bo-cinema`](./api-full-spec.md#ep-tmt-bo-cinema) | 影院日票房（`tmt_bo_cinema`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<BoCinemaModel>` |
| GET/POST | [`/openapi/v1/tmt/film-record`](./api-full-spec.md#ep-tmt-film-record) | 全国电影剧本备案（`tmt_film_record`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<FilmRecordModel>` |
| GET/POST | [`/openapi/v1/tmt/teleplay-record`](./api-full-spec.md#ep-tmt-teleplay-record) | 全国电视剧备案（`tmt_teleplay_record`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<TeleplayRecordModel>` |
| GET/POST | [`/openapi/v1/tmt/twincome`](./api-full-spec.md#ep-tmt-twincome) | 台湾电子产品月营收合计（`tmt_twincome`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<TwincomeModel>` |
| GET/POST | [`/openapi/v1/tmt/twincome-detail`](./api-full-spec.md#ep-tmt-twincome-detail) | 台湾电子月营收明细（`tmt_twincome_detail`）。 | `startDate`, `endDate`, `name`, `cName`, `recNo`, `licenseKey`, `item`, `symbol`，`page`,`size` | `List<TwincomeDetailModel>` |
