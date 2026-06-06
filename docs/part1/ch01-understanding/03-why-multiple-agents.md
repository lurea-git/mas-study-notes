# 1.3 为何需要多个智能体 / Why Multiple Agents?

> 原书 pp.7–10 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

## 📖 中英对照

> **EN** While a single agent can effectively handle tasks like retrieving current stock prices, even capable agents encounter fundamental limitations when facing highly complex challenges. Consider our Task 3 from Table 1.1: "Build a mobile application that helps users view stock prices, buy stock and file taxes." A single agent attempting this task would need to understand application requirements across multiple domains, design user interfaces and user experiences, write Android development code, integrate stock market APIs, implement tax filing functionality, and handle testing, debugging, and deployment.

**中** 虽然单个**智能体（Agent）**能够有效处理诸如「查询当前股价」之类的任务，但即便是能干的智能体，在面对高度复杂的挑战时也会遭遇根本性的局限。回想表 1.1 中的**任务 3**：「构建一个移动应用，帮用户查看股价、买卖股票并报税。」一个试图独自完成该任务的智能体，需要理解横跨多个领域的应用需求、设计用户界面与用户体验、编写 Android 开发代码、集成股市 API、实现报税功能，还要处理测试、调试与部署。

!!! note "图 1.3：一个复杂任务的多智能体应对路径"
    考虑这样一个复杂任务——「构建一个应用来查看和购买股票，并处理相应的报税」。为应对此类任务，一个多智能体应用必须：推导出一份**规划（Planning）**（例如：收集需求、设计界面、编写 Android 代码等），可选地把规划中的各个步骤**委派**给具备相关专门能力的各类实体（智能体与人类），进行有效的**沟通**，并在解题过程中不断**适应**（从错误中恢复、探索新方法）。

> **EN** Even with access to powerful models and comprehensive tools, a single agent faces several challenges. The extensive context required quickly exceeds practical limits - existing studies (Liu et al. 2024) have shown that while LLMs can process increasingly longer text, they are likely to attend to instructions at the beginning and end of the text, while neglecting data in the middle. More fundamentally, this task demands diverse types of expertise that are difficult to encode effectively in a single agent's instructions.

**中** 即便能用上强大的模型和全面的**工具（Tool）**，单个智能体仍要面对若干挑战。任务所需的**海量上下文（Extensive Context）**很快就会超出实际可行的限度——已有研究（Liu 等，2024）表明，尽管**大语言模型（LLM）**能够处理越来越长的文本，但它们往往只关注文本开头和结尾处的指令，而忽略中间部分的数据。更根本地说，这个任务需要**多元专长（Diverse Expertise）**，而这种多样性很难有效地编码进单个智能体的指令之中。

> **EN** Complex tasks that motivate multi-agent approaches typically exhibit four key characteristics, as shown in Figure 1.4. While the presence of any one of these characteristics can increase the complexity of a task, it is often their combination that presents the greatest opportunity for multi-agent systems.

**中** 那些促使我们采用多智能体方案的复杂任务，通常表现出四个关键特征，如图 1.4 所示。虽然其中任何一个特征的出现都会增加任务的复杂度，但往往是它们的**组合**，才为**多智能体系统（Multi-Agent System）**带来了最大的用武之地。

!!! note "图 1.4：复杂任务的四个关键特征"
    复杂任务表现出四个使其适合采用多智能体系统的关键特征：**规划（Planning）**（需要多个步骤与战略性思考）、**多元专长（Diverse Expertise）**（需要跨不同领域的专门知识）、**海量上下文（Extensive Context）**（需处理大量信息）、**自适应方案（Adaptive Solutions）**（解法在多次尝试中逐渐浮现）。当任务同时具备多个特征时，复杂度会急剧上升，使它们成为多智能体方法的理想候选对象。

### 规划 / Planning

> **EN** Complex tasks often require a high level plan, which involves decomposing the task into steps that must be completed successfully. Given some context, a plan prescribes a set of actions that should be executed to achieve some target success state. This is a well-known and studied property in the robotics planning literature and we will borrow concepts from this domain across this book.

**中** 复杂任务往往需要一份高层级的规划，这意味着要把任务拆解为一系列必须成功完成的步骤。在给定一定**上下文（Context）**的前提下，一份规划会规定出一组应当执行的动作，以达成某个目标性的成功状态。这是机器人规划文献中一项广为人知、被深入研究过的属性，本书将通篇借用这一领域的诸多概念。

