# 1 分钟历史 K 线（minute-bars）—— 股票 / 期货 / 期权

按北京时间区分历史和当日。A 股与期货的实时 1 分钟数据需核对实时分钟权益，跨日窗口可能同时涉及历史和实时授权。期权分钟线按历史覆盖范围查询。 按品类订阅并使用 Key 调用。股票、衍生品和实时分钟分别授权，部分数据提供免费额度或试用。`whoami` 中的 `scopes`、`allowedPaths` 和 `rateLimitPerMin` 用于核对调用范围、路径和限频。`products` 列出当前 Key 可使用的产品代码，可能包含试用或已有授权，不能据此推断购买记录。实际权益、有效期和剩余额度以[金融数据工作台](https://www.yyqyx.com/data-client/)和服务端校验为准。

> 查某只票 / 某合约的 1 分钟 K 线（股票和期货含盘中实时，期权只查历史）时优先用它们。
> 特点：按时间窗口查、**游标翻页**、单次限量（超限报错不静默截断）、只读本地库（不回源上游）、带热缓存、响应带 **`freshness` 新鲜度**（数据截至何时、是否在交易时段、是否过期）。
> 字段级说明：[api-full-spec.md](./api-full-spec.md) 里搜 `minute-bars`。

## 一眼选端点

| 标的 | 端点 | scope | 数据起点 | 备注 |
|---|---|---|---|---|
| A 股 | `POST /openapi/v1/stock/kline/minute-bars` | `stock.minute` | 2016-08 | 每日 241 根（09:30 起、15:00 止） |
| 期货 | `POST /openapi/v1/derivative/futures/kline/minute-bars` | `derivative` | 2022-09 | 含夜盘；历史表 + 盘中实时表合并，同一分钟实时表优先 |
| 期权 | `POST /openapi/v1/derivative/option/kline/minute-bars` | `derivative` | 2026-08 | 历史自 2026-08 起逐步回填；窗口为空≠无行情 |

GET（query 参数）和 POST（JSON body）都支持，下面示例用 POST。
指数 / ETF / 港股的分钟线**不在**这三个端点里：指数 `stock/kline/index-minute`，ETF `fund/etf/kline/minutes`，港股 `stock/hk/minute`（见 SKILL.md「1 分钟 K 线统一选路」）。

> `TOKEN` / `BASE` 的取法见 SKILL.md「怎么发请求」；示例里只引用变量，**不要 echo 它们**。
> 大响应加 `--compressed`（gzip，传输量减 70–85%）。

## 参数

| 参数 | 必填 | 说明 |
|---|---|---|
| `tsCode` | ✅ | 带交易所后缀，自动 trim + 大写。股票 `600519.SH`；期货 `SC2806.INE`、`AU2606.SHF`；期权 `10011425.SH`、`AG2612P12400.SHF`、`A2705-P-4300.DCE` |
| `date` | 与 `startTime` 二选一 | **某一天**（北京时间自然日）：`2026-11-24` 或 `20261124`，等价于 `[当日 00:00:00, 次日 00:00:00)` |
| `startTime` | 与 `date` 二选一 | 起始时间（**含**），北京时间 `yyyy-MM-dd HH:mm:ss`（也接受 `HH:mm`）。**只给日期会报错**，整天请用 `date` |
| `endTime` | 否 | 结束时间（**不含**），格式同上。缺省 = `startTime` 所在自然日的次日 00:00:00 |
| `order` | 否 | `asc`（默认，时间升序）/ `desc`（倒序，取「最新 N 根」） |
| `limit` | 否 | 单页根数，默认 **240**，上限 **500**（注意：这里不是 `size`/`page`，通用的 `size ≤ 100` 规则不适用本端点） |
| `cursor` | 否 | 翻页游标：上一页响应的 `nextCursor` **原样**传回；首页不传 |
| `latest` | 否 | **「最新 N 根」**（1–500）：不用知道今天是几号，取该标的在今天往前 10 个自然日内最新的 N 根，**按时间升序返回（最新的在最后）**，没有下一页。**与 `date`/`startTime`/`endTime`/`cursor`/`order`/`limit` 互斥**（同时给报 `code=2`） |

- 时间一律按**北京时间**，**不接受**时区后缀（`Z` / `+08:00`）和 Unix 时间戳。区间**左闭右开**。
- `date` 与 `startTime`/`endTime` 不能同时给；`latest` 与上面所有时间 / 分页参数都不能同时给。
- 翻页时 `tsCode`/`startTime`/`endTime`/`order` 必须与首页一致。

## 返回

```json
{
  "code": 0, "msg": "success",
  "data": {
    "tsCode": "600519.SH", "assetType": "stock", "timezone": "Asia/Shanghai",
    "startTime": "2026-11-24 00:00:00", "endTime": "2026-11-25 00:00:00",
    "order": "asc", "limit": 240, "count": 240, "hasMore": true,
    "nextCursor": "c1.1795503540", "cache": "MISS",
    "freshness": {
      "serverTime": "2026-11-24 15:20:03", "latestBarTime": "2026-11-24 15:00:00", "ageSeconds": 1203,
      "sessionState": "CLOSED", "realtime": true, "stale": false,
      "note": "休市，数据截至 2026-11-24 15:00:00，不是实时。"
    },
    "bars": [
      {"tradeTime": "2026-11-24 09:30:00", "open": 1425.0000, "high": 1425.0000, "low": 1425.0000,
       "close": 1425.0000, "vol": 76300.0000, "amount": 108727500.0000}
    ]
  }
}
```

- `startTime`/`endTime`/`order`/`limit` 回显的是**生效值**（缺省补全后），先看这几个确认服务端按什么窗口查的。
- `tradeTime` 是**字符串**（北京时间墙钟，不是毫秒时间戳；旧分钟端点才是毫秒）。
- `hasMore=true` 时 `nextCursor` 有值；`hasMore=false` 时没有这个字段。**没有 `total`**。
- `oi`（持仓量）只在期货 / 期权的 `bars` 里。A 股 `vol` 单位是**股**、`amount` 是**元**；期货 / 期权按库内值透传。
- `cache`：`HIT` / `MISS` / `BYPASS`，只用于排障，业务逻辑别依赖它。
- `bars` 为空：非交易日 / 停牌 / 合约未上市 / 期权尚未回填 / 区间内确实没有。**不等于接口故障，也不等于上游没有行情**。

## 实时 vs 历史（盘中怎么查、数据有多新）

**同一个端点既查历史也查今天盘中**：没有单独的「实时端点」。今天已经产生的分钟线（含最新一根）和历史一样按 `date` / `startTime` 查，或者直接用 `latest=N` 取最新 N 根。

| 标的 | 盘中有没有实时数据 | 更新频率 / 延迟 | 覆盖范围 | 注意 |
|---|---|---|---|---|
| **A 股** | ✅ 有 | 采集任务每分钟一轮（Tushare `rt_min`）。实测（2026-11-25 盘中）：**整分钟后不到 30 秒**最新一根就已入库，bar 的时间标签是该分钟的**结束时刻**；最新一分钟约 97–98% 的票已写入，其余在下一轮补上 | 全市场（约 5500 只） | 盘中某一轮采集失败时那一分钟可能暂缺，**收盘后会回补完整**；落库的分钟之后不再被修订；盘中看 `freshness.ageSeconds` |
| **期货** | ✅ 有，**仅主力 / 成交靠前的约 40–50 个合约** | 每分钟一轮（含夜盘），实测延迟 **< 1 分钟** | 约 40–50 个主力合约；**非主力合约盘中没有实时数据**，收盘后（约 22:00）才有 | 夜盘从前一自然日 21:00 起；`sessionState` 是粗判（不含品种差异和 10:15–10:30 小休） |
| **期权** | ❌ **没有** | 只在收盘后（约 18:00–20:00）入库 | — | 盘中查不到当天数据属正常；`freshness.realtime=false`；要看盘中价请看标的 ETF / 期货的实时分钟 + 期权日 K |

### `freshness`：先看它，再用数据

每个响应都带 `freshness`（每次请求现算，不是缓存里的）：

| 字段 | 含义 |
|---|---|
| `serverTime` | 服务端现在的时间（北京时间） |
| `latestBarTime` | 库里**该标的最新一根**的时间（不受你请求的窗口限制）；没有数据时没有这个字段 |
| `ageSeconds` | `serverTime − latestBarTime`（秒） |
| `sessionState` | `OPEN` 盘中 / `BREAK` 盘间休息 / `CLOSED` 休市 / `NON_TRADING_DAY` 非交易日（粗判） |
| `realtime` | 该类标的**有没有**盘中实时采集（股票、期货 `true`，期权 `false`） |
| `stale` | 盘中但最新一根已落后太多（股票 >180 秒、期货 >20 分钟）——`true` 时**不要当作实时** |
| `note` | 一句中文结论，**可以直接转述给用户**，例如「休市，数据截至 …，不是实时。」 |

**怎么判断能不能当「实时」用**：`sessionState=="OPEN"` 且 `stale==false` 且 `realtime==true`。休市（`CLOSED` / `NON_TRADING_DAY`）时 `latestBarTime` 是上一个交易时段的最后一根——**回复用户时必须说「休市，这是 X 月 X 日 15:00 的数据」，不能说成当前行情**。

### 典型用法（实时）

**1. 「某只票今天到现在的分钟线」**

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/stock/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"600519.SH","date":"2026-11-25","limit":500}'
# date 用今天（北京时间）。盘前 / 非交易日 bars 为空，freshness.note 会告诉你数据截至何时
```

**2. 「某只票现在的最新 30 根 1 分钟线」**（不知道今天是不是交易日也能用）

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/stock/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"600519.SH","latest":30}'
# bars 按时间升序，最后一根是最新的；先看 freshness 再下结论
```

