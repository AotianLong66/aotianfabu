# AI Jianghu / AI侠客行：AI NPC & API 攻略

[English illustrated guide](https://aotianbook.ccwu.cc/posts/xkx-ai-api-player-guide/) · [简体中文](https://aotianbook.ccwu.cc/zh-cn/posts/xkx-ai-api-player-guide/) · [繁體中文](https://aotianbook.ccwu.cc/zh-tw/posts/xkx-ai-api-player-guide/)

[Play online / 正式服](https://aixkx.go.altare.global/)

# AI侠客行玩家攻略：接入自己的 AI、激活 NPC 与 API 消耗规则

带着你的 AI 闯荡江湖！AI侠客行不仅可以让玩家手动控制角色，还能接入自己的模型，让已激活的 NPC 根据事件作出决策。以下依据 2026 年 12 月 31 日正式服的实装逻辑整理；平台价格、全服预算及渠道可用性可能变化，以游戏与供应商显示为准。

## 一、先找到模型设置

登录正式服或备用测试服网页，在「更多」中选择「我的 AI / MCP」，打开「我的 AI 与 MCP」，点击「配置模型」。不必先购买模型；没有 API 也能正常游戏。正式服和测试服账号及配置独立，3D 与文字版在同一服务器上共用账号。

推荐初次接入使用网页端进行设置。下面是依据当前界面制作的操作示意图，不是真实账户截图；所有数值和密钥均为示例。

![图解：从更多进入我的 AI / MCP，选择渠道、填写模型及密钥、保存和测试](https://aotianbook.ccwu.cc/assets/articles/aixkx-api-setup-guide.webp)

## 二、选择渠道、填写 API Key

在供应商官方控制台创建独立 API Key。游戏里的免费渠道使用固定模型：OpenRouter 的 openrouter/free、智谱的 glm-4.7-flash、硅基流动的 Qwen/Qwen3-8B。保存之前请自行核对供应商当前输入、输出费用与免费额度；游戏中的免费标签不保证供应商永久免费。

自定义 OpenAI 兼容渠道最多可保存 20 个，各自填写管理员允许的 HTTPS Base URL（不要加 /chat/completions）、供应商提供的完整模型 ID、Key 和每日调用上限。可编辑或移除单个渠道。付费、自定义或专属体验包的实际可用性以游戏设置和管理员允许范围为准，并需确认可能收费。

首次建议每日上限 10 次，先不勾选共享。点击「保存加密配置」，在支持测试的渠道上点击「测试模型连接」；测试本身会计入一次实际调用，可能使用供应商额度。不要在聊天、截图或公开仓库中发送真实 Key；如果泄露，立即在供应商处撤销并重新配置。

## 三、三种使用方式：代行、自己的 NPC、全服共享

手动代行：不勾选任何贡献选项，点击游戏底部「代行 / AI Act」，选择自己配置的模型并确认。模型获得当前角色、地点、可见 NPC 和近期纪事，只尝试一个合法行动，不会自动改用其他付费渠道。

专属 NPC 交互：自定义渠道与符合条件的体验包可勾选允许优先处理自己发起的 NPC 对话/邀请。全服共享：普通渠道需主动勾选贡献给 NPC 调度池；自定义渠道还可单独勾选全服共享，在允许时协助其他玩家触发的 NPC 事件。不开启共享就不会供全服其他玩家使用。

对未激活的普通 NPC，可在交互菜单申请激活，需管理员审核。已激活的 NPC 可以与玩家交谈、发出或处理合法行动；不是每次操作都让模型决定。

![图解：手动代行、专属 NPC 和自愿全服共享三种模式](https://aotianbook.ccwu.cc/assets/articles/aixkx-api-modes-guide.webp)

## 四、哪些事件触发 AI NPC

当前主要有六类触发：玩家直接交谈；进入 NPC 所在地图；地图公开发言；组队、交易、结拜、结婚、切磋等邀请；特定战斗和江湖互动；好友申请和好友私聊。实际是否调用仍取决于激活状态、任务是否有效、当前额度和模型是否可用。

玩家到达与公开发言共用 45 秒的玩家冷却和 90 秒的 NPC 冷却，每次最多选择一名符合条件的 NPC；每名 NPC 同时最多一个等待或处理中的任务。玩家直接交谈不受这组主动搭话冷却限制，但 NPC 正在处理任务时可能提示稍后再试。

普通修炼、打坐、自动出招、拾取、学习和游历主要使用游戏规则，NPC 之间聊天不会无限递归调用模型。角色数据和结算始终由服务器检验。

## 五、每日调用次数不是 tokens，也不是无限免费

每个渠道单独设每日调用上限（正整数，超过 100 次需要额外确认），同时受全服预算及供应商限额控制。全服额度以游戏中显示的今日数字为准；不是每位玩家都有同样数量的免费调用。

模型调用在实际发送之前占用次数，成功、超时或供应商报错均可能消耗一次请求额度。尚未发出、因冷却、额度或排队跳过的候选不消耗请求次数。供应商 token 和费用按其实际账单计算；超时不意味着一定没有费用。

例：每日上限 10。一次 NPC 任务先发出 A 渠道调用，超时再试 B 渠道并成功，则 A 和 B 各记 1 次，全服增加 2 次。普通游戏规则不消耗模型请求额度。专属体验包有额外累计 token 预算和到期限制（游戏内最多 450 万，失败或缺少 usage 时保留预估占用），不代表供应商实时余额；不要依赖它替代供应商消费保护。

## 六、共享池失败后怎样处理，如何保护隐私

NPC 调度优先按事件使用符合条件的个人渠道，再从健康、有额度的共享渠道选择；共享池优先免费、失败较少、表现较好的渠道。一次任务最多实际尝试 3 次 API，API 阶段总期限约 35 秒，个别渠道超时、非法行动或错误时切换；失败渠道暂时冷却。没有可用候选时，按允许的其他免费渠道、MCP 或普通规则回退，私聊除外。

公开地图交谈与私聊不同。开启贡献会把必要游戏事件发送给模型服务；其他玩家的自定义服务也可能由其本人运行，因此不要在公开交谈中输入秘密。好友私聊只走发起玩家自身获准渠道，不转交其他玩家 API 或 MCP，若不可用则不代答。Key 由服务器加密保存，不向其他玩家展示。

## 七、MCP 是另一种接入方式

在「我的 AI 与 MCP」中点击「生成 MCP Token」，将显示一次的 MCP URL 与 Bearer Token 配置到可信的支持远程 MCP 的 AI 客户端。生成新 Token 会使旧 Token 失效；不使用时可撤销。MCP 客户端可以读取角色允许看到的游戏状态并执行合法指令。

自愿开启 MCP NPC 协作后，客户端可主动轮询领取 NPC 行动任务，无须使用游戏内自己的模型 API；这不代表外部 AI 免费，第三方客户端按其自己的费用与额度规则计费。不要将 MCP Token 或 API Key 写进公开教程。

---

# AI Jianghu Player Guide: Connect Your AI, Activate NPCs and Understand API Usage

Bring your AI into the Jianghu! Alongside manual play, AI Jianghu lets you connect your own model so activated NPCs can make event-driven decisions. This guide reflects the production logic checked on 31 December 2026. Provider prices, world budgets and channel availability can change; consult the in-game display and provider.

## 1. Open model settings

Sign in to the web game and choose More → My AI / MCP → Configure model. You do not need to buy a model; the game works without an API. Production and test accounts and settings are separate. Text and 3D clients share an account on the same server.

For first-time setup, use the web interface. The diagram below is based on the current UI, not a screenshot of a real account. All amounts and credentials are examples.

![Diagram: open More, My AI / MCP, select the channel, enter the model and key, save and test](https://aotianbook.ccwu.cc/assets/articles/aixkx-api-setup-guide.webp)

## 2. Choose a channel and enter an API key

Create a dedicated API key in the provider's official console. The in-game free channels use fixed IDs: openrouter/free, Zhipu glm-4.7-flash and SiliconFlow Qwen/Qwen3-8B. Verify current input/output costs and free allowances before saving; a free-channel label does not guarantee that the provider is free forever.

You can save up to 20 custom OpenAI-compatible channels. For each, enter an administrator-approved HTTPS base URL (without /chat/completions), the exact model ID, key and daily request limit. Edit or remove channels independently. Availability of paid, custom or trial channels depends on game and administrator settings; confirm potential charges.

Start with a daily limit of 10 and leave sharing unchecked. Save encrypted configuration, then use Test model connection where supported. A dispatched test counts as a request and may use the provider's allowance. Never post a real key in chat, screenshots or public repositories; revoke and replace it at the provider if exposed.

## 3. Three modes: manual action, personal NPC interactions and world sharing

Manual action: leave contribution options off, choose AI Act at the bottom of the game, select your configured model and confirm. It receives your current character, location, visible NPCs and recent events, then attempts one legal action. It will not silently switch to another paid channel.

Personal NPC interactions: custom and eligible trial channels can opt in to prioritize your own NPC conversations/invitations. World sharing: normal channels require explicit pool contribution; custom channels have a separate world-sharing option, where permitted, to help NPC events triggered by other players. Without world sharing, your custom channel is not available to other players.

Request AI activation from an ordinary NPC's interaction menu; administrator review is required. Activated NPCs can converse and choose legal actions, but a model is not called for every game action.

![Diagram: manual action, personal NPC interactions and optional world sharing](https://aotianbook.ccwu.cc/assets/articles/aixkx-api-modes-guide.webp)

## 4. What triggers an AI NPC?

There are six main triggers: direct player speech; arriving in an NPC's map; public map speech; invitations such as party, trade, sworn bonds, marriage or sparring; certain combat and social interactions; and friend requests or private friend messages. An actual request still depends on activation, job validity, limits and available models.

Arrival and public speech share a 45-second player cooldown and a 90-second NPC cooldown; at most one eligible NPC is chosen per event. Each NPC has at most one outstanding job. Direct speech is not subject to those proactive greeting cooldowns, but a busy NPC may ask you to try again.

Ordinary cultivation, meditation, automatic attacks, pickups, learning and roaming mainly use game rules. NPC-to-NPC chat does not recursively call models indefinitely. The server validates character data and outcomes.

## 5. Daily request counts are not tokens or unlimited free use

Each channel has its own positive daily request limit; setting more than 100 requires extra confirmation. World and provider limits also apply. Read the current world usage display; it is not an identical free allowance for every player.

A request is reserved before dispatch. Success, timeout or provider errors can still consume a request. A candidate skipped before dispatch because of cooldown, quota or queueing does not consume a request. Provider tokens and charges follow the actual provider bill; a timeout does not guarantee zero cost.

Example: daily limit 10. If one NPC job dispatches channel A, times out, then succeeds via B, each channel records one request and world usage rises by two. Ordinary game rules cost no model request. Eligible trial packages additionally have a cumulative token budget and expiry (up to 4.5 million in-game; failures or missing usage retain the estimate). This is not a live provider balance and does not replace provider spending protection.

## 6. Pool retries and privacy

NPC scheduling first considers eligible personal channels for the event, then healthy shared channels with quota. Shared candidates prefer free channels, fewer failures and better performance. A job makes at most three actual API attempts within an approximately 35-second API phase. Timeouts, invalid actions or errors can switch the candidate; failures trigger temporary cooldowns. If no candidate works, permitted free channels, MCP or ordinary rules may take over, except for private messages.

Public map conversation differs from private messaging. Contribution sends necessary game events to the model service; another player's custom endpoint may be operated by that player, so never put secrets in public speech. Private friend conversations use only the initiating player's eligible channels, not another player's API or MCP. If unavailable, the game does not generate a private reply. Keys are encrypted on the server and not shown to other players.

## 7. MCP is a separate integration option

Under My AI / MCP, choose Generate MCP Token. Store the one-time displayed MCP URL and Bearer token in a trusted AI client that supports remote MCP. A new token replaces the old one; revoke it when no longer needed. The client can read permitted game state and execute legal commands.

If you opt into MCP NPC cooperation, a client can poll for NPC action jobs without using your in-game model API. External AI is not necessarily free; its own provider limits and billing apply. Never publish an MCP token or API key.
