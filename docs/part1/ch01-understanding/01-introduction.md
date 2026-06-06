# 1.1 引言 / Introduction

> 原书 pp.1–4 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

!!! abstract "本章导读（This chapter covers）"
    - **复杂度挑战**：理解单个 AI 模型何时不再够用、为何需要智能体。
    - **智能体的定义**：核心能力（推理、行动、沟通、适应）与基本组件（模型、工具、记忆）。
    - **催生多智能体系统的复杂任务**：规划、多元专长、海量上下文、自适应方案。
    - **何时该用（以及不该用）多智能体**：多智能体并非万能解，要懂得取舍。

## 📖 中英对照

> **EN** Generative AI (GenAI) models today have demonstrated remarkable abilities in modeling complex relationships within the vast amount of data on which they are trained. For example, models such as GPT-4, Claude, Gemini, etc.—also known as large language models (LLMs) (Vaswani et al. 2017), excel at text processing tasks—for example: summarizing passages, extracting entities, generating code, etc.

**中** 如今的生成式 AI（GenAI）模型，在为其训练所用的海量数据中建模复杂关系方面，已展现出非凡的能力。例如 GPT-4、Claude、Gemini 等模型——也就是所谓的**大语言模型（LLM）**（Vaswani 等，2017）——在文本处理任务上表现出色，比如：概括段落、抽取实体、生成代码等等。

> **EN** Given the capabilities of these models, they have now been applied directly within applications to solve tasks in various industries. For instance, LLMs have been integrated into products for generating marketing copy, reviewing legal documents for compliance, providing advanced natural language understanding to chatbots and virtual assistants, and assisting researchers in the scientific discovery process. And adoption is growing rapidly across both individual users and enterprises. A recent report states that 75% of knowledge workers are already using AI in the workplace today (Microsoft AI Blog 2024), and a rising number of startups are building applications that leverage these models to solve real-world problems.

**中** 凭借这些能力，模型如今已被直接嵌入到应用中，去解决各行各业的任务。例如，LLM 被集成进产品里用于生成营销文案、审查法律文件的合规性、为聊天机器人和虚拟助手提供高级的自然语言理解，以及协助研究者进行科学发现。无论是个人用户还是企业，采用率都在迅速攀升。一份近期报告指出，如今已有 **75% 的知识工作者**在工作中使用 AI（Microsoft AI Blog 2024），并且越来越多的初创公司正在构建利用这些模型解决现实问题的应用。

!!! info "用数据量化「转向 AI 智能体」的浪潮（Quantifying the Shift to AI Agents）"
    人们普遍承认对 AI 智能体的兴趣正在快速增长，但增长究竟有多猛？为了用具体数据回答这个问题，**第 14 章**演示了如何构建一个多智能体工作流，去分析来自 Y Combinator（北美最大的初创孵化器之一）的初创公司数据。

    该工作流分析了 **5,622 家** YCombinator 公司的描述。我们发现，构建 AI 智能体的初创公司占比从 2020 年的 **6.1%** 增长到 2025 年的 **47.7%**——五年间增长了 **7.8 倍**。这一迅猛增长揭示了行业看到的机会所在：从「AI 辅助工具」迈向能处理复杂、多步骤任务的「完全自主系统」。

    这项分析本身，就是第 2 章将要探讨的多智能体工作流模式的范例，完整实现详见第 14 章。如果你对方法论感到好奇，尽管先跳过去看！

!!! note "图 1.1：YC 初创公司构建 AI 智能体的占比增长（2020–2025）"
    各年度占比：2020 → 6.1%，2021 → 6.0%，2022 → 11.5%，2023 → 24.5%，2024 → 31.9%，2025 → **47.7%**。这一显著趋势印证了行业正整体转向自主的「智能体式（agentic）」AI 系统。

> **EN** However, as tasks become more complex —those that are long-running, involve multiple steps, require consideration of various perspectives, and necessitate exploration of a dynamic solution space—these models alone are insufficient.

**中** 然而，当任务变得更复杂时——那些**长时间运行、涉及多个步骤、需要权衡多种视角、并且要在动态解空间中探索**的任务——仅靠这些模型本身就不够用了。

> **EN** To illustrate this progression and highlight the need for different types of AI systems, consider the following task examples shown in Table 1.1, representing three distinct levels of complexity.

**中** 为了说明这一递进关系、并凸显对不同类型 AI 系统的需求，请看表 1.1 中的任务示例，它们代表了三个截然不同的复杂度层级。

