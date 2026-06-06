# 1.7 选择合适的智能体架构 / Choosing the Right Architecture

> 原书 pp.21–22 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

!!! abstract "本节导读（This section covers）"
    - **架构光谱**：从单纯的文本生成模型，到单智能体、多智能体工作流，再到自主多智能体系统。
    - **决策框架（Decision Framework）**：用一串逻辑递进的问题，依据任务特征选出合适的架构。
    - **指导原则**：选「能有效满足需求的最简架构」——每加一层复杂度，都要付出代价。
    - **数据佐证**：第 10.6 节的评测结果验证了这些原则——复杂并非总是更好。

## 📖 中英对照

> **EN** Building AI applications requires choosing the right level of complexity from a spectrum of architectures: simple models for text generation, single agents for action-taking, multi-agent workflows for structured deterministic collaboration, and autonomous multi-agent systems for exploratory problem-solving. While autonomous multi-agent systems offer the most sophisticated capabilities, they introduce significant challenges including unpredictable outcomes, reproducibility issues across model versions, increased error potential, and additional cost and latency.

**中** 构建 AI 应用，需要从一整套架构光谱中选出恰当的复杂度层级：用于文本生成的**简单模型（model）**、用于采取行动的**单智能体（single agent）**、用于结构化确定性协作的**多智能体工作流（multi-agent workflow）**，以及用于探索式问题求解的**自主多智能体系统（autonomous multi-agent system）**。自主多智能体系统虽然提供了最精巧的能力，却也带来了显著的挑战：**结果不可预测、跨模型版本难以复现、出错概率更高，以及额外的成本与延迟**。

> **EN** The decision framework shown in Figure 1.8 helps you select the appropriate architecture by following a logical progression of questions about your task requirements.

**中** 图 1.8 所示的**决策框架（Decision Framework）**，通过对你的任务需求逐层递进地发问，帮助你选出合适的架构。

### 1.7.1 决策框架 / Decision Framework

> **EN** The choice of architecture follows a logical progression based on your task characteristics. Start with the fundamental question: Does your task require actions beyond text generation? If your task involves only text processing, analysis, or generation—such as answering questions from training data, document summarization, or code generation from specifications—then directly calling an AI model to generate a response is sufficient.

**中** 架构的选择，依据任务特征遵循一条逻辑递进的脉络。先从最根本的问题问起：**你的任务是否需要文本生成之外的行动？** 如果任务只涉及文本的处理、分析或生成——比如从训练数据中回答问题、文档摘要、或按规格生成代码——那么直接调用一个 AI 模型来生成回复就足够了。

> **EN** For tasks requiring action-taking, the next consideration is whether your solution approach is well-known and can be expressed as a workflow. When you have a clear understanding of the steps needed and how they should be executed, you're choosing between single agents and multi-agent workflows.

**中** 对于需要**采取行动**的任务，下一个要考虑的是：你的解法是否已经清楚、能否表达为一条**工作流（workflow）**？当你对所需步骤及其执行方式有清晰的理解时，你要在**单智能体**与**多智能体工作流**之间作选择。

> **EN** If your workflow benefits from specialized expertise—where different parts of the task require distinct domain knowledge—a multi-agent workflow is appropriate. This approach works best when the collaboration pattern between specialized agents is well-understood and each agent's role and handoffs follow established processes. For example, financial analysis pipelines require separate market data, risk assessment, and portfolio optimization agents working in a defined sequence. However, if the task can be handled effectively by one type of expertise, a single agent with the necessary tools is more efficient.

**中** 如果你的工作流能从**专门化的专长**中获益——即任务的不同部分需要各自独立的领域知识——那么**多智能体工作流**是合适的。当各专长智能体之间的协作模式已被充分理解、且每个智能体的角色与交接（handoff）都遵循既定流程时，这种方式效果最佳。例如，金融分析流水线需要让市场数据、风险评估、投资组合优化等彼此独立的智能体，按既定顺序协同工作。不过，如果任务靠**一种**专长就能有效完成，那么配上必要工具的**单智能体**会更高效。