### 多元专长 / Diverse Expertise

> **EN** Decomposing complex tasks into multiple steps often results in steps that can benefit from specific expertise. For instance, consider the app development task where the objective is to build a mobile app for viewing and purchasing stocks and filing taxes. This task may be broken down into steps such as analyzing app requirements, designing the user interface, implementing required functionalities, integrating necessary APIs for stock data and tax filing, and testing and deploying the app. In turn, these tasks map into specific roles that can be addressed by dedicated agents (e.g. a UX agent, Android App agent etc), each possessing specialized knowledge and skills.

**中** 把复杂任务拆解为多个步骤后，常常会得到一些可以从特定专长中受益的步骤。举例来说，考虑那个应用开发任务，目标是构建一个用于查看、购买股票并报税的移动应用。这个任务可以被拆分为若干步骤，比如：分析应用需求、设计用户界面、实现所需功能、集成股价数据与报税所必需的 API，以及测试和部署应用。进而，这些任务又会映射为一个个具体的角色，可由专职智能体来承担（例如一个 UX 智能体、一个 Android 应用智能体等等），每个智能体都拥有专门的知识与技能。

> **EN** The separation of expertise allows for a separation-of-concerns approach that single-agent systems may struggle to achieve following a generic instruction set. From the application development perspective, creating agents with specific directives provides a useful abstraction for cleanly mapping responsibilities to specific entities, enabling domain-driven design of applications.

**中** 这种专长上的分离，使得一种「关注点分离（separation of concerns）」的方法成为可能，而单智能体系统在遵循一套通用指令时往往难以做到这一点。从应用开发的视角看，创建带有特定职责指令的智能体，提供了一种有用的抽象，能够把各项职责干净利落地映射到具体的实体上，从而支持应用的**领域驱动设计（domain-driven design）**。

### 海量上下文 / Extensive Context

> **EN** Complex tasks often require extensive context that need to be processed to solve the task. For example, in our app development task, the agents may conduct web search queries as well as ask for human feedback to assemble requirements, across multiple turns to assemble the right initial context. Such lengthy instructions or context present a significant challenge for single-agent systems. Existing studies (Liu et al. 2024) have shown that while LLMs can process increasingly longer text, they are likely to attend to instructions at the beginning and end of the text, while neglecting data in the middle. This perspective is also informed by theories from cognitive science, such as cognitive load theory (Sweller 1988), which suggests that the human brain has a limited working memory capacity. When presented with lengthy or underspecified instructions, this capacity becomes overwhelmed, leading to decreased comprehension and performance.

**中** 复杂任务往往需要处理海量上下文才能完成。例如，在我们的应用开发任务中，智能体可能需要发起网页搜索查询，同时征询人类反馈来汇集需求，跨越多轮交互来拼凑出正确的初始上下文。如此冗长的指令或上下文，对单智能体系统构成了一个重大挑战。已有研究（Liu 等，2024）表明，尽管 LLM 能够处理越来越长的文本，但它们往往只关注文本开头和结尾处的指令，而忽略中间部分的数据。这一观点也受到认知科学理论的印证，例如**认知负荷理论（cognitive load theory）**（Sweller，1988）——该理论指出，人脑的**工作记忆（working memory）**容量是有限的。当被呈现以冗长或表述不清的指令时，这一容量便会不堪重负，导致理解力与表现力双双下降。

> **EN** A multi-agent perspective can help address this limitation by selective context provisioning - i.e., only sections of available context (for example, a history of actions performed so far) relevant to a task are provided to an agent focused on that task. By structuring instructions and managing context in a way that minimizes unnecessary cognitive load, we can significantly improve task performance in AI systems.

**中** 多智能体的视角可以通过**选择性地提供上下文**来缓解这一局限——也就是说，只把可用上下文中与某一任务相关的片段（例如「迄今为止已执行动作的历史」）提供给专注于该任务的智能体。通过以一种最小化不必要认知负荷的方式来组织指令、管理上下文，我们可以显著提升 AI 系统的任务表现。

### 自适应方案 / Adaptive Solutions

