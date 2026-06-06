# 1.5 什么是多智能体系统 / What is a Multi-Agent System?

> 原书 pp.16–17 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

## 📖 中英对照

> **EN** Building on our agent definition, we define multi-agent systems as applications that involve a group of agents, each with diverse capabilities and specialized objectives, collaborating to solve tasks. While these agents could be embodied in physical robots, this book focuses on agents that exist primarily in the digital world.

**中** 在前文「智能体（Agent）」定义的基础上，我们把**多智能体系统（Multi-Agent System）**定义为这样一类应用：它涉及一组智能体，每个智能体各具不同的能力和专门的目标，相互协作以解决任务。尽管这些智能体也可以被赋予物理形态（如实体机器人），但本书聚焦于那些主要存在于数字世界中的智能体。

> **EN** As shown in Figure 1.7, multi-agent systems can be organized through two distinct approaches.

**中** 如图 1.7 所示，多智能体系统可以通过两种截然不同的方式来组织。

!!! note "图 1.7：多智能体编排的两种方式"
    左侧为**预定义工作流（Predefined Workflows）**，右侧为**AI 驱动的自主编排（AI-Driven Autonomous Orchestration）**。两者的关键区别在于：控制流（Control Flow）是被预先设定好的，还是在运行时由 AI 驱动的决策动态涌现出来的。

!!! info "定义：多智能体系统（Multi-Agent System）"
    **多智能体系统**（或称多智能体应用）是一组相互协作以解决任务的智能体的集合。每个智能体都保有特定的能力——推理、行动与沟通——并能适应任务或环境的变化。多智能体系统**最具区分性的特征是其编排（Orchestration）机制**：即决定智能体之间如何沟通、何时行动、以及在任务执行过程中如何共享数据与控制流的那些模式。

!!! info "定义：编排（Orchestration）"
    本书将反复使用「编排」这一术语，因此明确我们对它的界定很有帮助。**编排**指的是使多个智能体能够围绕共同目标有效协同工作的机制与模式。它涵盖两个主要方面——智能体之间**如何共享信息**，以及**由谁来控制执行流程**（即它们行动的先后顺序）。

    尽管学术文献和新兴实践有时会把「协调（coordination）」与「编排（orchestration）」混用，但本书统一以「编排」作为主要术语，以与业界标准及 AI/ML 框架中的常见用法保持一致。

> **EN** As shown in Figure 1.7, multi-agent systems can be organized through two distinct approaches. Multi-agent workflows (left) use predefined control flow where agents follow established sequences and handoffs, creating predictable and reliable processes. Autonomous multi-agent systems (right) use AI-driven orchestration where the control flow is determined dynamically at runtime, enabling adaptive responses to complex or unpredictable tasks. While both approaches use agents with the same core anatomy—model, memory, and tools—they differ fundamentally in how orchestration decisions are made.

**中** 如图 1.7 所示，多智能体系统可以通过两种截然不同的方式来组织。**多智能体工作流（Multi-Agent Workflows，左侧）**采用预定义的控制流，智能体遵循既定的执行序列和交接（Handoff），从而形成可预测、可靠的流程。**自主多智能体系统（Autonomous Multi-Agent Systems，右侧）**则采用 AI 驱动的编排，其控制流在运行时被动态决定，从而能够对复杂或不可预测的任务做出自适应（Autonomous）的响应。虽然两种方式所用的智能体都具有相同的核心解剖结构——模型、记忆与工具——但它们在「编排决策如何做出」这一点上有着根本的不同。

### 1.5.1 多智能体编排的两种方式 / Two Approaches to Multi-Agent Orchestration

> **EN** Multi-agent systems can be organized through two fundamentally different approaches, each suited to different types of problems:

**中** 多智能体系统可以通过两种根本不同的方式来组织，各自适用于不同类型的问题：

> **EN** **Multi-Agent Workflows (Defined Orchestration)** These systems follow pre-defined collaboration patterns where each agent has clearly specified roles, responsibilities, and handoff points. The orchestration logic is explicitly programmed, creating predictable and repeatable processes. For example, a document processing workflow might have agents that specialize in text extraction, analysis, and formatting, working in a predetermined sequence with defined inputs and outputs for each stage.

**中** **多智能体工作流（已定义编排）** 这类系统遵循预先定义的协作模式，其中每个智能体都有明确指定的角色、职责和交接点。编排逻辑是被**显式编程**出来的，从而形成可预测、可重复的流程。例如，一个文档处理工作流可能配备分别擅长文本抽取、分析和格式化的智能体，它们按照预定的序列工作，每个阶段都有明确定义的输入和输出。

> **EN** **Autonomous Multi-Agent Orchestration (AI-Driven Orchestration)** These systems use AI models to drive orchestration decisions, allowing agents to dynamically negotiate responsibilities and adapt their collaboration based on task requirements and intermediate results. The orchestration emerges from agent interactions rather than being pre-programmed. This approach is particularly valuable for complex tasks where the optimal solution strategy cannot be predetermined and must evolve through exploration and adaptation.

