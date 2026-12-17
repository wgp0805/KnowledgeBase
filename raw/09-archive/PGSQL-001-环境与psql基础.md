# PostgreSQL 001：环境、三层结构与 psql 基础

> 用 psql 在 Docker 容器里完成建库、建模式、建表、插数据、查询，并搞懂 PostgreSQL 的「库 → 模式 → 表」三层结构和 search_path。
>
> 环境：PostgreSQL 17.6 (Alpine) · Docker 容器 `pgsql-lab` · Windows 11 · PowerShell 7

## 结论先行

- PostgreSQL 是**三层**：连接 → 数据库 → 模式(schema) → 表；MySQL 是**两层**（数据库 → 表）。模式相当于数据库里的“文件夹”。
- 表名不写模式时，按 `search_path` 从左到右找，默认是 `"$user", public`；找不到就报 `relation "xxx" does not exist`。
- **`\d` 家族看结构，`SELECT` 看数据**：`\dt` 列的是“有哪些表”，不会返回表里的行。
- `template1` 是可改的默认模板，`template0` 是只读的干净模板（`datallowconn = f`）。

## 一、环境与进入方式

### 宿主机（Windows PowerShell）只负责进容器

```powershell
docker exec -it pgsql-lab bash
```

### 进入容器后（提示符 `/ #`）全是纯 psql 命令

```sh
psql -U postgres -d comm_ops
```

看到 `comm_ops=#` 就说明进了 psql。退出：`\q` 退出 psql，`exit` 退出容器。

> 容器内走 Unix socket，匹配 `pg_hba.conf` 的 `local all all trust`，**不用密码**。
> DBX / 宿主机经端口映射进来，源 IP 是 Docker 网关，匹配 `host all all all scram-sha-256`，**要密码**。

### 为什么两种方式认证不同：pg_hba.conf 从上往下匹配

```
local   all   all                     trust           ← 容器内 socket，免密
host    all   all   127.0.0.1/32      trust           ← 容器自己回环，免密
host    all   all   ::1/128           trust
host    all   all   all               scram-sha-256   ← 其他来源，要密码
```

第一条命中就生效，后面的不再看。

## 二、三层结构

| | MySQL | PostgreSQL |
|---|---|---|
| 层级 | 连接 → 数据库 → 表 | 连接 → 数据库 → **模式** → 表 |
| 不指定位置建表 | 放到当前数据库 | 放到 `public` 模式 |
| 完整表名 | `库.表` | `库.模式.表` |
| 全库唯一标识表 | 库+表名 | 库+模式+表名 |

建库时会自动带三个库：`postgres`（默认工作库）、`template1`（默认模板）、`template0`（干净模板）。

## 三、psql 元命令速查

| 命令 | 作用 |
|---|---|
| `\l` | 列出所有数据库 |
| `\dn` | 列出当前库的模式 |
| `\dt netops.*` | 列出 `netops` 模式下的所有表 |
| `\d netops.device` | 看表结构（字段、类型、约束、索引） |
| `\c comm_ops` | 切换数据库（提示符会变） |
| `\q` | 退出 psql |

**反斜杠命令只有 psql 认，DBX 不认。** 在 DBX 里要看库列表得写 SQL 查系统表：

```sql
SELECT datname, pg_encoding_to_char(encoding) AS encoding FROM pg_database ORDER BY datname;
SELECT schema_name FROM information_schema.schemata ORDER BY schema_name;
```

## 四、建库 → 建模式 → 建表 → 插数据

```sql
CREATE DATABASE comm_ops ENCODING 'UTF8';
\c comm_ops
CREATE SCHEMA netops;
CREATE TABLE netops.device (id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY, name text NOT NULL, ip text, status text DEFAULT 'ONLINE');
INSERT INTO netops.device (name, ip) VALUES ('olt-01', '10.1.1.1') RETURNING id, name, status;
INSERT INTO netops.device (name, ip) VALUES ('onu-01', '10.1.1.2') RETURNING id, name, status;
SELECT * FROM netops.device;
```