> **EN** Complex tasks are often situated in dynamic environments where the exact solution is unknown or uncertain until some actions are taken. For example, specific data sources may be unavailable at a given time requiring the exploration of other data sources or each action may have unexpected side effects etc. For example, in the app development task, the initial request to the API may fail (e.g., due to a network issue, incorrect argument format or general changes to the API), requiring the agent to adapt by retrying the request with different parameters based on the feedback (e.g., error message received from the API request or seeking explicit human assistance). In these cases, the solution emerges from adaptation - iteratively reasoning across some initial plan, actions and outcomes of agents as they solve the task.

**中** 复杂任务常常处于动态环境之中，在采取一些行动之前，确切的解法是未知或不确定的。例如，某些特定的数据源在某个时刻可能不可用，从而需要去探索其他数据源；又或者每一个动作都可能带来意料之外的副作用，等等。再比如，在应用开发任务中，对 API 的初始请求可能会失败（如因网络问题、参数格式错误或 API 的一般性变更），这就要求智能体根据反馈（如 API 请求返回的错误信息，或主动寻求人类的明确协助）以不同参数重试请求，从而做出适应。在这些情形下，解法是从**适应**中浮现出来的——即智能体在解题过程中，对初始规划、动作以及结果进行迭代式的**推理（Reasoning）**。

> **EN** This property is also inspired by insights from metacognition studies, which suggest that an agent's awareness and regulation of their own cognitive processes can significantly influence the problem-solving process. Metacognitive skills, which are challenging for single-agent systems today, enable agents to reflect on, evaluate, and adjust their strategies in real-time, leading to more adaptive and potentially innovative solutions within the emergent framework of multi-agent collaboration.

**中** 这一属性还受到**元认知（metacognition）**研究洞见的启发——这些研究表明，一个智能体对自身认知过程的觉察与调控，能够显著影响其解决问题的过程。元认知技能（对当今的单智能体系统而言颇具挑战）使智能体能够实时地反思、评估并调整自己的策略，从而在多智能体协作这一涌现性框架内，催生出更具适应性、也更可能富有创新的解法。

> **EN** Given these adaptive requirements, it becomes more challenging to write deterministic pipelines (e.g., specific prompts, tools), hence the need for agents that can self-orchestrate (with some autonomy) to address the task.

**中** 鉴于这些对适应能力的要求，编写确定性的流水线（如固定的提示词、工具）变得更加困难，因此我们需要能够**自我编排（self-orchestrate）**（带有一定自主性）的智能体来应对任务。

> **EN** Table 1.2 shows some examples of complex tasks and how they map to each of complex task properties.

**中** 表 1.2 展示了一些复杂任务的示例，以及它们如何分别映射到各项复杂任务属性。

!!! example "表 1.2：复杂任务示例及其定义性特征（规划、多元专长、海量上下文、自适应方案）"
    | 任务 | 规划（Planning） | 多元专长（Diverse Expertise） | 海量上下文（Extensive Context） | 自适应方案（Adaptive Solutions） |
    |---|---|---|---|---|
    | **Web 应用开发** | 需求、设计、合规、API | 开发者、设计师、安全、数据专家 | 遗留系统、文档、工作流、标准 | 安全更新、反馈、变更 |
    | **财务报告** | 数据收集、分析、报告 | 分析师、统计学家、撰稿人、领域专家 | 市场数据、工具、标准、趋势 | 新数据源、反馈、市场变动 |
    | **报税** | 数据汇集、分析、申报、合规 | 税务顾问、分析师、法务、辖区专家 | 记录、税法、法规、结构 | 法律变更、查询、更正 |
    | **演示文稿设计** | 内容审阅、设计、交互性 | 设计师、编辑、演示专家 | 内容、受众、目标、规范 | 反馈、内容更新、格式变更 |

> **EN** Furthermore, our analysis of real world data from YCombinator reveals that 47.7% of Y Combinator startups building AI agents in 2025 are focused on the following domains: productivity (25.5%), software (18.4%), finance (15.6%), health (11.6%), and e commerce (6.8%) where planning and diverse expertise are essential. See the in-depth analysis in Chapter 14.

**中** 此外，我们对来自 YCombinator 真实世界数据的分析显示，2025 年构建 AI 智能体的 YC 初创公司中，有 **47.7%** 聚焦于以下领域——这些领域恰恰**规划与多元专长缺一不可**：生产力工具（25.5%）、软件（18.4%）、金融（15.6%）、健康（11.6%）以及电商（6.8%）。深入分析详见**第 14 章**。