**3. 「螺纹钢主力现在的 1 分钟线」**（先把「主力」解析成具体合约）

```bash
# ① 主力连续 → 当前实际合约（按 tradeDate 倒序，size=1 即最新一天）
curl -sS -X POST "${BASE}/openapi/v1/derivative/futures/main-contract" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"RB.SHF","size":1}'          # 取返回里的 mappingTsCode，例如 RB2601.SHF
# ② 取它最新的 N 根
curl -sS --compressed -X POST "${BASE}/openapi/v1/derivative/futures/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"RB2601.SHF","latest":30}'
# 夜盘 21:00 起；盘中 freshness.sessionState=OPEN；若 realtime=true 但 latestBarTime 很旧，说明该合约不在采集清单里
```

**4. 「某期权合约盘中最新价走势」**——**做不到实时**：期权分钟线收盘后才入库。

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/derivative/option/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"10011425.SH","latest":30}'
# 盘中返回的是上一个交易日的数据，freshness.realtime=false，note 会明说。
# 要给用户盘中参考：用标的 ETF / 期货的实时分钟线（本节示例 2、3），并如实说明期权本身没有盘中分钟数据
```

### 缓存与延迟

响应里的 `cache`：盘中同一请求 15 秒内重复调用会命中缓存（缓存键含「最新一根的时间」，新一分钟入库后不会再拿到旧结果）；休市时缓存更久。**不要**为了「更新鲜」而高频重复请求——采集本身每分钟才一轮，每分钟查一次就够了。缓存不可用时自动直接查库，不影响结果。

## 限量与错误码（超限一律报错，不会静默截断）

| code | 含义 | 你该怎么做 |
|---|---|---|
| 0 | 成功 | 读 `data.bars`；`hasMore` 为 true 就带 `nextCursor` 继续 |
| 2 | 参数非法（缺 `tsCode`、`date` 与 `startTime` 都没给/同时给、时间格式错、`startTime>=endTime`、`limit<=0`、`latest` 与时间 / 分页参数同时给） | 按 `msg` 里的示例改参数，别原样重试 |
| **212** | 时间跨度 > 31 个自然日 | **缩小窗口**，或把大窗口按 ≤31 天分段，每段内用 `nextCursor` 翻页 |
| **213** | `limit`（或 `latest`）> 500 | 降到 ≤500；要更多历史数据用 `nextCursor` 翻页 |
| **214** | `cursor` 非法 / 不在窗口内 | 去掉 `cursor` 从首页重来；翻页时别改 `startTime/endTime/order` |
| 16 | 数据库暂时不可用 | 等 1 分钟重试一次 |
| 205 | 当前 Key 超出限频 | 按服务端限频等待后再查 |
| 206 | 当前 Key 缺少权限 | 检查 scope、订阅和额度，标明本次未获授权 |

**不要一次拉全历史。** 单次最多 31 天、每页最多 500 根；要更长的历史，按月分段 + 逐页翻页，并且边拉边落盘（见下面的循环），别把几万行塞进对话上下文。

## 典型用法（复制即用）

### 1. 「某票某天的分钟线」

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/stock/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"600519.SH","date":"2026-11-24"}'
# 一个交易日 241 根，默认 limit=240 → hasMore=true，带 nextCursor 再取最后 1 根；
# 想一次拿全：加 "limit":500
```