**中** **自主多智能体编排（AI 驱动编排）** 这类系统使用 AI 模型来驱动编排决策，让智能体能够动态地协商各自的职责，并根据任务需求和中间结果调整它们的协作方式。编排是从智能体之间的交互中**涌现**出来的，而非预先编程的。这种方式对于那些「最优求解策略无法预先确定、必须通过探索与适应不断演进」的复杂任务尤为有价值。

> **EN** The choice between these approaches directly impacts system behavior: workflows provide predictability and reliability, while autonomous systems offer adaptability and innovation. We explore the specific patterns within each approach in detail in Chapter 2, including sequential and supervisor patterns for workflows, and group chat and handoff patterns for autonomous systems.

**中** 在这两种方式之间的取舍，会直接影响系统的行为：工作流提供**可预测性与可靠性**，而自主系统则带来**适应性与创新性**。我们将在**第 2 章**详细探讨每种方式下的具体模式，包括工作流的「顺序（sequential）」与「主管（supervisor）」模式，以及自主系统的「群聊（group chat）」与「交接（handoff）」模式。

!!! info "一个自适应多智能体应用的示例（An Adaptive Multi-Agent Application Example）"
    设想这样一个场景：你需要做一个应用，能以最优价格预订飞往特定目的地的机票。然而，你的目标航司 `specialairlines.com` **并不提供 API**——只有一个面向人类用户的网页界面和手机 App。

    这就带来了「找到并预订机票」之外的若干挑战：

    - **界面导航（Interface Navigation）**：系统必须理解界面内容（HTML 元素、视觉布局），判断恰当的动作（点击按钮、填写表单），并验证是否成功（检查确认信息）。每个动作都会改变界面状态，从而影响接下来可行的动作。
    - **动态适应（Dynamic Adaptation）**：系统必须应对界面变化（按钮挪位、表单字段更新），并通过迭代式问题求解从错误中恢复（预订失败、网络问题）。
    - **多智能体编排（Multi-Agent Orchestration）**：成功需要多个专长智能体之间的协作——也许是一个负责界面交互的导航智能体、一个负责交易的支付智能体、一个负责验证的监控智能体——并在需要协助时与人类用户沟通。

    这个场景刻画了一类任务：其解法**无法预先确定**，而必须通过一系列自适应的动作**逐步涌现**。它正是那种需要跨多个智能体进行推理、行动、适应与沟通的复杂问题——超出了当前单智能体系统的能力，是多智能体方式的理想候选。

## 📌 本节精炼总结

- **核心定义**：多智能体系统是「一组各具专长、相互协作以解决任务的智能体集合」；本书聚焦数字世界中的智能体，而非实体机器人。
- **区分性特征是「编排」**：所有智能体共享相同的核心解剖结构（模型、记忆、工具），真正把多智能体系统区分开来的，是它们的编排机制——如何沟通、何时行动、怎样共享数据与控制流。
- **编排的两个维度**：一是「如何共享信息」，二是「由谁控制执行流程（行动顺序）」。
- **两条路线**：工作流（显式编程控制流，可预测、可靠）vs. 自主编排（控制流运行时由 AI 动态涌现，自适应、有创新）。
- **取舍主线**：可预测/可靠 ←→ 适应性/创新，二者难以兼得，需按任务类型选择。具体模式详见第 2 章。

## 🔍 关键概念解析

- **编排（Orchestration）**：本书的核心术语，指让多个智能体围绕共同目标有效协作的机制与模式，包含「信息共享」与「执行控制」两个方面。本书有意用「编排」统一了学界常与之混用的「协调（coordination）」，以贴合业界与 AI/ML 框架的习惯。
- **控制流（Control Flow）**：决定「智能体以什么顺序行动」的执行流程。它是预先设定还是动态涌现，正是划分工作流与自主系统的分水岭。
- **工作流（Workflow，显式控制）vs. 自主（Autonomous，涌现控制）**：前者把协作模式、角色、职责和交接点都「写死」在代码里；后者让 AI 模型在运行时决定职责分配与协作方式。区别不在于智能体本身（结构相同），而在于编排决策的产生方式。
- **交接（Handoff）**：智能体之间移交任务控制权的动作。在工作流中交接点是预先定义的，在自主系统中则可由 AI 动态发起（第 2 章的「交接模式」）。

## 💡 升华与实践

- **先想「编排」，再想「智能体」**：很多人搭多智能体系统时先纠结每个智能体的 prompt 和工具，却忽视了真正决定系统行为的是编排层。设计时应先回答两个问题——智能体之间如何共享信息？谁来决定行动顺序？——再去填充各个智能体的能力。
- **在「可靠」与「灵活」之间做有意识的权衡**：若任务流程稳定、可拆解为固定步骤（如文档处理流水线），优先选工作流以换取可预测性；若最优策略事先无法确定、需要边探索边调整，才引入自主编排。这一取舍会贯穿后续第 2 章的模式选择与全书的架构决策。
