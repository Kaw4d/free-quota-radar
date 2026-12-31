# 官方免费额度核验：数据 / 工具 / 其他类（10 项）

- 核验日期：2026-12-31
- 方法：只用 `browser.search` / `browser.open` 只读查官方定价/限额页，未注册、未登录。
- 绑卡口径：官方页明说无需绑卡才写“否”；官方页未明说写“未明”，不以第三方说法替代。

## 替换说明（如实标注）

1. **PlanetScale 已无免费档 → 换 TiDB Cloud Starter。** PlanetScale 官方计划页明说不提供免费计划（原 Developer/Hobby），所有数据库需付费订阅，单节点 Postgres 起价 $5/月。官方来源：https://planetscale.com/docs/planetscale-plans
2. **Elastic Cloud 无永久免费档 → 换 Meilisearch（开源自托管）。** Elastic 官方定价 FAQ 只给 Elastic Cloud 14 天免费试用（8GB RAM / 240GB 存储），自托管软件可免费下载。官方来源：https://www.elastic.co/pricing/faq 。Meilisearch Cloud 同样无永久免费档（14 天试用后约 $20/月起），其官方免费项是 MIT 开源引擎自托管，故下表按“自托管免费”计入并标注服务器成本自担；Algolia 已在原清单中单独计入，不重复计数。

## 核验表（10 项）

| # | 名称 | 官方来源 URL | 免费额度 | 关键限制 | 核验日期 | 是否需绑卡 |
|---|---|---|---|---|---|---|
| 1 | MongoDB Atlas Free（M0） | https://www.mongodb.com/zh-cn/pricing?locale_fallback=it-it&msockid=11b2e839277c636411b3fe7b261e626f&utm_source=openai | 512MB 存储，共享 RAM / 共享 vCPU，$0 | 官方定价页定位为学习/探索、资源有限；Free 层级不支持备份服务 | 2026-12-31 | 未明 |
| 2 | TiDB Cloud Starter（替换 PlanetScale） | https://docs.tidb.io/tidbcloud/select-cluster-tier/ | MySQL 兼容：每组织前 5 个实例各含行存储 5 GiB + 列存储 5 GiB + 50 million RUs/月；PostgreSQL 兼容（Public Preview）：前 10 个实例各 50 GiB + 500 million RUs/月 | 达配额后立即拒绝新连接、已有连接限流，次月重置或提高配额后恢复；创建超过 5 个 MySQL 兼容免费实例需加卡并设消费上限；PostgreSQL 兼容为预览期免费 | 2026-12-31 | 否（官方明说 No credit card is required to get started） |
| 3 | Redis Cloud Free（Essentials 30 MB） | https://redis.io/docs/latest/operate/rc/subscriptions/view-essentials-subscription/essentials-plan-details/ | 30 MB 单数据库免费 | 并发连接 30；月网络带宽 5 GB；最大吞吐 100 ops/sec；CIDR allow rules 1 条；官方定位为学习与原型，付费档 250 MB 起才有高可用/备份等 | 2026-12-31 | 未明 |
| 4 | Meilisearch 开源自托管（替换 Elastic Cloud） | https://www.meilisearch.com/pricing | MIT 开源引擎本地/自托管免费，官方未在该页给搜索/文档用量上限 | 不是云免费档：Meilisearch Cloud 为付费托管，约 $20/月起（$0.02/小时起），仅 14 天免费试用；自托管需自备服务器并承担运维、磁盘与带宽成本 | 2026-12-31 | 否（自托管无需绑卡；Cloud 试用官方明说 No credit card required） |
| 5 | Algolia Free Plan | https://www.algolia.com/pricing/free-plan | 10K search requests/月；50K records；5K recommendation requests/月；5K crawls/月 | 免费档额度封顶，超出需转 Grow 等付费档（Grow 为 10K 搜索/月含内、超出 $0.50/额外 1K） | 2026-12-31 | 否（官方明说 No credit card required） |
| 6 | Sentry Developer | https://sentry.io/pricing/ | Errors 5,000；Spans 5M；Session replays 50；Logs 5 GB；Attachments 1 GB；Uptime monitors 1；Cron monitors 1；Application Metrics 5 GB（均为套餐内含量） | 仅 1 用户；10 个自定义仪表盘；无第三方集成；免费档不允许购买额外用量，超额不接受；新账号先 14 天试用，期满自动转免费 Developer | 2026-12-31 | 未明 |
| 7 | Grafana Cloud Free | https://grafana.com/products/cloud/free-tier/?pg=grafana-vs-datadog&plcmt=txt-img-alternating | $0 永久免费，全部 Grafana Cloud 服务带用量上限，含 Grafana Assistant / Investigations / Agent Observability 的免费月额度；metrics、logs、traces、profiles、k6 保留 14 天 | 社区支持；无更高摄入/保留上限、无付费支持与 SLA；官方免费页未列具体数值上限，明说以 Grafana Cloud 定价页为准（本次工具未直接取回官方定价页数值，故不把第三方转引的 10k series / 50 GB 等写成官方核实值） | 2026-12-31 | 否（官方明说 no credit card required） |
| 8 | PostHog Free | https://posthog.com/pricing | 每月重置：Analytics 1M events；Session replay 5K recordings；Feature flags 1M requests；Error tracking 100K exceptions；Surveys 1,500 responses；Sources 1M rows；Logs 10 GB 等 | 1 个项目；数据保留 1 年；社区支持；达免费上限后用量停止、超额事件被丢弃；团队成员不限 | 2026-12-31 | 否（官方明说 No credit card, not a trial） |
| 9 | Resend Free | https://resend.com/pricing | $0/月，3,000 emails/月；3 domains；3 inboxes；10,000 automation runs；30 天数据保留 | 100 emails/天硬上限；免费档无 pay-as-you-go 超额（超额为付费订阅功能）；官方称无免费试用、为 free-forever plan | 2026-12-31 | 未明 |
| 10 | Cloudinary Free | https://cloudinary.com/pricing | $0 Free forever；25 monthly credits；3 Users / 1 Account；1 credit = 1,000 transformations 或 1GB managed storage 或 1GB image bandwidth（共享同一额度池） | 额度池共享，变换/存储/带宽任一耗尽即受限；2GB video bandwidth/credit 为付费档专属；DAM 的 30 天 Trial 与此永久免费 API 档分开 | 2026-12-31 | 否（官方明说 No credit card required） |

## 备注

- 上表 URL 均逐字复制自 `browser.search` / `browser.open` 工具返回，未自行拼接或改写（MongoDB 与 Grafana 的 URL 带工具返回的查询参数，原样保留）。
- “未明”仅表示本次打开的官方定价/限额页未明说绑卡要求，不等于实际注册时一定需要或一定不需要绑卡。
- 免费额度与限制以核验日官方页为准，后续可能变更；正式采用前应再打开官方来源复核。