### 2. 「某票今天上午 9:30–10:30」

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/stock/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"000001.SZ","startTime":"2026-11-24 09:30:00","endTime":"2026-11-24 10:30:00","limit":500}'
```

### 3. 「某票最新的 N 根」（不知道最近交易日是哪天时）

开窗 30 天 + 倒序 + `limit=N`，自动落到最近有数据的交易日：

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/stock/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"600519.SH","startTime":"2026-10-26 00:00:00","endTime":"2026-11-26 00:00:00","order":"desc","limit":60}'
# endTime 写「明天 00:00」，startTime 写「30 天前」；返回的 bars[0] 就是最新一根
```

### 4. 「期货主力某个时段」（含夜盘）

先用 `derivative/futures/main-contract` 把「主力」解析成具体合约（如 `SC2806.INE`），再查分钟线。
**夜盘从前一自然日 21:00 开始**——查「11-24 交易日」的全部分钟线，窗口要从 11-23 20:00 起：

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/derivative/futures/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"SC2806.INE","startTime":"2026-11-23 20:00:00","endTime":"2026-11-24 16:00:00","limit":500}'
# 一个交易日（夜盘+日盘）约 556 根 → hasMore=true，用 nextCursor 取剩下的
```

### 5. 「期权某合约盘中」

```bash
curl -sS --compressed -X POST "${BASE}/openapi/v1/derivative/option/kline/minute-bars" \
  -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" \
  -d '{"tsCode":"10011425.SH","startTime":"2026-11-24 09:30:00","endTime":"2026-11-24 11:30:00","limit":500}'
