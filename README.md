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

## 定价合理性与外部验证

9 月定价的时候，有人可能会问，凭什么一抽收 160M token？

当时我答不上来。11 月，SemiAnalysis 帮我把计算过程补上了。

### 一、现实服抽了多少发

按 [SemiAnalysis 的估算串](https://x.com/SemiAnalysis_/status/2124006828610666889)（[产物抽样与计价](https://zeronoise.ai/posts/anthropic-mathematician-claims-claude-assisted-riemann-proof-thinking-machines-open-sources-a-laptop-sized-looped-model-mqi7734xoa8m5j6z/activity?doc=11202919&spans=1899695%2C1899793) · [试错开销外推](https://zeronoise.ai/posts/anthropic-mathematician-claims-claude-assisted-riemann-proof-thinking-machines-open-sources-a-laptop-sized-looped-model-mqi7734xoa8m5j6z/activity?doc=11202925&spans=1899696)），先数 Claude 和 Alpöge 交卷时写了多少字。

| 交卷材料 | 估算办法 | 折合 token |
| --- | --- | ---: |
| 未公开的书稿 | 按 25 万页算，每页套用作者以往论文 TeX 源码的平均值 1,946 | 486.5M |
| Lean 证明 | 约 1,740 万行，抽样 1.5%，平均每行 35 | 609M |
| 合计 | 暂不计草稿、废稿及“你的质疑非常有道理” | **约 1.1B** |

光把答案誊到答题卡上就要 **6.85 抽**。

草稿怎么算？SemiAnalysis 找了 [8 月那次黎曼零点研究](https://www.anthropic.com/research/riemann-zeta)做参照。那次用了约 31M token，留下的证明材料约 3.3M。假设这次比例相同，拿 11 月的成品倒推：

```text
成品占比     ≈ 3.3M / 31M             ≈ 10.65%
估计生成量   ≈ 1.1B × 31 / 3.3        ≈ 10.33B
折合祈愿     ≈ 10.33B / 160M          ≈ 64.6 抽
```

按当时 Fable 5.2 每百万输出 token 40 美元算，成品约 4.4 万美元。SemiAnalysis 再按其他任务的输入输出结构估到 12.5 万美元，加上上述试错倍数约 **117 万美元**。Anthropic 没公布这次的实际账单。

克雷悬赏一百万美元。建议下次先接悬赏，再等首充双倍。

### 二、本服抽了多少发

照 [index.html](./index.html) 里的 `drawOne()` 算。从零垫抽开始，前 73 抽每抽出金率 0.6%，第 74 抽起每抽加 6 个百分点，第 90 抽必出金。只要还没出金，就得再付一抽的钱。

```python
survival, pulls = 1.0, 0.0
for n in range(1, 91):
    pulls += survival
    p = min(1.0, 0.006 + 0.06 * max(0, n - 73))
    survival *= 1 - p

five = pulls / (1 - 0.0005)  # 出金后有 0.05% 变成六星，保底已清零
print(pulls, five, five * 160 / 1000)
```

| 从零开始 | 平均抽数 | 平均消耗 |
| --- | ---: | ---: |
| 出金 | 62.30 | 9.97B |
| 拿到任意五星 | 62.33 | **9.97B** |
| 指定黎曼，开局小保底，歪了继续抽 | 62.33 × 1.5 ≈ 93.49 | 14.96B |

所以，按任意五星算，现实服约 64.6 抽，本服约 62.3 抽，相差约 **3.5%**。要是把这 64.6 抽当成一趟指定黎曼的抽卡记录，群里大概只会回一句：“小保底没歪还来晒？”

<details>
<summary>附录 A　如何将预测误差从 3.5% 降至 0.3%</summary>

先把试错占比四舍五入到 89%，再算：

```text
1.1B / (1 − 89%) = 10B
10B / 62.30 ≈ 160.51M / 抽
```

与本项目定价仅差约 0.3%。可见保留过多有效数字会显著影响本项目的预测精度。

现实侧拿另一项研究的比例外推，游戏侧每抽固定扣费，连输入输出都没分。两边能对上数量级已经够巧了。

**本项目定价机制的主要理论依据为《原神》。**

</details>

### 三、玩家反馈

**问：抽完以后[瘫坐眩晕](https://slackoff.org/card/ee46cc42-3275-487a-b681-57f00c943d72)，怎么关掉抽卡动画？**

答：请先确认您打开的是本项目。11 月 20 日已有玩家在纯文字新闻页面复现该问题。

**问：机器验过了，人还得看吗？**

[陶哲轩在《Math 2.0》里做过一个思想实验](https://terrytao.wordpress.com/2026/10/10/math-2-0/)。假如 AI 配出了一种抗癌药，通过了临床试验，却没人弄懂这套配方为什么管用，你愿意用吗？

本项目把同一道题交给了产品经理。

- [x] 我已阅读并理解全部 25 万页证明。
- [x] 下次不再提示。

**问：我没勾啊？**

答：您在第 1 页选择了“全部同意”。该结论由归纳法推广至第 250,000 页。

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
