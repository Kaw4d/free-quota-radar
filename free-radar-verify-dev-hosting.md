# 官方免费额度核验（开发/托管类，10项）

- 核验日期：2026-12-31
- 方法：只读查官方定价/限额/文档页，未注册、未登录。官方来源URL逐字复制自工具返回。
- 结论：10项均仍有免费档，无需替换。注意多项免费档有商用、休眠、暂停或硬上限限制，不能直接等同生产可用。
- 绑卡口径：官方页明说不需要才写“否”；官方页未明说写“未明”；带 * 为官方页对“未添加付款方式/超额后处理”的明文，可推出免费额度内不以绑卡为前提，但官方未用“无需绑卡”原话。

| 名称 | 官方来源URL | 免费额度 | 关键限制 | 核验日期 | 是否需绑卡 |
|---|---|---|---|---|---|
| Vercel（Hobby） | https://vercel.com/docs/plans/hobby ；条款 https://vercel.com/legal/terms | $0/月：Fast Data Transfer 100 GB/月、Fast Origin Transfer 10 GB/月、CDN Requests 1,000,000/月、Function Invocations 1,000,000/月、Active CPU 4 CPU-hrs/月、Provisioned Memory 360 GB-hrs/月、Image Transformations 5,000/月、Web Analytics 50,000 events/月；200个项目、100次部署/天、每项目50个域名 | 条款第4条：Hobby仅限个人或非商用（personal or non-commercial use），商用须升级；无账单周期、不能购买额外用量，超限后多数功能须等30天才能再用（Web Analytics为7天）；函数最长300s | 2026-12-31 | 未明 |
| Netlify（Free，credit-based） | https://www.netlify.com/pricing/ ；积分规则 https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/how-credits-work/ | $0 forever：300 credits/月（一个积分池覆盖生产部署、计算、带宽、Web请求、表单提交）；Deploy Previews/branch deploys 0 credits；表单提交免费；1个并发构建、限1名免费成员 | 硬上限、不能买额外积分/自动充值：积分耗尽后全部Web项目暂停，访客看到Site not available；扣费率：生产部署15 credits/次、带宽20 credits/GB（即300全花带宽约15 GB）、Web请求2 credits/10,000次、Compute 10 credits/GB-hour（Netlify Server 3 credits/GB-hour）、AI inference 180 credits/$1；月积分重置、一般不结转。注：旧的100 GB带宽/300构建分钟为Legacy口径，新账户按积分制 | 2026-12-31 | 未明 |
| Cloudflare Pages / Workers（Free） | https://developers.cloudflare.com/workers/platform/pricing/ ；Pages限额 https://developers.cloudflare.com/pages/platform/limits | Workers Free：100,000 requests/天、每次调用10 ms CPU time、静态资源请求免费且不限量、无egress/带宽额外收费；Pages Free：500 builds/月、1个并发构建、每项目100个自定义域名、每站20,000个文件、单文件上限25 MiB、100个Pages项目/账户；附带Workers KV免费：读100,000/天、写/删/List各1,000/天、存储1 GB | Pages Functions请求计入Workers配额与CPU限额（动态代码才吃100,000/天，纯静态不限量）；10 ms CPU/次是主要天花板；构建20分钟超时；部署保留30天（最近100个+当前生产部署常保留）；新账户首48小时新建Pages项目数受限 | 2026-12-31 | 未明 |
| Supabase（Free） | https://supabase.com/pricing ；额度明细见官方 https://supabase.com/llms-full.txt （定价页抓取仅返回FAQ，数字以官方llms-full.txt的Pricing节为准） | $0/月：2个active projects、每项目500 MB数据库（Shared CPU、500 MB RAM）、50,000 monthly active users、5 GB egress、5 GB cached egress、1 GB file storage、Unlimited API requests、Community support | 免费项目闲置1周后暂停（paused after 1 week of inactivity）；无自动备份（Automatic backups: Not included）；暂停项目不计入2个上限、可有多个暂停项目 | 2026-12-31 | 未明 |
| Neon（Free） | https://neon.com/pricing | $0、无时间限制：最多100个projects，每项目100 CU-hours/月数据库计算、1 GB Postgres存储（全账户合计上限20 GB）、5 GB network transfer/项目/月、10 branches/项目 | 超100 CU-hours或5 GB传输后该项目compute暂停至下一账期（其他项目不受影响、不删数据）；超1 GB/项目或20 GB总存储后增存储操作失败；闲置5分钟scale to zero、下次查询唤醒（官方明说不因闲置暂停项目）；Free上AI Gateway需绑卡+预付credits（计划仍为Free） | 2026-12-31 | 否（官方明说 no credit card required；AI Gateway除外，见关键限制） |
| Turso（Free） | https://turso.tech/pricing | $0/month：100 databases、5GB storage、500 Million rows read/月、10 Million rows written/月、3GB syncs/月、Point-In-Time Restore 1 day、Community support | 超限须升级付费计划；任一指标（存储/读行/写行/syncs）超限即全部数据库被阻断，即使其他指标未超；rows read/write按触及行数计（含索引扫描/更新），无索引全表扫描会快速吃额度；Free期删除的数据库不保证可恢复 | 2026-12-31 | 否（官方明说 Start free, no credit card required） |
| Upstash Redis（Free） | https://upstash.com/pricing/redis | $0：1 Free DB、250 MB data size、500K commands/月、10 GB monthly bandwidth | 免费账户限1个database；输入信用卡即升级为pay-as-you-go（免费额度不再适用、按量计费）；官方另提供免注册临时库（no signup, credit card, or API key），3天后删除、须claim到账户才保留并按本页计价 | 2026-12-31 | 否（免费档/临时库官方明说无需信用卡；绑卡即升级PAYG） |
| Render（Free instances） | https://render.com/docs/free | 免费Web services、静态站、Render Postgres、Render Key Value；每workspace 750 Free instance hours/自然月；Free Postgres 1 GB、每workspace限1个active；Free Key Value每workspace限1个active | 官方明说Free instances不要用于生产；Web service 15分钟无入站流量即spin down、下次请求唤醒约1分钟、本地文件系统变更丢失、不能挂persistent disk；750小时耗尽后全部Free web services暂停至下月；Free Postgres创建30天后过期、14天宽限后删除、无备份；Free Key Value仅内存、重启丢数据；带宽/构建pipeline分钟计入workspace月包含量，超限且未添加付款方式则暂停Free服务/禁用新构建至月底 | 2026-12-31 | 否*（官方文档明说未添加付款方式时超限改为暂停而非扣费；未用“无需绑卡”原话） |
| Deno Deploy（Free） | https://deno.com/deploy/pricing ；绑卡验证见 https://docs.deno.com/deploy/changelog/ | $0/month（个人与较小项目）：1M requests/月、20GiB egress bandwidth/月、Active CPU 10 hr/月、Memory time 150 GiB-hr/月、10 apps、5 custom domains、Revision storage 10 GiB、KV storage 1 GiB、KV read 1,000,000 units/月、KV write 500,000 units/月、3 team members、日志保留1天 | 无wildcard subdomains、无Reliability SLA、无Email support；超requests/bandwidth/CPU/memory后应用暂停至下一账期；关键：官方changelog明说组织在绑信用卡验证前只能用受限的Free plan limits（restricted Free plan limits until they verify their organization by linking a credit card），受限额度具体数值该页未明 | 2026-12-31 | 需绑卡解锁完整额度（未绑卡为受限额度，数值未明） |
| GitHub Actions（GitHub Free） | https://docs.github.com/en/billing/concepts/product-billing/github-actions ；runner规格 https://docs.github.com/en/actions/reference/runners/github-hosted-runners | 公共仓库：standard GitHub-hosted runners免费且不限量（free and unlimited on public repositories）；私有仓库：GitHub Free每月included compute usage $12 USD（官方已改为金额制、非固定分钟数；按标准Linux 2-core $0.006/分钟推算约2,000分钟，此为推算非官方分钟承诺）、artifact storage 500 MB（与GitHub Packages共享）、cache storage 10 GB/仓库 | 私有仓用量从included compute usage扣、超额计费，计费归仓库所有者；larger runners公共仓也收费、且仅Team/Enterprise Cloud可用并需有效付款方式；无有效付款方式时included用量耗尽后usage被阻断；分钟按整分钟向上取整、Windows/macOS单价更高（$0.010/$0.062每分钟）会更快吃完$12 | 2026-12-31 | 否*（官方明说无有效付款方式时超额后阻断；larger runners需付款方式） |

## 替换说明

无替换：Vercel、Netlify、Cloudflare Pages/Workers、Supabase、Neon、Turso、Upstash、Render、Deno Deploy、GitHub Actions在2026-12-31官方页均仍有免费档。

## 使用提醒（基于上表限制）

- 商用红线最硬：Vercel Hobby（非商用条款）。
- 绑卡门槛：Deno Deploy完整免费额度需绑卡验证；Neon/Turso/Upstash官方明说免费不需要卡。
- 暂停/休眠型：Supabase闲置1周暂停、Render 15分钟spin down+750小时/月、Netlify积分耗尽全站暂停、Neon超CU-hours/传输暂停compute。
- 纯静态最宽松：Cloudflare Pages静态资源不限量，但动态Functions受100,000/天+10 ms CPU限制。
- GitHub Actions公共仓标准runner不限量；私有仓已是$12/月included compute金额制，不要再按旧“2,000分钟”对外承诺（仅为Linux单价推算）。