要点：

- `GENERATED ALWAYS AS IDENTITY`：自增主键，数据库自动生成，不用手动传值（PG 10+ 推荐写法）
- `DEFAULT 'ONLINE'`：插入时不写这一列，自动填 `ONLINE`
- `RETURNING`：插入后直接返回这一行，省一次 SELECT（MySQL 没有）

### 读 `\d netops.device` 的输出

```
 Column |  Type   | Collation | Nullable |           Default
--------+---------+-----------+----------+------------------------------
 id     | integer |           | not null | generated always as identity
 name   | text    |           | not null |
 ip     | text    |           |          |
 status | text    |           |          | 'ONLINE'::text
Indexes:
    "device_pkey" PRIMARY KEY, btree (id)
```

- `not null` / 空 = 是否可空
- `Default` 列显示默认值
- 主键会自动建一个 btree 索引（`device_pkey`），不用手建

## 五、search_path：为什么只敲 `\dt` 看不到 device

```sql
SHOW search_path;          -- "$user", public
\dt                        -- Did not find any relations.
SELECT * FROM device;      -- ERROR: relation "device" does not exist
\dt *.*                    -- 能看到所有模式下的表，包括 netops.device
```

`search_path` 是一个**列表**，PG 从左往右找。`device` 在 `netops` 模式里，不在默认的 `"$user", public` 里，所以找不到。

### 查 netops.device 数据的三种写法

```sql
-- 1. 全限定名（最常用）
SELECT * FROM netops.device;

-- 2. 改 search_path 后查短名
SET search_path TO netops;
SELECT * FROM device;

-- 3. 改 search_path 时保留 public（两边都能找）
SET search_path TO netops, public;
SELECT * FROM device;
```

> `\dt device` 会报 `Did not find any relation named "device"`，原因同样是 search_path 里没有 netops。

## 六、template0 和 template1

```sql
SELECT datname, datistemplate, datallowconn FROM pg_database ORDER BY datname;
-- template0 | t | f
-- template1 | t | t
```

| | template1 | template0 |
|---|---|---|
| 能连进去吗 | 能（`datallowconn = t`） | 不能（`datallowconn = f`） |
| 作用 | 默认模板，`CREATE DATABASE` 复制的就是它 | 干净出厂模板，改编码/排序规则时才用 |
| 能改吗 | 能，改完新库都会带上 | 不能改，保持原始状态 |

**一句话**：`template1` 是可改的母版，`template0` 是只读的出厂镜像。

## 常见坑

| 坑 | 现象 | 解决 |
|---|---|---|
| 只敲 `\dt` | 看不到 `netops.device` | 用 `\dt netops.*` 或 `\dt *.*`，或设 search_path |
| 用 `\dt` 查数据 | 只列了表名，没有数据行 | 查数据用 `SELECT` |
| `\dt device` | `Did not find any relation named "device"` | 加模式名 `\dt netops.device` |
| 在 DBX 里敲 `\l` | 语法错误 | DBX 不认元命令，查 `information_schema` 或 `pg_database` |
| PowerShell 粘贴多行 SQL | 报错/被拆行执行 | 每条 SQL 写成一行，用分号结尾 |
| 容器内敲 `psql` 问密码 | 不会问，直接进 | 走 socket 匹配 `trust`；跨 TCP 才要密码 |
| `docker exec` 不加 `-i` | 管道里的 SQL 传不进去 | 管道模式用 `docker exec -i`，交互式用 `-it` |

## 速查表

| 命令 | 作用 |
|---|---|
| `docker exec -it pgsql-lab bash` | 宿主机 → 进容器 |
| `psql -U postgres -d comm_ops` | 容器内 → 进 psql |
| `\l` `\dn` `\dt netops.*` `\d netops.device` | 看库 / 模式 / 表 / 表结构 |
| `\c 库名` | 切换数据库 |
| `SELECT * FROM netops.device;` | 查数据 |
| `SHOW search_path;` | 看当前 search_path |
| `SET search_path TO netops, public;` | 改 search_path |