> **EN** For tasks where the solution approach is not well-defined, you're choosing between single agents and autonomous multi-agent systems based on the level of exploration required. If the task involves known action sequences but requires relatively simple action-perception loops—such as API calls with result validation—a single agent is suitable. However, autonomous multi-agent systems become necessary when solutions emerge through exploration and dynamic agent interaction, when agents must be defined and improved independently, when agents must adapt their collaboration based on intermediate results, or when performance improves through iterative learning from successes and failures. For example, application development where requirements and implementation approaches evolve through experimentation.

**中** 对于解法尚未明确定义的任务，你要根据所需的**探索程度**，在**单智能体**与**自主多智能体系统**之间作选择。如果任务涉及已知的动作序列、但只需相对简单的「行动—感知」循环（action-perception loop）——比如带结果校验的 API 调用——那么**单智能体**就够用了。然而，当出现以下情形时，**自主多智能体系统**便成为必需：解法要通过探索与智能体间的动态交互才能浮现；智能体必须被独立定义与改进；智能体必须根据中间结果调整其协作方式；或者性能要靠从成败中**迭代学习**来提升。例如，需求与实现方案要通过反复试验来演进的应用开发。

!!! note "图 1.8：选择智能体架构的决策框架"
    依据任务需求逐层发问，从简到繁选出合适架构：

    1. **任务是否需要文本生成之外的行动？**
        - **否** → 直接调用 **AI 模型**（文本处理 / 分析 / 生成、文档摘要、按规格生成代码等）。
        - **是** → 进入第 2 步。
    2. **解法是否已知、可表达为工作流？**
        - **是** → 看是否需要多元专长：
            - 需要不同领域知识、协作模式清晰、角色与交接有既定流程 → **多智能体工作流**（如金融分析流水线）。
            - 单一专长即可胜任 → 配工具的**单智能体**（更高效）。
        - **否** → 进入第 3 步（按探索程度抉择）：
            - 动作序列已知、只需简单的「行动—感知」循环（如带校验的 API 调用） → **单智能体**。
            - 解法需探索与动态交互、智能体需独立定义与改进、需按中间结果调整协作、或靠迭代学习提升性能 → **自主多智能体系统**（如需求随试验演进的应用开发）。

> **EN** A guiding principle: Choose the simplest architecture that effectively addresses your requirements. Each level of sophistication introduces additional complexity, development time, and potential failure points while offering greater capability and adaptability. When in doubt, start simple and evolve your architecture as you better understand your task's true requirements.

**中** 一条指导原则：**选择能有效满足需求的最简架构。** 每提升一个复杂度层级，都会带来额外的复杂性、开发时间与潜在故障点，同时也换来更强的能力与适应性。拿不准时，就**从简单起步**，随着对任务真实需求理解的加深，再让架构逐步演进。

!!! tip "指导原则：从简到繁（Start simple, evolve）"
    每多一层复杂度，都是一笔「能力 vs. 成本」的**取舍（trade-off）**：换来更强的能力与适应性，也搭进更多复杂性、开发时间和故障点。**犹豫时，从最简单的架构开始**，让任务的真实需求来牵引架构的演进，而不是反过来。

> **EN** These principles are validated by comprehensive evaluation results in Section 10.6. When comparing direct model calls, single agents with tools, and multi-agent systems across diverse task types, the data confirms that direct model calls excel on simple reasoning tasks (9.7/10 with 24x better token efficiency than multi-agent), while multi-agent systems justify their overhead only when tasks require tool coordination or specialized expertise. For example, research tasks requiring web search show direct models scoring 3.2/10 compared to tool-enabled agents scoring 9.0/10—demonstrating when architectural complexity becomes necessary.

