---
title: "PG数据类型"
type: concept
tags: [PostgreSQL, 数据类型, 数据库, 选型, JSONB, 序列]
sources: [raw/09-archive/PostgreSQL这么多优势，为什么还要使用MySQL？？.md, raw/09-archive/2026-10-30 - 面试官：如果要存ip地址，用什么数据类型比较好.md]
last_updated: 2026-12-16
---

# PG 数据类型

PostgreSQL 与 MySQL 拉开差距最明显的地方之一，就是它的**类型系统**：很多在其他库里要靠额外字段、字符串约定或扩展才能表达的东西（数组、范围、JSON、IP、几何），在这里都是**内置的、可在索引上直接操作的一等类型**。[[PostgreSQL]] 页把"数据类型丰富：ARRAY、范围类型、复合类型、JSONB"列为其技术优势之一，[[摘要-PostgreSQL-vs-MySQL]] 也是从这个维度解释国产数据库为何普遍基于 PG。

本页按"基础标量 → 结构化 → 专用 → 系统类型 → 选型 → 常见坑"组织，重点是把**反直觉的语义和边界**讲清楚。

## 一、分层总览

| 层 | 类型族 | 典型代表 |
|---|---|---|
| 基础标量 | 数值、字符、布尔、二进制、日期时间 | `int` `numeric` `text` `bool` `bytea` `timestamptz` |
| 标识与枚举 | 自增、UUID、枚举、域 | `serial` `uuid` `enum` `domain` |
| 结构化 | JSON、数组、复合、范围 | `jsonb` `int[]` `ROW` `tstzrange` |
| 专用 | 网络、位串、几何、全文检索 | `inet` `bit varying` `point` `tsvector` |
| 系统 | 目录/伪类型 | `oid` `regclass` `pg_lsn` `anyelement` `trigger` |

## 二、数值类型

| 类型 | 存储 | 范围 / 精度 |
|---|---|---|
| `smallint` (int2) | 2 字节 | -32768 ~ 32767 |
| `integer` (int4) | 4 字节 | 约 ±21 亿 |
| `bigint` (int8) | 8 字节 | 约 ±9.22×10¹⁸ |
| `numeric(p,s)` / `decimal` | 变长 | 精确小数；p ≤ 131072，s ≤ 16383 |
| `real` (float4) | 4 字节 | 6 位有效数字 |
| `double precision` (float8) | 8 字节 | 15 位有效数字 |
| `money` | 8 字节 | 依赖 `lc_monetary` 区域设置 |

- **整数溢出直接报错**（`integer out of range`），不静默回绕——迁移老代码时要留意。
- **`numeric` 是精确十进制**：金额、税率、任何"差一分钱要对得上"的场景必须用它；代价是运算比浮点慢一个量级。**绝不用 `real`/`double` 存金额**，也**不建议用 `money`**（受区域设置影响、跨库迁移最易出问题）。
- `numeric` **声明精度才有意义**：不带 `(p,s)` 会原样保留输入小数位、不取舍；声明了才强制舍入并校验溢出。
- 浮点特殊值 `Infinity`、`-Infinity`、`NaN`；PG 里 `NaN = NaN` 为 **true**（与 IEEE 754 不同），排序时 `NaN` 最大。
- `serial`/`bigserial` **不是数据类型**，只是建表期语法糖（建序列 + 默认值 `nextval`），详见 [[postgresql-primary-key-autoincrement]]；新代码优先 `GENERATED ... AS IDENTITY`。

```sql
CREATE TABLE t (
  id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  qty     integer NOT NULL CHECK (qty > 0),
  amount  numeric(19,4) NOT NULL,   -- 金额
  ratio   double precision          -- 仅科学计算用浮点
);
```

## 三、字符类型

| 类型 | 说明 | 建议 |
|---|---|---|
| `text` | 变长，无长度上限（实际受 1GB/字段限制） | **默认首选** |
| `varchar(n)` | 变长，超长报错 | 仅在需要业务长度约束时用 |
| `char(n)` | 定长，不足补空格 | **不要用** |
| `"char"` | 单字节内部类型（带引号） | 业务禁用 |

1. **`varchar(n)` 不比 `text` 省空间、也不更快**。变长字符串头部开销相同，`n` 只是一个约束（相当于 `CHECK`）。"varchar(255) 更省"是 MySQL 时代的思维惯性。
2. **`char(n)` 会补空格**：`'ab'::char(5)` 存成 `'ab   '`，比较时忽略尾部空格，但拼接、`length()`、导出都会体现，是典型的隐性 bug 源。只有对接必须定长的老系统才用。
3. **超长是报错不是截断**：往 `varchar(10)` 插 11 个字符直接 `value too long for type character varying(10)`。