> **EN** Reflecting on these patterns provides context for understanding when and why a multi-agent approach is beneficial. When tasks are complex, dynamic, and require diverse expertise, a multi-agent approach can offer the adaptability and collaborative problem-solving capabilities necessary to manage these tasks effectively. Recent research studies have also highlighted benefits of multi-agent approaches. For instance, (Du et al. 2023) find that a society of mind approach (Minsky 1986) - a theory proposing that human intelligence arises from the interaction of multiple simple agents working together - improves reasoning and factuality when multiple agents debate outcomes over multiple rounds of conversation turns. Similarly, (Liang et al. 2023) demonstrate that using multiple agents with separate roles (e.g., agents that perform a task and agents that adjudicate the quality of the task) can improve the diversity and quality of generated outcomes.

**中** 反思这些规律，能帮助我们理解多智能体方式**何时、为何**是有益的。当任务复杂、动态、且需要多元专长时，多智能体方式便能提供有效驾驭这类任务所必需的**适应性与协作式问题求解**能力。近期的研究也凸显了多智能体方式的好处。例如，（Du 等，2023）发现，一种**「心智社会（society of mind）」**方法（Minsky 1986）——该理论主张人类智能源自多个简单智能体相互作用、协同工作——在多个智能体经过多轮对话**辩论**结果时，能提升推理质量与事实准确性。类似地，（Liang 等，2023）证明，让多个智能体各司其职（例如：一类智能体执行任务、另一类智能体评判任务质量），可以提升所生成结果的**多样性与质量**。

## 📌 本节精炼总结

- **核心命题**：单个智能体能搞定「查股价」这类任务，但面对像「构建报税应用」这种横跨多领域、需反复试错的高复杂度任务时，会遭遇根本性局限。
- **四大特征是判据**：复杂任务通常具备规划、多元专长、海量上下文、自适应方案四个特征——单个特征已增加难度，多个特征的**组合**才最能凸显多智能体系统的价值。
- **海量上下文的痛点**：LLM 处理长文本时存在「中间遗忘」（lost in the middle）现象，与认知负荷理论相呼应；多智能体通过**选择性上下文供给**来缓解，只给每个智能体喂它当前任务相关的片段。
- **多元专长 = 关注点分离**：把任务拆成步骤后映射为专职智能体（UX 智能体、Android 智能体等），实现领域驱动设计，这是单一通用指令难以企及的。
- **自适应靠涌现而非预设**：动态环境下解法事先未知，需智能体基于反馈迭代推理、自我编排，确定性流水线在此失效。

## 🔍 关键概念解析

- **规划（Planning）**：将复杂任务拆解为一系列须依次完成的步骤，并规定达成目标状态所需的动作集合；概念借自机器人规划文献。
- **多元专长（Diverse Expertise）**：拆解后的不同步骤需要不同领域知识，遂映射为各具专长的专职智能体，体现「关注点分离」与领域驱动设计。
- **海量上下文（Extensive Context）与「中间遗忘」**：复杂任务需处理大量信息，但 LLM 倾向只关注文本首尾、忽略中段（Liu 等，2024），与认知负荷理论一致。
- **选择性上下文供给（Selective Context Provisioning）**：只把与某任务相关的上下文片段提供给负责该任务的智能体，以最小化认知负荷、提升表现。
- **自适应方案（Adaptive Solutions）**：动态环境中解法事先未知，须在初始规划、动作与结果之间迭代推理、实时调整，受元认知研究启发。
- **自我编排（Self-Orchestration）**：智能体带一定自主性自行组织解题流程，是应对「无法写确定性流水线」场景的关键能力。

## 💡 升华与实践

- **用「四特征」给任务做体检**：拿到一个需求时，逐一勾选它是否涉及规划、多元专长、海量上下文、自适应——勾中越多、越该考虑多智能体；只勾中一项时，单智能体加好的提示工程往往就够了。这套判据与 1.1 节的「三层复杂度阶梯」互为表里，也直接服务于后续章节的架构选型。
- **「中间遗忘」不是堆 token 能解决的**：很多人遇到长上下文表现差，第一反应是换更大窗口的模型，但本节指出问题在「注意力分布」而非「窗口大小」。真正的解法是**上下文工程**——按任务切分、只喂相关片段，这正是多智能体「选择性上下文供给」的实践价值，也呼应了**记忆（Memory）**与**编排（Orchestration）**在后续章节的核心地位。
