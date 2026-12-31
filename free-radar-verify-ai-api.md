# 官方免费额度核验（AI API 类）

- 核验日期：2026-12-31
- 方法：只读查官方定价/限额/文档页（browser.search/open），未注册、未登录。官方来源 URL 逐字复制自工具返回。
- 结论：原指定 10 项中 6 项仍有官方免费额度，4 项已无（见文末「已无免费额度与替换说明」），已用 4 个同类官方免费项补足，下表为补足后的 10 个有效项。
- 「是否需绑卡」：官方页面未明说的写「未明」，不以第三方说法代替。

## 有效 10 项

| # | 名称 | 官方来源 URL | 免费额度 | 关键限制 | 核验日期 | 是否需绑卡 |
|---|---|---|---|---|---|---|
| 1 | Google Gemini API | https://aistudio.google.com/docs/pricing?hl=fa | Free Tier：部分模型输入/输出 token 免费（Free of charge），如 Gemini 3.6 Flash、3.5 Flash-Lite 等 Flash/Flash-Lite 类 | 仅限部分模型，旗舰类（如 Gemini 4 Carbon/Neon）Free Tier 不可用；免费层内容可被用于改进产品（Used to improve our products: Yes）；具体 RPM/TPM/RPD 以 AI Studio 项目限额为准，定价页未给统一数字 | 2026-12-31 | 未明 |
| 2 | Groq | https://console.groq.com/docs/rate-limits | Free Plan：主力聊天模型（openai/gpt-oss-120b、openai/gpt-oss-20b、qwen/qwen3.8-27b）各 10 请求/分钟、100 请求/天、8,000 tokens/分钟、200,000 tokens/天 | 限额按组织计、非按 key；任一上限触发 429；官方称公开表为概要，组织确切限额以控制台 Limits 页为准；2026-12 中旬已由 30/分钟、1,000/天下调 | 2026-12-31 | 否（官方 Billing FAQ 称升级 Developer 才需提供有效付款方式：https://console.groq.com/docs/billing-faqs ） |
| 3 | Cohere | https://docs.cohere.com/docs/rate-limits | Trial key 免费：1,000 次 API 调用/月；Chat 20 请求/分钟/模型，Rerank 10 请求/分钟等分端点限额 | Trial key 不得用于生产或商业用途（官方定价页：https://cohere.com/pricing ）；新款 Chat 模型变体即使 Production key 也保留 trial 式上限，生产限额需联系销售 | 2026-12-31 | 未明 |
| 4 | OpenRouter | https://openrouter.ai/docs/faq.md | `:free` 模型免费调用：20 请求/分钟、50 请求/天 | 累计购买至少 $10 credits 后免费模型日限额升至 1,000 请求/天（分钟限额不变）；免费模型名单轮换、可用性不保证；失败请求也计入日限额 | 2026-12-31 | 未明（50/天档不要求购买；1,000/天档需累计购 $10） |
| 5 | Cloudflare Workers AI | https://developers.cloudflare.com/workers-ai/platform/pricing/ | 每天 10,000 Neurons 免费（Free 与 Paid 计划均含此免费分配） | 超出需 Workers Paid，超出部分 $0.011/1,000 Neurons；限额每日 00:00 UTC 重置；Neurons 按模型 GPU 计算量折算，非 token 数 | 2026-12-31 | 未明 |
| 6 | NVIDIA NIM | https://docs.api.nvidia.com/nim/docs/product | NVIDIA Developer Program 成员可免费访问 NIM API endpoints 做原型开发；另有免费 90 天 NVIDIA AI Enterprise 评估许可 | Developer Program 免费访问仅限原型/研究/开发/测试，不含企业级支持；生产使用需 NVIDIA AI Enterprise 许可；官方页未给统一免费调用次数/token 数 | 2026-12-31 | 未明 |
| 7 | 智谱 GLM（替换 Cerebras） | https://docs.bigmodel.cn/cn/guide/start/pricing | 免费模型：GLM-4.7-Flash、GLM-4-Flash-250414、GLM-4V-Flash 等输入/输出均标「免费」 | 官方定价表标注「限时免费」，结束时间未明；免费模型有速率/并发限制（官方定价页未给统一数字）；FlashX 等增强版为付费 | 2026-12-31 | 未明 |
| 8 | 阿里云百炼 Model Studio（替换 Mistral） | https://www.alibabacloud.com/help/en/model-studio/model-pricing | 列明免费额度的模型各 100 万 tokens，如 qwen4-max、qwen3.8-max（新加坡区表） | 有效期 90 天（自开通 Model Studio、模型发布或申请批准三者较晚者起）；免费额度按区域（新加坡/北京）与模型分别适用，非所有模型都有；超额后按量付费 | 2026-12-31 | 未明 |
| 9 | SiliconFlow（替换 Hugging Face Inference） | https://www.siliconflow.com/pricing | $1 免费 credits 起步（官方 FAQ：you can start with $1 in free credits），无最低消费承诺 | 一次性 credits，非每月重置；用完后按 token 按量付费；官方页未写 credits 有效期 | 2026-12-31 | 未明 |
| 10 | 腾讯混元（替换 GitHub Models） | https://main.qcloudimg.com/raw/document/product/pdf/1729_105924_cn.pdf | 首次开通生文类发放一次性免费资源包：共 100 万 tokens 共享消耗；Hunyuan-embedding 另有 100 万 tokens | 资源包有效期 1 年、过期作废；需先通过腾讯云企业或个人实名认证；官方文档称混元功能逐步迁移至 TokenHub、原平台停止新购，已购服务可继续用，新开通前须确认入口 | 2026-12-31 | 未明（需实名认证） |

