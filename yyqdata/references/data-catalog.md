# 按数据维度查接口权限

[大波浪数据](https://www.yyqyx.com/) · [接口清单](api-catalog.md) · [参数和响应](api-full-spec.md)

`python3 query.py --market` 使用两条免 Key 的公开行情接口，无需试用或权限自查，独立于下表。

v3.10.2 收录 209 个数据接口（206 个只读查询、3 个选股执行入口）及 1 个权限自查接口。`/openapi/v1/token/info` 是 `/openapi/v1/whoami` 的别名。

按品类订阅并使用 Key 调用。股票、衍生品和实时分钟分别授权，部分数据提供免费额度或试用。`whoami` 中的 `scopes`、`allowedPaths` 和 `rateLimitPerMin` 用于核对调用范围、路径和限频。`products` 列出当前 Key 可使用的产品代码，可能包含试用或已有授权，不能据此推断购买记录。实际权益、有效期和剩余额度以[金融数据工作台](https://www.yyqyx.com/data-client/)和服务端校验为准。

按北京时间区分历史和当日。A 股与期货的实时 1 分钟数据需核对实时分钟权益，跨日窗口可能同时涉及历史和实时授权。期权分钟线按历史覆盖范围查询。

仅查询已有结果。`execute` 会触发重算，可能覆盖已有结果。不得用它补空、验权、试连接或自动重试。

| 数据维度 | 接口数 | 内容 |
|---|---:|---|
| `stock.basic` | 6 | 股票/公司基础、交易日历、停复牌、IPO、管理层、调研、BSE 映射 |
| `stock.kline` | 8 | 日/周/月 K 线、复权因子、多周期涨跌幅、涨跌停、形态匹配、备用日线 |
| `stock.indicator` | 11 | 技术指标 (MA/MACD/KDJ/RSI 等) + 估值 (PE/PB/换手/市值) + 短线因子 + 九转 + 指数因子宽表 |
| `stock.index` | 12 | 指数 K 线、申万行业、指数估值、申万周月、权重、国际指数 |
| `stock.minute` | 3 | 分钟 K 线（实时 + 历史）、分钟成交快照、盘前数据、指数分钟 |
| `stock.financial` | 12 | 利润表 / 资产负债表 / 现金流 / 财务指标 / 分红 / 回购 / 质押 |
| `stock.research` | 3 | 券商研报 + 卖方评级 + 月度推荐 |
| `stock.shareholder` | 9 | 股东持仓、机构持仓、流通股东、增减持、港股通持股 |
| `stock.plate` | 15 | 板块/概念/行业分类（东财 DC / 申万 SW / 同花顺 THS / 通达信 TDX / 中信 CI / 开盘啦 KPL）+ 成分股 + 板块行情 |
| `stock.lhb` | 8 | 龙虎榜（上榜清单/单股详情）+ 机构席位 + 券商营业部 + 游资名录/明细 + 开盘啦榜单 |
| `stock.moneyflow` | 7 | 个股资金流（东财/Tushare 多口径）+ 板块资金流 + 板块连续净流入 + 北向/沪深港通资金 |
| `stock.sentiment` | 15 | 热度榜/股吧排名/新闻情绪 + 筹码 cyq + 涨跌停连板天梯 + ST 警示 + 集合竞价 + 大宗交易 + 备用行情 + 放量突破 |
| `stock.hk` | 10 | 港股基础 / 日线 / 复权 / 财务 / 指标 / AH 比价 |
| `stock.us` | 9 | 美股基础 / 日线 / 复权 / 财务 / 指标 |
| `stock.selection` | 6 | ML 智能选股 / 价值选股 / 动量选股，含三个执行入口 |
| `market` | 11 | 宏观经济（CPI/PPI/PMI/GDP/M0M1M2/社融/Shibor/LPR）+ 政策档案 + 经济事件日历 |
| `derivative` | 19 | 期货 + 期权 + SGE 上海黄金（不含可转债，可转债在 bond） |
| `fund` | 12 | ETF + 公募基金（NAV / 持仓 / 规模 / 因子 / 分红 / 销售） |
| `bond` | 12 | 可转债 + 国债逆回购 + 国债收益率曲线 + 债券大宗 |
| `forex` | 2 | 外汇基础 + 日线 |
| `intl-macro` | 9 | 国际宏观（US 利率、HK HIBOR、国际 LIBOR、民间利率 GZ/WZ） |
| `news` | 2 | 实时新闻 / 资讯（news_list，按类型 / 关键字 / 时间筛选） |
| `tmt` | 8 | TMT 票房 / 影视备案 / TW 电子（请核实覆盖期） |
