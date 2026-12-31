# 路线1 免费额度雷达 · 第一验收包（内部，未对外发布）

核验日期：2026-12-31。基准档：近零预算，只读核验，未注册、未登录、未花钱、未对外发布。

## 交付清单
- `../free-radar-verify-ai-api.md` — AI API 类 10 项（原10项中6项有效，4项已无免费额度并替换：Cerebras/Mistral/Hugging Face Inference/GitHub Models → 智谱GLM/阿里云百炼/SiliconFlow/腾讯混元）
- `../free-radar-verify-dev-hosting.md` — 开发/托管类 10 项（无替换）
- `../free-radar-verify-data-tools.md` — 数据/工具类 10 项（PlanetScale/Elastic Cloud 无免费档 → TiDB Cloud Starter/Meilisearch自托管）
- `providers.json` — 30 项结构化数据（名称/分类/额度/限制/官方来源URL/核验日期/绑卡）
- `probe.py` — 探针 v0：只读 GET 公开端点，不带凭证；`--dry-run` 校验配置，`--self-test` 本地自测
- `probe-result-2026-12-31.json` — 2026-12-31 实测：30 项中 29 项可达（200），Vercel Hobby 官方页本次超时（URLError，6s），不判定为失效，待复测
- `index.html` — 内部站骨架：简约抽屉（details 展开）、搜索、分类筛选，读 providers.json

## 自测结果（2026-12-31）
- providers.json：30 项，dry-run 校验通过（必填字段齐、URL 均 https）
- probe.py --self-test：pass（本地可达 200、不可达正确报错）
- probe.py 实测公开端点：29/30 可达，1 项超时见上
- index.html：本地 http 服务打开验证（见汇报）

## 关键风险提醒
- 免费额度变化快：Groq 2026-12 已下调、SambaNova 2026-12-28 取消免费层、GitHub Models 已退役。接入/宣传前必须复核官方页。
- 商用红线：Vercel Hobby 非商用、Cohere Trial 禁商业、NVIDIA 免费仅原型。
- 一次性 credits（SiliconFlow/百炼/混元）与常驻限额分开算，不可混为月额度。
- Grafana 官方免费页未列具体数值，未采用第三方转引数字。

## 下一步（等先生点头才做）
对外发布、注册账号、绑定收款、定价均未做。下一步候选：选首发形态（清单页/周刊/告警订阅）与发布渠道，报先生点头。
