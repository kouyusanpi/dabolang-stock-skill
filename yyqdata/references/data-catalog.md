# 按数据维度查接口权限

[大波浪数据](https://www.yyqyx.com/) · [接口清单](api-catalog.md) · [参数和响应](api-full-spec.md)

`python3 query.py --market` 使用两条免 Key 的公开行情接口，无需试用或权限自查，独立于下表。

v3.9.1 的 OpenAPI 共 209 个数据查询接口。权限自查 `/openapi/v1/whoami` 和别名 `/openapi/v1/token/info` 算同一个接口，不计入下表。请同时核对 `scopes` 与 `allowedPaths`。Ultra 为内部权限，公开文档不授予访问权。

| 数据维度 | 接口数 | 最低档位 | 内容 |
|---|---:|---|---|
| `stock.basic` | 6 | free | 股票/公司基础、交易日历、停复牌、IPO、管理层、调研、BSE 映射 |
| `stock.kline` | 8 | free | 日/周/月 K 线、复权因子、多周期涨跌幅、涨跌停、形态匹配、备用日线 |
| `stock.indicator` | 11 | free | 技术指标 (MA/MACD/KDJ/RSI 等) + 估值 (PE/PB/换手/市值) + 短线因子 + 九转 + 指数因子宽表 |
| `stock.index` | 12 | plus | 指数 K 线、申万行业、指数估值、申万周月、权重、国际指数 |
| `stock.minute` | 3 | plus | 分钟 K 线（实时 + 历史）、分钟成交快照、盘前数据、指数分钟 |
| `stock.financial` | 12 | plus | 利润表 / 资产负债表 / 现金流 / 财务指标 / 分红 / 回购 / 质押 |
| `stock.research` | 3 | plus | 券商研报 + 卖方评级 + 月度推荐 |
| `stock.shareholder` | 9 | plus | 股东持仓、机构持仓、流通股东、增减持、港股通持股 |
| `stock.plate` | 15 | pro | 板块/概念/行业分类（东财 DC / 申万 SW / 同花顺 THS / 通达信 TDX / 中信 CI / 开盘啦 KPL）+ 成分股 + 板块行情 |
| `stock.lhb` | 8 | pro | 龙虎榜（上榜清单/单股详情）+ 机构席位 + 券商营业部 + 游资名录/明细 + 开盘啦榜单 |
| `stock.moneyflow` | 7 | pro | 个股资金流（东财/Tushare 多口径）+ 板块资金流 + 板块连续净流入 + 北向/沪深港通资金 |
| `stock.sentiment` | 15 | pro | 热度榜/股吧排名/新闻情绪 + 筹码 cyq + 涨跌停连板天梯 + ST 警示 + 集合竞价 + 大宗交易 + 备用行情 + 放量突破 |
| `stock.hk` | 10 | max | 港股基础 / 日线 / 复权 / 财务 / 指标 / AH 比价 |
| `stock.us` | 9 | max | 美股基础 / 日线 / 复权 / 财务 / 指标 |
| `stock.selection` | 6 | ultra | ML 智能选股 / 价值选股 / 动量选股 / 回测摘要（内部） |
| `market` | 11 | ultra | 宏观经济（CPI/PPI/PMI/GDP/M0M1M2/社融/Shibor/LPR）+ 政策档案 + 经济事件日历 |
| `derivative` | 19 | ultra | 期货 + 期权 + SGE 上海黄金（不含可转债，可转债在 bond） |
| `fund` | 12 | ultra | ETF + 公募基金（NAV / 持仓 / 规模 / 因子 / 分红 / 销售） |
| `bond` | 12 | ultra | 可转债 + 国债逆回购 + 国债收益率曲线 + 债券大宗 |
| `forex` | 2 | ultra | 外汇基础 + 日线 |
| `intl-macro` | 9 | ultra | 国际宏观（US 利率、HK HIBOR、国际 LIBOR、民间利率 GZ/WZ） |
| `news` | 2 | ultra | 实时新闻 / 资讯（news_list，按类型 / 关键字 / 时间筛选） |
| `tmt` | 8 | ultra | TMT 票房 / 影视备案 / TW 电子（数据待补齐，暂不外卖） |