# 返回空 bars：先确认合约代码（option/contracts）和日期在回填范围内（2026-08 起），再用日 K option/kline/daily 兜底
```

### 6. 「拉一个月并落盘」（逐页翻页，边拉边写文件）

```bash
OUT=$(mktemp) || exit 1
CUR=""
while :; do
  BODY=$(python3 - "$CUR" <<'PY'
import json, sys
b = {"tsCode": "600519.SH", "startTime": "2026-11-01 00:00:00", "endTime": "2026-12-01 00:00:00", "limit": 500}
if sys.argv[1]: b["cursor"] = sys.argv[1]
print(json.dumps(b))
PY
)
  RESP=$(curl -sS --compressed -X POST "${BASE}/openapi/v1/stock/kline/minute-bars" \
    -H "Authorization: Bearer ${TOKEN}" -H "Content-Type: application/json" -d "$BODY")
  # 校验 + 追加 bars + 取下一页游标（出错时打印 code/msg 并退出）
  CUR=$(printf '%s' "$RESP" | python3 -c '
import json, sys
r = json.load(sys.stdin)
if r.get("code") != 0:
    sys.exit("code=%s msg=%s" % (r.get("code"), r.get("msg")))
d = r["data"]
with open("'"$OUT"'", "a") as f:
    for bar in d["bars"]:
        f.write(json.dumps(bar, ensure_ascii=False) + "\n")
print(d.get("nextCursor") or "")
') || break
  [ -z "$CUR" ] && break
  sleep "${REQUEST_INTERVAL:?请按 Key 频率设置请求间隔秒数}"
done
wc -l "$OUT"
```

要点：**每页都检查 `code`**；`nextCursor` 为空即结束；窗口超过 31 天就外层再套一层「按月」循环。

## 和旧分钟端点的关系

| 旧端点（保持原行为，不下线） | 差别 |
|---|---|
| `stock/kline/minute`（`startDate/endDate` + `freq`） | 经 Tushare 路由，缺完整性证明的日子会回源上游；OFFSET 分页；时间是毫秒；支持 5/15/30/60min |
| `derivative/futures/kline/minutes`、`derivative/option/kline/minutes`（`startDate/endDate`） | 无时间跨度上限，OFFSET 分页（深页慢）；时间是毫秒 |

**只要 1 分钟 K 线就用 `minute-bars`**；需要 5/15/30/60 分钟聚合的 A 股请继续用 `stock/kline/minute`（显式 `freq`）。