**中** 这些原则在**第 10.6 节**的全面评测结果中得到了验证。在跨多种任务类型、对比「直接模型调用」「配工具的单智能体」与「多智能体系统」时，数据证实：**直接模型调用**在简单推理任务上表现出色（**9.7/10**，且 token 效率比多智能体高 **24 倍**）；而**多智能体系统**只有在任务需要工具协调或专门化专长时，才值回它的开销。例如，在需要网页搜索的研究类任务上，直接模型仅得 **3.2/10**，而配备工具的智能体得 **9.0/10**——这恰恰展示了**何时**架构复杂度才真正变得必要。

!!! example "评测数据速览（验证自第 10.6 节）"
    | 任务类型 | 直接模型调用 | 配工具的智能体 / 多智能体 | 结论 |
    |---|---|---|---|
    | **简单推理** | **9.7/10**（token 效率高出多智能体 24 倍） | —— | 直接调模型即可，别过度设计 |
    | **需网页搜索的研究** | 3.2/10 | **9.0/10**（配工具） | 此时复杂度才真正必要 |

## 📌 本节精炼总结

- **架构是一条光谱，而非二选一**：模型 → 单智能体 → 多智能体工作流 → 自主多智能体系统，复杂度与能力同步递增，代价也同步递增。
- **决策框架靠三问递进**：①要不要文本生成之外的行动？②解法是否已知、可写成工作流？③需要多大程度的探索？依次把任务引向恰当的架构。
- **工作流 vs. 自主的分水岭**：解法「已知且可流程化」走工作流（单智能体或多智能体工作流）；解法「需探索、需迭代学习、需动态调整协作」才上自主多智能体系统。
- **核心铁律**：选「能有效满足需求的最简架构」；拿不准就从简单起步，让真实需求牵引架构演进。
- **数据撑腰**：简单推理任务直接调模型即可（9.7/10，token 效率高 24 倍）；只有需要工具协调或专长协作时，多智能体的开销才划算（研究类 3.2 vs 9.0）。

## 🔍 关键概念解析

- **多智能体工作流（Multi-Agent Workflow） vs. 自主多智能体系统（Autonomous MAS）**：二者都用多个智能体，区别在「确定性」。工作流是**结构化、确定性**的协作——角色、顺序、交接都预先定好（如金融分析流水线）；自主系统则让解法在**探索与动态交互**中涌现，智能体可独立演进、按中间结果调整协作。前者可控可复现，后者灵活但结果不可预测。
- **行动—感知循环（Action-Perception Loop）**：智能体「执行动作 → 观察结果 → 决定下一步」的基本回路。**简单**的回路（如「调 API + 校验结果」）单智能体足矣；只有当回路需要靠探索与迭代学习来收敛时，才升级到自主多智能体。
- **取舍（Trade-off）的本质**：每提升一层架构复杂度，都是用「更多复杂性 / 开发时间 / 故障点 / 成本与延迟」去交换「更强能力 / 适应性」。自主多智能体能力最强，但也最不可预测、最难复现。
- **专长化（Specialized Expertise）作为分流条件**：是否需要**多种**领域知识，是「单智能体 vs. 多智能体工作流」的关键判据——单一专长能搞定就别拆多体。

## 💡 升华与实践

- **把决策框架当 checklist 用**：动手前，对照三问自查一遍——「真的需要行动吗？解法真的还没定型吗？真的需要多元专长吗？」很多被设计成多智能体的系统，其实卡在第一问或第二问就该停下。复杂度错配（用自主系统做本可一次调模型解决的事）会白白搭上 token、延迟和不可复现的麻烦。
- **「从简单起步、再演进」是可落地的工程纪律**：先用最简架构跑通，拿到真实任务数据后再决定是否升级。这与本章 1.1 节的「三层复杂度阶梯」首尾呼应，也与第 10.6 节的评测结论一致——别为「未来可能的复杂度」预先买单，让需求来驱动架构演进。