字符串字面量三种写法：单引号 `'it''s'`；美元引用 `$$it's$$`（写函数体、正则、HTML 首选）；`E'...'` 转义字符串。

## 四、日期时间类型（最容易出错）

| 类型 | 存储 | 语义 |
|---|---|---|
| `date` | 4 字节 | 仅日期 |
| `time` | 8 字节 | 一天内时间，无时区 |
| `time with time zone` | 12 字节 | **基本不该用**：没有日期就无法确定偏移 |
| `timestamp` | 8 字节 | 不带时区，存"字面时间" |
| `timestamptz` | 8 字节 | 带时区，内部统一存 UTC |
| `interval` | 16 字节 | 时间段（月、日、微秒三段） |

- `timestamp`（口语 `timestamp without time zone`）存的是**屏幕上看到的数字**，不带时区。北京写 `2026-01-01 09:00`，纽约读出来仍是 `2026-01-01 09:00`。
- `timestamptz` 内部存**UTC 瞬间**：写入按会话 `TimeZone` 解释字符串，读出按会话 `TimeZone` 渲染；同一瞬间在不同时区显示不同，但**比较、排序、求差永远正确**。
- 结论：**记录"事件发生的瞬间"（创建时间、支付时间、日志时间）一律 `timestamptz`**；只有"当地墙上时间且永远属于该地"（门店营业时间、合同签署地日期）才用 `timestamp` 或 `date`。
- `now()` / `current_timestamp` 返回 `timestamptz` 且在**同一事务内固定不变**（要真实时钟用 `clock_timestamp()`）；`current_date` 返回 `date`。
- `AT TIME ZONE` 在 `timestamptz` 与 `timestamp` 之间**双向语义相反**：一个是"换算成该时区的墙上时间"，一个是"把墙上时间当成该时区来解释"。用错方向是跨时区事故的常见来源。
- 特殊值：`infinity`、`-infinity`、`epoch`、`now`、`today`、`tomorrow`、`allballs`（00:00:00）。
- `interval` 的"月/日"与秒不可互换（1 月 + 1 月 = 2 月，天数不定），"加 3 个月"要用 `+ interval '3 months'` 而不是加 90 天。

## 五、布尔、二进制、UUID

- **`boolean`**：1 字节三态 `true/false/NULL`；输入接受 `t/true/yes/on/1` 与 `f/false/no/off/0`，输出统一 `t/f`。不要用 `char(1)` 或 `smallint` 模拟——`WHERE is_deleted = false` 能走部分索引，可读性也更好。
- **`bytea`**：变长二进制，最大 1GB；超过约 2KB 走 TOAST 压缩/外存。输入有 hex（`'\xdeadbeef'`）与 escape 两种格式。文件本身建议只存路径，大对象用 `lo_*` 或对象存储。
- **`uuid`**：16 字节。PG13+ 内置 `gen_random_uuid()`；老版本用 `uuid-ossp` 的 `uuid_generate_v4()`。作为主键的取舍见 [[UUID]] 与 [[雪花算法]]——随机写导致 [[页分裂]]、"自增 > 雪花 > UUID"的结论在 PG 上同样成立，因为 PG 也是 [[B+树]] 聚簇式索引（[[聚簇索引]]）。

## 六、枚举与域

**`enum`**：4 字节，**按定义顺序比较排序**（不是字典序），类型安全、存储紧凑。

```sql
CREATE TYPE order_status AS ENUM ('created','paid','shipped','closed');
```

坑：**不能删除枚举值**，只能 `ALTER TYPE ... ADD VALUE`（新值在同事务内不能立即使用）；改顺序要重建类型。所以"状态会频繁增删"的业务更稳的是 `smallint + CHECK` 或字典表——[[PostgreSQL]] 页记录的云梯 SaaS 项目正是"状态/类型用 `SMALLINT` + `CHECK`"。

**`domain`**：给基础类型套一层可复用约束，适合全库统一的正数金额、手机号、邮箱。

```sql
CREATE DOMAIN positive_amount AS numeric(19,4) CHECK (VALUE > 0);
```

约束集中在一处、`\d` 能看到、后续改约束只改域。

## 七、网络、位串、几何