!!! example "表 1.1：任务复杂度层级"
    | 复杂度层级 | 任务示例 | 说明 |
    |---|---|---|
    | **模型级（Model-Level）** | 「埃菲尔铁塔有多高？」 | 直接从训练数据中检索信息 |
    | **智能体级（Agent-Level）** | 「告诉我英伟达今天的股价。」 | 需要实时数据、规划与工具使用 |
    | **多智能体级（Multi-Agent）** | 「构建一个移动应用，帮用户查看股价、买卖股票并报税。」 | 涉及多个领域的专长与迭代式开发 |

!!! info "定义：智能体、多智能体系统与工具"
    - **智能体（Agent）**：能够推理、用工具行动、沟通并适应的 AI 系统。
    - **多智能体系统（Multi-Agent System）**：多个各具专长能力的智能体协同工作。
    - **工具（Tools）**：诸如 API、代码执行、网页搜索等外部能力，用以扩展智能体的本领。

> **EN** Task 1 from Table 1.1 can be reliably addressed by retrieving general knowledge facts from a model's training data or existing systems such as web search engines. This represents what a model can accomplish - straightforward information retrieval without the need for planning, tools, or adaptation.

**中** 表 1.1 中的**任务 1** 可以通过从模型训练数据、或网页搜索引擎等现有系统中检索常识性事实来可靠地完成。这代表了**模型**力所能及的范畴——直接的信息检索，无需规划、工具或适应。

> **EN** Task 2, however, reveals where models alone become insufficient. The stock price of NVIDIA today represents information that an LLM is unlikely to have seen during training; thus, the results it generates are likely to be incorrect (hallucination). Task 2 requires understanding the query, planning (e.g., decomposing the task into steps such as fetching current stock data and analyzing the data to answer the question), action (executing each step using tools like web search or APIs), and presentation of final results.

**中** 而**任务 2** 则暴露出仅靠模型不够用的地方。英伟达今天的股价，是 LLM 在训练中几乎不可能见过的信息；因此它生成的结果很可能是错的（即**幻觉**）。任务 2 需要：理解查询、**规划**（例如把任务拆解为「获取当前股价数据」「分析数据以回答问题」等步骤）、**行动**（用网页搜索或 API 等工具执行每一步），以及对最终结果的呈现。

> **EN** This is where we need an agent - a system that combines the reasoning capabilities of these models with tools that enable them to act on our behalf. Current GenAI applications explore this approach by building prescribed solution pipelines that include Large Language Models (LLMs) which drive tools for action.

**中** 这正是我们需要**智能体**的地方——一个把模型的推理能力与工具结合起来、从而能**代表我们行动**的系统。当前的 GenAI 应用正是通过构建预设好的解决流水线（其中由 LLM 驱动工具去执行动作）来探索这一思路。

> **EN** Task 3 represents a level of complexity that goes beyond what even a capable single agent can handle effectively. It involves multiple types of expertise (interface design, Android development, API usage, integration testing, etc.) and requires an iterative solution where actions are taken and resulting outcomes determine the next steps toward a solution (e.g., retrieving appropriate SDK documentation, writing multiple versions of each module in the app, testing them to identify errors, repairing and integrating until a working application is crafted). This is where multiple agents become essential - each bringing specialized capabilities while collaborating to solve tasks that exceed any single system's scope.

**中** **任务 3** 所代表的复杂度，已经超出了即便是一个能干的**单一**智能体所能有效处理的范围。它涉及多种专长（界面设计、Android 开发、API 使用、集成测试等等），并且需要一种**迭代式**的解法：先采取行动，再由产生的结果决定下一步该怎么走（例如：检索合适的 SDK 文档、为应用的每个模块编写多个版本、测试以发现错误、不断修复与集成，直到打磨出一个可用的应用）。这正是**多个智能体**变得不可或缺之处——每个智能体带来专门的能力，并相互协作，去解决任何单一系统都无法独立应对的任务。

> **EN** In this book, we will focus on exploring how to address these complex tasks through the development of applications that implement elements of planning, action and communication across multiple agents. In turn, these applications hold potential to enable radically new, and general-purpose digital interfaces, solve new classes of tasks or address existing tasks in a manner that reduces human toil and effort.

**中** 本书将聚焦于探索：如何通过开发那些在多个智能体之间实现**规划、行动与沟通**要素的应用，来攻克这些复杂任务。反过来，这些应用有潜力催生全新的、通用型的数字界面，解决全新类别的任务，或以一种**减轻人类繁劳与付出**的方式去处理既有任务。