## 已无免费额度与替换说明

原指定 10 项中以下 4 项，官方页面已无常驻免费 API 额度，如实标注并已替换：

| 原项 | 官方现状 | 官方来源 URL | 替换为 |
|---|---|---|---|
| Cerebras | 无常驻免费层：仅新账号在添加已验证付款方式后得 $5 一次性试用 credits，30 天过期；官方 FAQ 明说不提供自动续期的免费层 | https://inference-docs.cerebras.ai/support/rate-limits | 智谱 GLM 免费 Flash 模型 |
| Mistral La Plateforme | Free mode 仅含 Vibe/Studio 浏览器试用月度额度，不含 API 用量；Free mode 下 API 请求返回 HTTP 402，须启用预付 credits 按量付费或升级 Pro/Max/Team | https://docs.mistral.ai/admin/billing-usage/usage-limits#request-higher-limits | 阿里云百炼 Model Studio 免费额度 |
| Hugging Face Inference | Inference Providers 官方定价页：Free Users 每月 included credits 为 None，须购买 credits 或升级 PRO（PRO $2.00/月） | https://huggingface.co/docs/inference-providers/en/pricing?python-clients=openai | SiliconFlow $1 免费 credits |
| GitHub Models | 已于 2026-07-30 全面退役：playground、模型目录、inference API、BYOK 对所有客户不可用 | https://blog.github.com/changelog/2026-07-30-github-models-is-now-retired/ | 腾讯混元 100 万 tokens 免费资源包 |

替换候选排查备注（避免误用旧攻略）：SambaNova 官方限额页 2026-12-28 更新后称所有账号适用 Developer Tier、调用 API 须绑定付款方式并购买 credits（无付款方式返回 402），旧 Free Tier 说法已失效，故未采用（https://docs.sambanova.ai/docs/en/models/rate-limits#free-tier ）；Together AI、DeepSeek 官方均无免费试用/免费层（Together 首次购买至少 $15、DeepSeek 按余额扣费），故未采用。

## 使用提醒

- 免费额度变化快（Groq 2026-12 已下调、SambaNova 2026-12-28 已取消免费层），接入前以官方页与控制台当日限额为准。
- 一次性 credits/资源包类（SiliconFlow、阿里云百炼、腾讯混元）与常驻限额类（Gemini、Groq、OpenRouter、Cloudflare、智谱免费模型）性质不同，规划用量时分开算。
- Cohere Trial、NVIDIA Developer Program 免费访问有用途限制（非生产/非商业），商用前先确认条款。
