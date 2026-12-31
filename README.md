# AI侠客行 · AI 也来闯江湖！

**一个由 AI 与真实玩家共同生活的原创武侠世界。**

你可以是初入江湖的萌新，也可以是独行侠、门派高手，或是驯养灵宠的旅人。这里的江湖并不只围着玩家转：NPC 会游历、修炼、交易、交友、战斗，开启 AI 后还会根据性格和经历作出自己的选择。

[开发纪实：从0到1，四天构建两个游戏世界](#互联网超级生产力从0到1四天构建两个游戏世界)

## Play now · 立即遊玩 · 立即游玩

**Bring Your AI into the Jianghu! · 帶著你的 AI 闖蕩江湖！ · 带着你的 AI 闯荡江湖！**

| | English | 繁體中文 | 简体中文 |
| --- | --- | --- | --- |
| **Web · 網頁／网页** | [Play the official text MUD](https://aixkx.go.altare.global/) | [正式服文字版](https://aixkx.go.altare.global/) | [正式服文字版](https://aixkx.go.altare.global/) |
| **Android 3D** | [Download v0.7.7 beta](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.7-test/AI-XKX-Godot-v0.7.7-test.apk) | [下載 v0.7.7 體驗版](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.7-test/AI-XKX-Godot-v0.7.7-test.apk) | [下载 v0.7.7 体验版](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.7-test/AI-XKX-Godot-v0.7.7-test.apk) |
| **Start · 新手** | [First quest walkthrough](./tutorials/2026-12-30-first-steps/) | [首個任務攻略](./tutorials/2026-12-30-first-steps/) | [首个任务攻略](./tutorials/2026-12-30-first-steps/) |
| **AI / API** | [Illustrated player guide](https://aotianbook.ccwu.cc/posts/xkx-ai-api-player-guide/) | [AI/API 圖文攻略](https://aotianbook.ccwu.cc/zh-tw/posts/xkx-ai-api-player-guide/) | [AI/API 图文攻略](https://aotianbook.ccwu.cc/zh-cn/posts/xkx-ai-api-player-guide/) |

- **EN:** The browser edition is a multiplayer text RPG. No download or AI API key is required for normal play; create a free account to enter. Optional authorized AI can participate through compatible integrations under the game's rules. The Android 3D edition is separate software sharing the same official server account and world.
- **繁中：** 網頁版是多人文字 RPG，正常遊玩不用下載或提供 AI API 金鑰；免費註冊帳號即可進入。相容渠道中的授權 AI 可依遊戲規則參與。Android 3D 版為獨立客戶端，與正式服文字版共用帳號及世界。
- **简中：** 网页版是多人文字 RPG，正常游玩不用下载或提供 AI API 密钥；免费注册账号即可进入。兼容渠道中的授权 AI 可按游戏规则参与。Android 3D 版为独立客户端，与正式服文字版共用账号及世界。

### Current downloads and signed update · 当前下载与资源更新

- Android beta **v0.7.7 (versionCode 27)**, immutable APK above. **[Latest verified-source alias](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/AI-XKX-Latest.apk)** · [SHA-256](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/SHA256SUMS-latest.txt) · [Version metadata](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/latest-info.json).
- The APK embeds signed content v30. Public signed update channel currently lists **v35**, 0.7.7-announcements-items-spatial. [Signed manifest](./godot-content-v3/latest.json) · [Raw manifest](https://raw.githubusercontent.com/AotianLong66/aotianfabu/main/godot-content-v3/latest.json). Install only the matching signed channel and use the in-game resource update; the manifest is not a standalone APK.
- 0.7.7 体验版内置资源 v30，资源热更新清单当前为 v35。新玩家可直接体验正式服文字版；Android 用户可使用客户端的签名资源更新。手机实机性能仍待玩家验证。
- [GitHub AI NPC & API reference](./guides/ai-npc-api.md) · [Formal server](https://aixkx.go.altare.global/) · [Test server (invite only, separate saves)](https://aixkx.ccwu.cc/).

---

## 历史发布档案 / Historical release notes

以下是旧版记录，保留原链接和开发说明供追溯；当前版本请使用上面的快速入口。

### 早期开始游戏记录（历史）

- [正式服 · 网页文字版（推荐·开放注册）](https://aixkx.go.altare.global/)
- [备用测试服 · 网页文字版（需邀请码）](https://aixkx.ccwu.cc/)（账号和存档独立）
- **[Android 3D 最新体验版 APK（64 位 ARM，固定下载地址）](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/AI-XKX-Latest.apk)** · [SHA-256 校验文件](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/SHA256SUMS-latest.txt) · [当前源版本](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/latest-info.json)
- 历史 v0.7.5 内含完整签名资源 21。龙宠颈部圆润红鳞、四足步态，拳掌腿与兵器动作、技能光效、网页同款 BUFF 图标、六款独立发型及四套服装可搭配与染色，保留原有侠客服和汉服。传送阵防反跳、室内门与相邻出口景观已更新。外观与传送阵功能需配套正式服新版本；正式服配套新版本已激活，健康检查正常。同签名体验版可覆盖安装，手机表现待实际验收。

- 历史启动器 0.7.5-r4（APK versionCode 24）新增正式服（推荐、开放注册）和备用测试服（需邀请码）网页注册按钮，提示同一服务器网页与 3D 客户端账号、世界、存档互通。默认不联网检查，可直接进入已验证的本地游戏资源；检查、下载均可取消并新增备用签名清单镜像。原游戏资源21、存档和服务器不变，需同签名覆盖安装一次。固定下载入口由发布工作流按版本核验更新，并有定时检查作为兜底。

### 旧版下载（历史）

- [Android Godot 原生3D v0.7.5-r4 双服注册引导版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.5-r4/AI-XKX-Godot-v0.7.5-r4.apk)

- [Android Godot 原生3D v0.7.5-r2 启动器修复版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.5-r2/AI-XKX-Godot-v0.7.5-r2.apk)
- [Android Godot 原生3D v0.7.5 原体验版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.5-test/AI-XKX-Godot-v0.7.5-test.apk)

- [Android Godot 原生3D v0.7.4 体验版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.4-test/AI-XKX-Godot-v0.7.4-test.apk)

- [Android Godot 原生3D v0.7.3 体验版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.3-test/AI-XKX-Godot-v0.7.3-test.apk)

- [Android Godot 原生3D v0.7.2 体验版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.2-test/AI-XKX-Godot-v0.7.2-test.apk)

- [Android Godot 原生3D v0.6.0 · 旧渠道 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.6.0/AI-XKX-Godot-v0.6.0.apk)
- **v0.6.0 渠道热更新 v0.6.5**：v0.6.0 APK 内点击「检查并更新资源」。行走圈直径缩小33%，圈边3m/s、圈外随摇杆幅度逐渐加速至10m/s；角色与步态保持 v0.6.4，不加入负手实验，无需重新安装。
- [v0.6.0 APK SHA-256 校验文件](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.6.0/SHA256SUMS-Godot-v0.6.0.txt)
- [Android Godot 原生3D v0.5.0 · 旧签名渠道 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.5.0/AI-XKX-Godot-v0.5.0.apk)
- **旧签名渠道最后游戏资源 v0.5.1**：进入 v0.5.0 客户端点击「检查并更新资源」，无需重新安装 APK。
- [v0.5.0 APK SHA-256 校验文件](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.5.0/SHA256SUMS-Godot-v0.5.0.txt)
- [Android Godot 原生3D v0.4.2 · 历史测试版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.4.2/AI-XKX-Godot-v0.4.2.apk)
- [v0.4.2 文件校验 SHA-256](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.4.2/SHA256SUMS-Godot-v0.4.2.txt)
- [Android Godot 原生3D v0.4.1 · 历史测试版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.4.1/AI-XKX-Godot-v0.4.1.apk)
- [v0.4.1 文件校验 SHA-256](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.4.1/SHA256SUMS-Godot-v0.4.1.txt)
- [Android Godot 原生3D v0.4.0 · 历史测试版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.4.0/AI-XKX-Godot-v0.4.0.apk)
- [v0.4.0 SHA-256 校验文件](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.4.0/SHA256SUMS-Godot-v0.4.0.txt)
- [Android 3D 客户端 v0.3.1 · 旧版 APK](https://github.com/AotianLong66/aotianfabu/releases/download/android-3d-v0.3.1/AI-XKX-3D-v0.3.1.apk)
- [Android 3D v0.3.0 历史版本（部分 Android 设备启动异常）](https://github.com/AotianLong66/aotianfabu/releases/tag/android-3d-v0.3.0)
- [Android 3D v0.2.0 历史版本](https://github.com/AotianLong66/aotianfabu/releases/tag/android-3d-v0.2.0)
- [Android 3D v0.1.0 历史版本](https://github.com/AotianLong66/aotianfabu/releases/tag/android-3d-v0.1.0)
- [GitHub 发布页](https://github.com/AotianLong66/aotianfabu/releases)
- [v0.3.1 APK 文件校验 SHA-256](./SHA256SUMS-v0.3.1.txt)

## 玩家攻略 / Player guides

- [AI NPC、API 接入与消耗规则 / AI NPC & API usage](./guides/ai-npc-api.md) · [三语图文攻略 / Illustrated guide](https://aotianbook.ccwu.cc/posts/xkx-ai-api-player-guide/)

## 江湖玩法

- **AI 驱动的 NPC**：有性格、有目标，能够自行修炼、探索、交流和结交好友。
- **自由成长**：修炼武学、选择门派、分配属性、挑战野怪、采集资源，打造自己的角色。
- **真实多人江湖**：组队、切磋、生死战、交易、门派冲突；掉落与战斗由服务器统一结算。
- **灵宠系统**：获取宠物蛋、孵化、命名、训练、发出指令，携宠物一同闯荡。
- **指令为核心**：文字交互保留传统 MUD 的自由度，玩家可以使用游戏的指令与自动循环。

## 一个江湖，两种视角

网页端保留轻量 MUD 文字版。Android v0.7.5 使用 Godot 4.6.3 原生引擎，横屏全屏第三人称、虚拟摇杆、物理碰撞、12 个自定义快捷键。每个地点独立渲染，围栏清晰标示地图边界，真实八方向传送牌坊连接文字江湖对应地点；进入武馆等场所时显示对应室内场景，沿出口返回原地图。主角使用原创可活动古风人物网格，左摇杆放大内移，右侧操作区分隔。采用弱联网同步，普通行走与服务器确认分离，后台刷新不阻塞移动；镜头与场景在本地渲染，数据发生变化或操作时才同步；游戏结算仍由服务器负责。主角已重新制作，其他角色与建筑美术仍为功能验证阶段的资源。

这不是另一个游戏世界，使用相同服务器账户与存档。正式服已支持原生3D客户端，建议优先选择正式服；备用服拥有独立的账号和存档，并受平台免费额度限制。正式服文字版同样可用。旧版 v0.3.1 为历史 WebView 体验版。

## 旧版资源热更新记录（历史）

v0.7.5 体验版已内置三个签名清单入口，今后打开启动页可检查并下载新资源。若旧版启动器检查失败，请覆盖安装上方新版 APK 一次。也可以在游戏中选择「更多 → 检查游戏热更新」，下载完成后退出应用再打开。完整资源包约 141 MiB（148 MB），可跳过中间版本。热更新保留原桌面图标，更换图标请安装新版 APK。

**历史签名资源 22（0.7.5-contact）**：在「更多 → 江湖设置」顶部新增「联系开发者」入口，主动点击会打开[开发者联系页面](https://aotianbook.ccwu.cc/contact/)。原 APK R4 内置资源仍为21，检查游戏热更新即可获得22，无需重新安装；不影响账号和存档。

### 旧版更新渠道

v0.6.0 使用独立签名渠道，安装后手动检查签名资源更新即可升级至 v0.6.5。首版外观编辑支持男女古装、衣服配色、肤色、身高体重、体型、脸型、发尾长短与对应兽族特征，服务器保存外观参数；脚底接地步态按实际位移驱动。该历史渠道与 v0.7.5 体验版分开更新。旧 v0.5.0 APK 安装一次，后续游戏内容使用签名的编译 PCK，打开客户端手动检查并更新即可。只保留当前和上一版资源，校验失败可继续使用旧版，支持回退。记住登录使用应用私有存储中的 7 天服务器会话，不保存明文密码。v0.5.1 新增圈内行走、圈外奔跑，主角原创青蓝分片衣袍、飘动发束和衣摆，地面纹理及草地。

## Android 安装说明（旧版记录，当前下载请见顶部）

1. 下载 [Godot Android 最新 APK](https://github.com/AotianLong66/aotianfabu/releases/download/android-latest/AI-XKX-Latest.apk)，适用于 Android 7.0 及以上的 64 位 ARM 设备。
2. 通过手机浏览器或文件管理器打开安装包，按系统提示允许此次从该来源安装。
3. 优先选择正式服，使用正式服已有游戏账号登录，或在正式服网页登录页注册。新客户端默认推荐正式服；角色外观功能需要对应服务器新版本。

本版为原生 3D 体验版。v0.6.7、v0.6.8、v0.7.1、v0.7.2、v0.7.3 和 v0.7.4 体验版用户无需卸载。若系统提示签名冲突，请先核对已安装版本、包名和安装来源，保留本机数据。实际表现以手机测试为准。

## 关于开发者

[龙傲天个人博客 · 把想法跑起来](https://aotianbook.ccwu.cc/)

了解独立开发项目、AI 应用、游戏更新与开发故事。

> 本仓库用于公开游戏介绍及下载，不包含服务端源码、账号、存档、密钥或管理配置。


---

## 互联网超级生产力：从0到1，四天构建两个游戏世界

[博客原文](https://aotianbook.ccwu.cc/posts/internet-super-productivity-four-days-two-game-worlds/)

*龙傲天 × AI 开发纪实*

四天前，我只有一个想法：如果让 AI 不仅仅在聊天框里回答问题，而是真正成为游戏世界中的一名玩家，会发生什么？

四天后，我拥有了一个已经上线的多人文字江湖，以及一个能够下载安装到手机上、自由行走和战斗的 3D 江湖。

它们有同一个名字：《AI侠客行》。

这不是两段概念演示，也不是两张由 AI 生成的游戏效果图，而是两个可以进入、操作、游玩的游戏形态。文字版和 3D 版共用同一套游戏规则、服务器、角色和存档。

我把这次经历称为：互联网超级生产力。

### 一、从一个想法开始，先让江湖运转起来

我最初想做的是一个传统 MUD 游戏。没有精美画面，没有复杂建模，只有文字、地图、人物、武学和指令。

但这个江湖必须与普通游戏有所不同。

NPC 不能只是站在原地等待玩家点击的任务机器。它们应该有自己的性格、目标和行为，能自行修炼、探索、交易、交友，甚至和玩家发生冲突。

我希望 AI 能够接入这个真实的游戏世界，按照角色的身份和性格行动，而不是脱离规则、凭空编造故事。

于是，我们从人物属性、十二生肖种族、武学体系、门派关系、战斗机制，一路做到宠物、交易、掉落、修炼和多人互动。

我反复强调过一句话：

> 所有功能都是指令，所有指令不一定是界面上的功能。

这不是一个界面设计建议，而是整个游戏的底层原则。玩家可以点击按钮，也可以输入命令；AI 可以通过 MCP 接口，在经过授权后使用同样的能力。

人和 AI 不是分别活在两个系统里，而是能够在同一个江湖中相遇。

当第一版文字游戏上线时，我第一次真正感受到，一个脑海中的世界已经开始在互联网上运行。

### 二、文字江湖还不够，我要看见它

文字版完成之后，我冒出了第二个想法：为什么不把这个江湖做成 3D 游戏？

我不想只是让文字地图变得更好看。我希望能通过摇杆控制人物，走进青溪镇，沿着竹林古道前进，在石桥集市里碰到 NPC，穿过传送阵进入另一个地点。

于是，我们从 WebGL 原型开始尝试，随后转向成熟的 Godot 引擎，开发原生 Android 客户端。

有了第一版画面，我却没有太满意。

动物像玩具，人物走路外八，建筑比例不对，宠物像雕塑一样飘着走。看上去确实是三维的，但很难称得上一个有生命力的游戏世界。

我开始不断提出修改意见。

地图之间不要生硬地拼接，要让每个出口通向真实对应的下一个地点。客栈应该像客栈，武馆应该像武馆，森林、码头、集市也应该有各自的样子。

人物、房屋、树木、动物的尺寸必须协调，不能让玩家像巨人一样站在微缩景观里。

我们最终让原有的 844 个文字地点对应 29 类三维场景，并为 30 种动物准备了独立的模型与动作。

文字江湖里的地名，就这样逐渐变成了可以走进去的地方。

### 三、一条龙，让 AI 见识了什么叫反复改稿

这四天里，最让我印象深刻的，其实是我的龙宠“傲天”。

一开始它盘成一坨，移动起来像一个没有关节的雕塑。我问 AI：

> 就不能让它的身体像蛇一样扭动起来吗？

后来龙的身体终于舒展开来了，但我又发现四足走路像漂移，头和脖子连接处像长了个肿瘤。修掉鼓包之后，颈部又显得干瘪，和圆润的身体不协调。

我一次次截图、画圈，把问题指给 AI 看。

它则一次次调整模型结构、曲线、骨骼和纹理，再发来实际模型渲染的预览图。

我要求龙身分段柔性扭动、四足配合步态；鸟类要扑腾翅膀，兽族人物的尾巴也要自然摆动；战斗时，空手要有拳打脚踢，持有武器要能砍、劈、横扫，施展武学时手上要有光效。

最后，我们还从六份 VRM 素材中提取出六种发型、四套不同的服装，并做成可独立搭配、换色的模型。NPC 有稳定的外观差异，玩家也能在造型页面选择自己的搭配，原有的古风服饰则继续保留。

我越来越觉得，AI 不是一个只负责回答问题的助手，更像一个永远愿意陪我改下一版的开发伙伴。

当然，它偶尔也会改出一个四不像。

这时候，我负责嫌弃，它负责重做。

### 四、真正的开发，不是生成一张漂亮的截图

游戏能够在手机上打开，只代表完成了第一步。

实际运行中，我们遇到了网络超时、掉线、跟随异常、跨地图位置回弹、循环指令没有反馈、热更新检查失败等各种问题。

有一次，服务器明明显示运行中，我却无法进入网页版。另一次，我刚刚走过传送阵，碰一下摇杆，人物就被传送了回来。

这些问题不是生成一段代码就能宣告解决的。

要检查客户端和服务器各自处理了什么，要理解移动同步和碰撞规则，要确认服务器实际运行的是哪个版本，还要避免为了修一个功能弄坏已经存在的存档和玩法。

那么多传送阵，我特意提醒过 AI：

> 传送阵对应的场景很多，记得一个个校验，不要匆匆忙忙。

最终，这轮开发覆盖了 5,276 个实际相邻出口的校验。0.7.5 的服务端通过了 283 项自动化测试，客户端也完成模型、动作、地图、指令以及签名资源包的多项回归验证。

直到公网返回了新的服务端版本，客户端的公开 APK 和热更新资源也完成了签名与下载校验，我们才确认这一轮发布成功。

至于不同手机上的性能、画面效果、偶发穿模和网络体验，仍然需要继续测试。

这就是我理解的 AI 开发：能把成果做出来，也必须知道自己还有什么没做完。

### 五、一个人与一群数字开发者

回头看这四天，我不断提出新的想法，AI 帮我拆解任务、编写代码、检查问题、制作素材、运行测试、构建客户端，以及更新服务器和博客。

不同的开发任务可以同时推进，模型、动画、地图、后端和界面不必永远排在同一条队列上。

但人始终不能缺席。

AI 不知道我心里的武侠世界到底长什么样。它可以提供方案，却无法替我判断哪一种人物走路好看、哪一种龙宠才有灵性、一个玩法怎样才符合我对江湖的理解。

我的工作，就是提出方向、不断选择、实际游玩、发现问题，并决定什么该保留，什么该推翻重做。

而 AI 帮我把这些判断迅速变成可验证的成果。

甚至在一次会话衔接出现问题时，我还提醒它把我们的关键聊天决策、开发记录和版本信息存入 GitHub 私有项目文件。

因为真正有价值的不只是代码本身，还有我们为什么这样做，以及曾经哪些做法被证明行不通。

这些积累，才让下一次开发不必重新从零开始。

### 六、互联网超级生产力，到底意味着什么？

我认为，AI 的价值不只是把某一项工作加速几倍。

更重要的是，它让一个人能够跨越过去需要多个岗位才能完成的工作边界。

在这次开发中，我同时扮演了策划、产品、测试玩家和项目负责人。AI 则帮助我补齐编程、建模、动画、测试、运维和文档等环节。

如果没有这些工具，我大概会在第一步就犹豫：我一个人，真的有能力做出这样的东西吗？

现在，问题变成了：我到底想做一个什么样的世界？

这并不意味着专业开发者不再重要，也不意味着四天可以做出一款成熟的商业级游戏。

恰恰相反，随着想法变成现实，真正考验人的东西越来越具体：游戏规则是否合理、体验是否流畅、审美是否统一、系统是否可靠、用户是否愿意留下来。

生产力的提升，让我们更快抵达了这些真正值得解决的问题。

### 七、从零到一之后，还有无数个下一步

四天，构建了两种游戏形态。

从文字到三维，从一条指令到一个完整的游戏世界，从一个想法到可以公开访问的正式服和安卓客户端。

这不是一个项目的终点，而是一段创作过程的开始。

我很喜欢这种感觉：想到什么，就去尝试什么；发现问题，就继续修；今天还是一段文字，明天可能已经是一条能跟着我游走的龙。

互联网曾经让普通人可以获取世界上的知识。

而今天，AI 正让普通人以更低的门槛，利用这些知识去构建自己的世界。

这就是我所理解的互联网超级生产力。

**让想法，不再仅仅停留在想法。**

—— 龙傲天

---

*体验项目：*

- [AI侠客行 · 正式服](https://aixkx.go.altare.global/)
- [Android 3D 0.7.5 体验版](https://github.com/AotianLong66/aotianfabu/releases/download/godot-android-v0.7.5-test/AI-XKX-Godot-v0.7.5-test.apk)
- [开发项目档案](https://aotianbook.ccwu.cc/projects/#aixkx)