| 族 | 类型 | 说明 |
|---|---|---|
| 网络 | `inet` | IP 主机地址 + 可选掩码，IPv4/IPv6 通用 |
| | `cidr` | 网络段，强制掩码后主机位为 0 |
| | `macaddr` / `macaddr8` | 6 / 8 字节 MAC |
| 位串 | `bit(n)` / `bit varying(n)` | 定长/变长比特串，支持 `& | #` 位运算 |
| 几何 | `point` `line` `lseg` `box` `path` `polygon` `circle` | 可建 GiST 索引 |

网络类型的杀手鐧是**能比较、能判包含**：`inet '192.168.1.5' << inet '192.168.1.0/24'` 为 true，另有 `&&`（重叠）、`>>`（包含）。因此**存 IP 用 `inet` 而非 `varchar(15)`**：省空间 + 直接查网段 + 连转换函数都省了（不用 MySQL 的 `INET_ATON`/`INET_NTOA`）。这与 [[IP地址存储]] 中"IPv4 用整数优于字符串"的结论方向一致，在 PG 里表达更自然。

几何类型适合"附近的人 / 矩形范围 / 多边形围栏"，配合 GiST 索引即可，复杂 GIS 再上 PostGIS。

## 八、JSON 与 JSONB

[[JSONB]] 是本族主力，这里补全与 `json` 的对比：

| 维度 | `json` | `jsonb` |
|---|---|---|
| 存储 | 原始文本 | 解析后的二进制 |
| 空白/键顺序/重复键 | 原样保留 | 去空白、键重排、重复键只留最后一个 |
| 写入速度 | 快（只校验） | 慢（要解析） |
| 查询/索引 | 无内置索引 | **GIN 索引**，支持 `@>` `?` `?|` `?&` |
| 更新 | 整体重写 | `jsonb_set` 等函数式局部更新 |

选型近乎默认：**要查询就 `jsonb`**；`json` 只用于"必须逐字节保留原文"（存证、签名校验）。

```sql
SELECT data->>'name', data->'tags'->0 FROM t WHERE data @> '{"type":"order"}';
SELECT jsonb_path_query(data, '$.items[*] ? (@.qty > 2)');    -- JSONPath, PG12+
CREATE INDEX idx_t_data ON t USING gin (data jsonb_path_ops); -- 只支持 @>，索引更小更快
```

边界：**JSONB 适合"结构不固定、整体读写"的字段**（配置、扩展属性、第三方回调原文）。核心业务字段塞进 JSONB 会失去约束、外键、统计信息和列级权限。云梯项目的做法是"JSONB 放结构不固定字段、常查字段单独建列"，值得照抄。

## 九、数组、范围、复合类型

**数组**：任意类型加 `[]`（含自定义类型）；**下标从 1 开始**；多维必须是矩形。

```sql
SELECT tags[1], array_length(tags,1) FROM t WHERE 'java' = ANY(tags);
SELECT unnest(tags) FROM t;                    -- 展开成行
CREATE INDEX ON t USING gin (tags);            -- 数组可建 GIN
SELECT array_agg(name ORDER BY id) FROM t;     -- 聚合成数组
```

边界：数组是**反范式**的，适合标签、多选值、少量元数据这类"只整体读、不做关联查询"的场景。一旦要按元素 join、按元素更新、或数量无上限，就该拆子表，否则会踩 [[摘要-sql八种性能陷阱写法]] 里那类条件无法下推的坑。

**范围类型**：`int4range` `int8range` `numrange` `tsrange` `tstzrange` `daterange`；PG14+ 增加 `multirange` 表示多个不相连区间。

```sql
SELECT * FROM booking WHERE during && tstzrange('2026-01-01','2026-02-01');
-- 杀手鐧：排他约束，从数据库层面杜绝会议室重复预订
ALTER TABLE booking ADD CONSTRAINT no_overlap
  EXCLUDE USING gist (room_id WITH =, during WITH &&);
```

"查一遍再插入"永远解决不了的并发问题，PG 用一条 DDL 从根上堵死。

**复合类型**：`CREATE TYPE addr AS (city text, street text);`，列可整体存储，函数可用 `RETURNS SETOF addr`；日常更多直接 `ROW(...)` 或 `RETURNS TABLE(...)`。

## 十、全文检索与系统类型

- **`tsvector` / `tsquery`**：内置全文检索，`to_tsvector('simple', body) @@ to_tsquery('simple','pg & index')`，配 GIN。**中文分词需额外扩展**（`zhparser`、`pg_jieba`），效果必须按实际语料试——[[PostgreSQL]] 的 AI 选型小节已记录这一点。
- **`xml`**：`XMLPARSE` / `xpath`，使用较少。
- **`oid` 及 `regclass`/`regproc`/`regtype`**：系统目录用；写 DDL 脚本时 `'orders'::regclass` 很方便。
- **`pg_lsn`**：WAL 位点，逻辑复制 / CDC 场景用。
- **伪类型**（只能用于函数签名，不能建列）：`anyelement`、`anyarray`、`void`、`record`、`trigger`、`cstring`、`internal`。

