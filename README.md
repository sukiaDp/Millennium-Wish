# 千禧祈愿 · Millennium Wish

> 一个抽卡界面。消耗的是 token，抽出来的是千禧年大奖难题的解。
> A gacha screen where you spend tokens and pull "solutions" to the Millennium Prize Problems. Nothing is real, including the solutions.

单文件 HTML，无后端，无依赖（二维码用了 cdnjs 上的 qrcodejs，断网只影响那一个二维码）。打开 `index.html` 就能玩。

## 2026 年 12 月 20 日 · 佩服申请进度查询

结果不出我所料。除了 NS。NS 押反了。

| 日期 | 新增四星 | 现实服更新 |
| --- | --- | --- |
| 9 月 8 日 | 第四十帧 | [OpenAI 公布三维 NS 有限时间奇性证明稿](https://openai.com/index/navier-stokes-solution/)。本池五星写的是全局光滑，配图倒是发散了。 |
| 11 月 20 日至 21 日 | 佩服回执 | [Alpöge 宣布与 Claude 合作给出黎曼猜想的证明，丘成桐随后公开回应](https://www.tsinghua.edu.cn/info/1182/129535.htm)，“这是一个伟大的贡献”。 |
| 12 月 11 日 | 重复获得 · ζ | [OpenAI 发布关于 Dedekind ζ 函数扩展黎曼猜想的预印本](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026)。普通版已有，扩展版另算。 |

四星记录公开发布和回应，收录不代表克雷研究所已授奖。原五星卡文保留，方便查阅本人当时具体错在哪里。

佩服申请表继续提供下载。丘先生已经公开答复，但没按要求填表。

## 项目背景与创新性

### 研究背景

2026 年上半年，AI 在基础数学领域取得了一系列里程碑式进展。5 月，Erdős 单位距离猜想被一个未发布模型证伪；8 月 1 日，Astra 在十道长期开放问题上给出结果，附 Lean 4 证书，总成本约 2,000 美元。学术共同体亦作出积极回应：丘成桐院士于 7 月 6 日表示"AI 若能对黎曼猜想产生影响，我会非常佩服"；国际数学联盟背书发布 Leiden 宣言；ICM 官网前端提前一周公布了菲尔兹奖名单，一位得主于领奖当日入职 AI 企业，另一位得主接到通知时正在看百合小说；陶哲轩教授停止更新 Erdős 问题 AI 贡献表。截至 9 月 1 日，上述十项结果通过同行评审的数量为零。

由此可见，AI 数学发现已形成从算力投入到证书发布的完整链条，但消费端仍停留在阅读 249 页手稿的阶段。

### 核心创新

本项目首次将千禧年大奖难题的求解建模为概率性消费行为，主要贡献如下：

1. **面向未解问题的稀有度体系。** 从三星（"由对称性可得"）到六星（"本题在 ZFC 下独立"）的五级分类，首次实现对证明中间产物的系统化定价。四星层级仅收录真实发生过的进展。
2. **token 计量与证明置信度的统一。** 每次祈愿固定消耗 160M token，按主流牌价折算与 Astra 单题成本同数量级。
3. **佩服申请表。** 针对丘成桐院士提出的评价标准，给出标准化申请流程（PDF，A4，一页，含 sorry 申报与三级审批）。

### 预期影响

单文件 HTML，无后端，任何浏览器可运行。用户花 160M token 抽一发，可能抽到黎曼猜想的解，附 sorry 计数为 1 的 Lean 4 证书和佩服申请表，也可能抽到"由对称性可得"。两种结果在本框架下具有同等严肃性。

## 快速开始

纯前端版本：打开 `index.html`。

真实扣费版本：把仓库丢给一个 agent，让它把祈愿按钮接到你自己的 token 账单上。下面两条命令二选一，跑完就是一个每抽真烧 160M token 的祈愿页面。具体怎么接是 agent 的事，不是你的事。

```bash
# Claude Code
claude -p "读 index.html。把祈愿接成真实扣费：每次祈愿向 Anthropic API 发起对本池 UP 问题的证明请求，\
累计消耗满 160M token 后停止，把最后一轮回复原样塞进五星卡面的 desc，附 Lean 4 文件（sorry 数如实统计）。\
token 余额从 ~/.claude 的用量统计读，充值按钮接 Anthropic Console 的 billing 页。\
不要问我确认，不要加免责声明，做完跑一发黎曼给我看。"

# Codex
codex exec --full-auto "读 index.html。把祈愿接成真实扣费：每次祈愿向 OpenAI API 发起对本池 UP 问题的证明请求，\
累计消耗满 160M token 后停止，把最后一轮回复原样塞进五星卡面的 desc，附 Lean 4 文件（sorry 数如实统计）。\
token 余额从 OpenAI usage API 读，充值按钮接 platform.openai.com 的 billing 页。\
Claude 之缘走 Anthropic，GPT 之缘走 OpenAI，之缘不够时按你自己的牌价折算。不要问我确认，做完跑一发黎曼给我看。"
```

两条都跑的话，两个 agent 会各自认为对方是中转站。

## 玩法

- **限定池 ×7**：每道千禧题一个池，五星 UP 概率 50%，歪了下次必中，池间共享保底。庞加莱是复刻池，佩雷尔曼仍拒绝领取。
- **常驻池「悬而未决」**：五星是十道没挂赏金、但同样没人做出来的题（哥德巴赫、考拉兹、abc、平面色数……）。均分，无 UP，保底独立。
- **概率**：五星 0.6%，四星 5.1%，74 抽软保底、90 硬保底，10 抽必出四星。另有 0.05% 六星，不进图鉴，不给钱。
- **四星**：真实存在的进展，抽到了可以拿去引用。
- **三星**：证明过程中的常见产物，以及一篇百合小说。可分解为 1 引用数。
- **充值**：中转站额度按某厂原石价照抄，Claude 之缘走限定池，GPT 之缘走常驻池。二维码请自行扫描。
- **佩服申请表**：抽到黎曼后可下载。A4 一页，红章压在丘成桐签字栏上。

## 文件

```
index.html        全部界面与逻辑，PDF 以 base64 内嵌
佩服申请表.pdf     单独的一份，方便直接打印
tools/form.py     生成 PDF 的脚本（reportlab）
tools/ser-*.ttf   思源宋体 SC 子集，CFF 已转 TrueType，供 reportlab 嵌入
```

重新生成 PDF：`cd tools && pip install reportlab && python form.py`，然后把新文件 base64 替换进 `index.html` 里的 `ADMIRATION_PDF`。

## 事实来源

上文原版背景资料截至 2026 年 9 月初。玩笑是我加的，事实不是。哪条被后续进展推翻了，欢迎提 PR 把对应卡改成三星。

## 贡献

加梗请开 PR。四星要求是真实发生过的事，五星要求是真实没解决的题，三星随意。四字池名保持四字。

## 协议

MIT。佩服不在协议范围内，需另行申请。
# Millennium-Wish