> **EN** The potential extends beyond generic task automation. When agents understand user context (current activity, environment, recent interactions) and preferences (explicitly defined settings and behavioral patterns), they can provide highly personalized assistance with tasks such as scheduling meetings, drafting email responses, booking flights, making e-commerce purchases, and filing taxes.

**中** 这种潜力远不止于通用的任务自动化。当智能体理解了用户的**上下文**（当前活动、所处环境、近期交互）和**偏好**（明确设定的配置与行为模式）后，它们就能在诸如安排会议、起草邮件回复、预订机票、进行电商购物、报税等任务上，提供高度个性化的协助。

> **EN** To realize this potential, we need to understand the fundamental building blocks: What exactly makes a system an "agent"? How do we build systems where multiple agents work together effectively? Let's start by examining these core concepts.

**中** 要实现这一潜力，我们需要理解最基础的构成单元：究竟是什么让一个系统成为「智能体」？我们又该如何构建让多个智能体高效协作的系统？让我们从审视这些核心概念开始。

!!! note "图 1.2：从模型到智能体、再到多智能体系统的递进"
    生成式 AI 模型（如 LLM）能处理范围广泛的任务，包括回答常识问题、翻译文本、概括段落、生成代码等。然而随着任务变复杂、需要推理、规划与行动时，这些模型的局限便显现出来。我们可以通过**为 LLM 提供工具**（让它作为智能体代表我们行动），并**让多个智能体协作**，来攻克这些日益复杂的任务。

!!! tip "单智能体 vs 多智能体：一条模糊的边界（Single vs Multi-Agent: A Blurry Boundary）"
    在实践中，「单个智能体」与「多智能体系统」之间的边界往往是模糊的。一个智能体可能会使用本身就是智能体的工具（第 4 章 4.11 节会探讨），又或者，在用户看来是「一个」智能体的系统，内部其实在协调多个各有专长的子智能体协同工作。

    本书通篇都以**显式的多智能体架构**来举例——其中智能体之间的协调是可见且有意为之的——因为这类模式最能把设计原则讲清楚。不过，我们探讨的编排（Orchestration）模式、评估方法与伦理考量，普遍适用于**任何自主的智能体式系统**，无论它的架构对外呈现为「一个」还是「多个」智能体。

## 📌 本节精炼总结

- **核心命题**：LLM 擅长「信息检索」类任务，但面对长时、多步、多视角、动态解空间的复杂任务时，单靠模型不够用。
- **三层复杂度阶梯**：模型级（直接检索）→ 智能体级（规划 + 工具行动）→ 多智能体级（多元专长 + 迭代协作）。这是全书的主线框架。
- **智能体 = 模型的推理 + 工具的行动**，能「代表用户行动」；多智能体 = 多个专长智能体协作，解决单体搞不定的任务。
- **趋势佐证**：YC 初创做 AI 智能体的比例 5 年增长 7.8 倍（6.1% → 47.7%），行业正从「AI 辅助工具」转向「自主系统」。

## 🔍 关键概念解析

- **幻觉（Hallucination）**：模型对训练时未见过的信息（如「今天的股价」）凭空生成貌似合理但错误的答案。这是引入工具的根本动因——用实时数据替代「凭记忆瞎猜」。
- **规划 / 行动 / 沟通（Planning / Action / Communication）**：贯穿全书的三要素。规划=拆解任务，行动=用工具执行，沟通=智能体之间（及与人）协调。任务 2 主要需要前两者，任务 3 三者皆需。
- **迭代式解法（Iterative Solution）**：「行动 → 看结果 → 决定下一步」的循环，是智能体区别于「一次性流水线」的本质，也是后续 Agent 执行循环（第 4 章）的雏形。

## 💡 升华与实践

- **判断要不要上智能体，先给任务定级**：能靠一次检索/一次模型调用解决的（模型级），别套智能体；需要实时数据或多步工具调用的才上单智能体；只有当任务横跨多领域专长且需反复试错时，才考虑多智能体——这与 1.7 节的「架构选择框架」直接呼应。
- **对照自己的业务想一想**：你手头哪些需求其实是「模型级」被过度设计成了智能体？又有哪些「多智能体级」需求被硬塞进了单一 prompt？复杂度错配是后续第 11 章「优化」一章反复强调的失败根源。