## 十一、选型速查

| 场景 | 选择 | 理由 |
|---|---|---|
| 主键 | `bigint GENERATED ALWAYS AS IDENTITY` | 顺序写、8 字节够用 |
| 分布式唯一 ID | `uuid` 或雪花 `bigint` | 见 [[UUID]]、[[雪花算法]] |
| 金额 | `numeric(19,4)` | 精确、可审计 |
| 时间点 | `timestamptz` | 跨时区比较永远正确 |
| 纯日期 | `date` | 别用 timestamp 存 00:00 |
| 状态 | `smallint` + `CHECK`，或 `enum` | 省空间、可加约束 |
| 短文本 | `text`（要限长再加 `varchar(n)`） | 无性能差异 |
| 半结构化 | `jsonb` | 可索引、可查询 |
| IP | `inet` | 省空间、可判网段 |
| 多值标签 | `text[]` + GIN | 只整体读时最简单 |
| 时间段防重叠 | `tstzrange` + `EXCLUDE` | 数据库级并发安全 |

## 十二、高频坑（12 条）

1. `char(n)` 补空格，比较、拼接、长度全都会出问题——别用。
2. 以为 `varchar(255)` 更省空间——并不会，它只是约束。
3. 把 `timestamp` 当 `timestamptz` 用，跨时区上线后数据整体偏 8 小时。
4. 用 `now()` 取"同一事务内不同时刻"的时间戳——事务内它是不变的。
5. 金额用 `float8`，对账差一分钱且永远查不出来。
6. 用 `money`，换机器 `lc_monetary` 一变全部错乱。
7. `serial` 的序列属主/权限跟表走，`pg_dump` 恢复顺序不当会丢默认值；新库用 `IDENTITY`（见 [[postgresql-primary-key-autoincrement]]）。
8. 把核心业务字段塞进 `jsonb`，结果无法建外键、无法统计、无法列级授权。
9. 数组当关联表用，元素一多所有查询退化成全表扫。
10. `enum` 加值后在同一事务里立即使用——报 `unsafe use of new value`。
11. 期待 MySQL 式隐式转换：`WHERE varchar_col = 123` 在 PG 直接报 `operator does not exist`。这其实是优点，但迁移时会暴露一堆不合规范的 SQL。
12. 忘记 TOAST 的存在：大文本/二进制超约 2KB 会被压缩或挪到 TOAST 表，`SELECT *` 会把它们一并拉出，列表页务必只取需要的列。

## 知识冲突

- **IP 存储的推荐形态**：[[IP地址存储]] 基于 MySQL 语境推荐 `UNSIGNED INT`（4 字节）或 `VARBINARY`；本页在 PostgreSQL 语境推荐内置 `inet`（IPv4 7 字节 / IPv6 19 字节，含掩码位）。两者并不矛盾——MySQL 没有 `inet` 类型才被迫用整数模拟；PG 下 `inet` 换来的是"可直接比较与判网段"，磁盘多 3 字节通常不值一提。若 PG 场景对空间极度敏感，整数方案仍是可选替代。

## 关联连接

- [[PostgreSQL]] — 所属数据库系统，本页是其类型系统详解
- [[JSONB]] — 二进制 JSON 类型
- [[Sequence]] — 独立序列对象（自增的底层机制）
- [[postgresql-primary-key-autoincrement]] — 主键自增：SERIAL/IDENTITY/存量表改造
- [[IP地址存储]] — IP 存储选型（MySQL 语境），本页记录 PG 的 `inet` 方案差异
- [[MySQL]] — 对比数据库，两者类型语义差异集中在本页「知识冲突」与坑位清单
- [[摘要-PostgreSQL-vs-MySQL]] — 来源（类型丰富度作为 PG 优势）
- [[摘要-mysql-primary-key-strategy]] — 主键类型选型（自增/UUID/雪花）的性能证据
- [[UUID]] — 主键候选类型
- [[雪花算法]] — 分布式 ID 方案
- [[B+树]] — 索引结构，解释随机主键为何变慢
- [[页分裂]] — 随机 UUID 主键的写入代价
- [[聚簇索引]] — 主键顺序与写入性能的关系
- [[pgvector]] — 扩展提供的 `vector` 类型
- [[摘要-sql八种性能陷阱写法]] — 类型不匹配导致索引失效等通用陷阱
