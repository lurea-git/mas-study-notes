# 1.4 什么是智能体 / What is an Agent?

> 原书 pp.11–15 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

!!! abstract "本节导读（This section covers）"
    - **智能体的定义**：从 Russell & Norvig 的经典「感知—行动循环」出发，扩展到生成式 AI 时代的智能体定义。
    - **四大核心能力**：推理（Reason）、行动（Act）、沟通（Communicate）、适应（Adapt）。
    - **三大核心组件**：模型（Model）、工具（Tools）、记忆（Memory）。
    - **智能体 vs. 模型**：智能体能超越文本生成，真正与世界交互。

## 📖 中英对照

> **EN** Definitions of agents vary across the AI literature, from early concepts in robotics to more recent ideas around entities driven by AI models. A good starting point is the classic work of Russell and Norvig (Russell and Norvig 2020) that define an agent as anything that perceives its environment through sensors and acts upon that environment through actuators, operating through an agent function that maps perceptions to actions. This classical definition emphasizes perception-action loops driven by logical reasoning.

**中** 在 AI 文献中，智能体的定义五花八门——从机器人学中的早期概念，到近来围绕「由 AI 模型驱动的实体」的种种构想。一个不错的起点是 Russell 与 Norvig 的经典著作（Russell and Norvig 2020），他们将**智能体（Agent）**定义为：任何能通过**传感器（sensors）**感知其环境、并通过**执行器（actuators）**作用于该环境的事物，其运作依赖一个把「感知」映射到「行动」的**智能体函数（agent function）**。这一经典定义，强调的是由逻辑推理驱动的**感知—行动循环（perception-action loop）**。

> **EN** To illustrate this classical approach, consider a robotic vacuum cleaner: it perceives its environment through sensors (detecting obstacles, dirt levels, battery status), applies logical rules (if obstacle detected, turn; if dirt detected, increase suction; if battery low, return to dock), and acts through actuators (motors for movement, suction mechanisms, brush rotation). The agent function follows predetermined logic: obstacle -> avoid, dirt -> clean, low battery -> recharge. This creates a continuous perception-action loop where each sensor reading triggers specific programmed responses.

**中** 为说明这一经典思路，不妨想想一台**扫地机器人**：它通过传感器感知环境（探测障碍物、灰尘程度、电池状态），运用逻辑规则（若探测到障碍则转向；若探测到灰尘则加大吸力；若电量过低则返回充电座），并通过执行器行动（驱动移动的马达、吸尘机构、刷子旋转）。它的智能体函数遵循预设的逻辑：障碍 → 避让，灰尘 → 清扫，低电量 → 充电。由此形成一个连续的感知—行动循环，其中每一次传感器读数都会触发特定的、被编程好的响应。

> **EN** We can build on this foundation but extend it for the generative AI era. While classical agents operate through predefined functions, generative AI agents maintain the same perception-action cycle but add sophisticated capabilities: complex reasoning powered by large language models, dynamic tool use, natural language communication, and adaptive behavior based on outcomes. These enhanced capabilities make them particularly suitable for the collaborative problem-solving we explore in this book.

**中** 我们可以在这一基础之上加以扩展，使其适配生成式 AI 时代。经典智能体靠**预定义函数**运作，而生成式 AI 智能体则保留了同样的感知—行动循环，却新增了更精妙的能力：由**大语言模型（LLM）**驱动的复杂**推理（Reasoning）**、动态的**工具（Tool）**使用、自然语言**沟通（Communicate）**，以及基于结果的**适应（Adapt）**性行为。正是这些增强的能力，使它们格外适合本书所探讨的协作式问题求解。

> **EN** For this book, we define agents as entities that can reason, act, communicate, and adapt to solve problems. Consider our NVIDIA stock price example (Task 2 from Table 1.1): an effective agent must understand the information request, reason about obtaining current stock data, take action using appropriate tools (web search or financial APIs), and adapt if the initial approach fails. This adaptation might involve trying alternative data sources or adjusting the query strategy.

**中** 在本书中，我们将智能体定义为：**能够推理、行动、沟通并适应，以求解问题的实体**。再看看英伟达股价的例子（表 1.1 中的任务 2）：一个有效的智能体必须理解这一信息诉求，对「如何获取当前股价数据」进行推理，使用恰当的工具（网页搜索或金融 API）采取行动，并在初始方案失败时进行适应。这种适应可能意味着尝试其他数据源，或者调整查询策略。

!!! note "图 1.5：智能体的核心组件"
    智能体是一种软件实体，拥有若干核心组件——一个让它得以**推理**的生成式 AI **模型（Model）**、一组让它得以**行动**的**工具（Tools）**，以及一份让它得以回忆并复用信息的**记忆（Memory）**。

### 1.4.1 核心能力 / Core Capabilities

> **EN** An agent possesses four fundamental capabilities that distinguish it from basic models or traditional programs:

**中** 智能体拥有四项基本能力，正是它们将智能体与基础模型或传统程序区别开来：

> **EN** **Reason**: Agents can synthesize new information by applying rules or logic to available context. This reasoning may be deductive, inductive, or abductive and can be driven by a Generative AI model, custom processing functions, or a combination of both. In our stock price example, reasoning involves understanding that "NVIDIA today" requires current market data, not historical information from training data.

**中** **推理（Reason）**：智能体能够通过对可用**上下文（Context）**施加规则或逻辑，来综合出新信息。这种推理可以是演绎的、归纳的或溯因的，可由生成式 AI 模型、自定义处理函数，或二者的结合来驱动。在股价的例子里，推理意味着理解「英伟达今天」需要的是当前市场数据，而非来自训练数据的历史信息。

> **EN** **Act**: Agents can take concrete actions to affect their environment or gather information. This goes beyond generating text responses - agents can execute code, call APIs, search the web, or interact with external systems. For the stock price task, acting means actually calling a financial data API or performing a web search to retrieve current pricing information.

**中** **行动（Act）**：智能体能够采取具体行动，以影响其环境或收集信息。这超越了「生成文本回复」——智能体可以执行代码、调用 API、搜索网页，或与外部系统交互。对于股价任务而言，行动意味着真正去调用某个金融数据 API，或执行一次网页搜索，以检索当前的报价信息。

> **EN** **Communicate**: Agents can effectively exchange information with users, other agents, and external systems. This includes understanding natural language inputs, formatting appropriate responses, and knowing when and how to request additional information or clarification.

**中** **沟通（Communicate）**：智能体能够与用户、其他智能体及外部系统有效地交换信息。这包括理解自然语言输入、组织恰当格式的回复，以及懂得在何时、以何种方式去请求补充信息或澄清。

> **EN** **Adapt**: Agents can modify their approach based on feedback, changing conditions, or new information. If an initial API call fails due to rate limiting, an effective agent might wait and retry, switch to an alternative data source, or adjust its approach based on the error message received.

**中** **适应（Adapt）**：智能体能够根据反馈、变化的条件或新信息来调整自己的策略。如果初次 API 调用因**限流（rate limiting）**而失败，一个有效的智能体可能会等待后重试、切换到备用数据源，或依据收到的错误信息来调整方案。

### 1.4.2 智能体如何运作 / How Agents Work

> **EN** Agents operate through a fundamental action-perception loop shown in Figure 1.6. Unlike models that generate single responses, agents work through iterative cycles—taking action, perceiving results, and adapting based on outcomes until the task is resolved. Multi-agent systems build upon this principle, with multiple agents running coordinated action-perception cycles to solve complex tasks that exceed any single agent's capabilities.

**中** 智能体通过一个基本的**行动—感知循环（action-perception loop）**运作（见图 1.6）。与只生成单次回复的模型不同，智能体以**迭代式循环**工作——采取行动、感知结果、并根据结果进行适应，直到任务被解决。多智能体系统正是建立在这一原则之上：多个智能体运行着协调一致的行动—感知循环，去解决超出任何单一智能体能力范围的复杂任务。

!!! note "图 1.6：智能体的行动—感知循环"
    智能体以迭代式循环运作：它们采取行动（例如调用一个 API），感知结果（处理返回的响应），并根据结果适应自己的策略。当成功时，智能体给出自然语言回复；当出错时，它们可能换用不同参数重试，或将局限告知用户。

> **EN** These capabilities are enabled by the three core components shown in Figure 1.5 working together:

**中** 这些能力，由图 1.5 中所示的三大核心组件协同工作来实现：

#### 1.4.2.1 模型 / Model

> **EN** The reasoning engine that enables decision-making and planning. This is typically a large language model (LLM) or large multimodal model (LMM) that can understand context, generate plans, and determine appropriate actions. The model serves as the "brain" of the agent, processing inputs and deciding what to do next.

**中** 模型是赋能决策与规划的**推理引擎**。它通常是一个**大语言模型（LLM）**或**大型多模态模型（LMM）**，能够理解上下文、生成计划并判定恰当的行动。模型充当智能体的「大脑」，负责处理输入并决定下一步该做什么。

> **EN** For agents to successfully accomplish tasks, they must reason over the task state and determine the appropriate actions to take. This core decision-making capability can be driven by generative AI models, predefined logic, or explicit human input. Besides generative AI models, agents can also make use of custom logic (e.g., logic to call an API whenever a message is received based on some heuristics), or explicit human input to drive their actions and reasoning. Implementations that intelligently combine multiple drivers—using generative AI models to reason over the task state and requesting just-in-time human input to provide feedback—can significantly enhance the quality and adaptability of agent responses.

**中** 智能体要想成功完成任务，必须对**任务状态（task state）**进行推理，并判定该采取的恰当行动。这一核心决策能力，可由生成式 AI 模型、预定义逻辑或明确的人类输入来驱动。除了生成式 AI 模型，智能体也可以借助自定义逻辑（例如：基于某些启发式规则，每当收到一条消息就调用某个 API 的逻辑），或借助明确的人类输入，来驱动其行动与推理。那些能巧妙融合多种驱动方式的实现——用生成式 AI 模型对任务状态进行推理，同时**即时（just-in-time）**地请求人类输入以提供反馈——能够显著提升智能体回复的质量与适应性。

#### 1.4.2.2 工具 / Tools

> **EN** Tools, also known as skills or plugins, are specific implementations of logic designed to carry out particular tasks. They serve as the primary method for agents to act on tasks. Tools can be grouped into two categories: general-purpose tools and domain-specific tools.

**中** **工具（Tools）**，又称技能（skills）或插件（plugins），是为执行特定任务而设计的、具体的逻辑实现。它们是智能体对任务采取行动的主要途径。工具可分为两类：**通用工具（general-purpose tools）**与**领域专用工具（domain-specific tools）**。

> **EN** General-purpose tools enable a broad range of capabilities, such as a code executor that allows agents to complete any task expressible as code, or a UI interface driver that allows agents to carry out tasks formulated as a sequence of UI interactions. In contrast, domain-specific tools are designed to address a specific task or a set of related tasks (e.g., calling a weather API with particular parameters). Providing agents with access to tools can significantly impact the range (diversity) and complexity of tasks that agents can address.

**中** 通用工具赋能广泛的能力，例如：一个**代码执行器（code executor）**能让智能体完成任何可用代码表达的任务，或一个 **UI 界面驱动器**能让智能体执行那些可表述为「一系列 UI 交互」的任务。相比之下，领域专用工具则是为处理某项特定任务或一组相关任务而设计的（例如：以特定参数调用某个天气 API）。让智能体能够使用工具，会显著影响它所能处理任务的**范围（多样性）**与复杂度。

#### 1.4.2.3 记忆 / Memory

> **EN** For agents to effectively perform tasks and improve over time, they need memory—the ability to recall and reuse information from past interactions. This enables agents to learn from experience and apply lessons to future tasks.

**中** 要让智能体有效执行任务并随时间不断改进，它们需要**记忆（Memory）**——即从过往交互中回忆并复用信息的能力。这使智能体得以从经验中学习，并将所得的教训应用于未来的任务。

> **EN** **Short-Term Memory** acts as working memory for the current task, tracking recent actions, conversation history, and temporary information needed to complete the immediate objective. In multi-agent systems, short-term memory often includes shared context so agents can coordinate effectively.

**中** **短期记忆（Short-Term Memory）**充当当前任务的**工作记忆（working memory）**，跟踪近期的行动、对话历史，以及完成眼前目标所需的临时信息。在多智能体系统中，短期记忆通常会包含**共享上下文（shared context）**，以便各智能体能有效协调。

> **EN** **Long-Term Memory** stores accumulated knowledge, successful strategies, and learned patterns that persist across different tasks and sessions. This allows agents to build expertise over time and apply past experience to new situations.

**中** **长期记忆（Long-Term Memory）**存储累积的知识、成功的策略，以及跨越不同任务与会话而持续存在的、习得的模式。这让智能体得以随时间积累专长，并将过往经验应用于新的情境。

> **EN** Beyond these temporal distinctions, memory systems also differ in who controls them. **Application-managed memory** is controlled by the developer—information is stored and retrieved automatically by the application code based on predefined strategies. **Agent-managed memory** gives agents direct control—they explicitly decide what to store, when to retrieve information, and how to organize their knowledge base through tools. This distinction between application-controlled and agent-controlled memory proves important when building agents that need to actively curate their own knowledge. We explore these memory architectures and the tradeoffs between them in Section 4.8.

**中** 除了上述「时间维度」的区分，记忆系统还可按「由谁掌控」来区分。**应用托管记忆（Application-managed memory）**由开发者掌控——信息由应用代码依据预定义的策略自动存取。**智能体托管记忆（Agent-managed memory）**则把控制权直接交给智能体——它们通过工具明确决定存什么、何时取信息、以及如何组织自己的知识库。这一「应用掌控」与「智能体掌控」之分，在构建那些需要主动**策展（curate）**自身知识的智能体时尤为重要。我们将在第 4.8 节探讨这些记忆架构及它们之间的取舍。

> **EN** These components work together in a continuous cycle: the model reasons about the current state and determines what action to take, selects and uses appropriate tools to execute that action, observes the results, updates its memory with new information, and adapts its approach for the next step.

**中** 这些组件在一个连续的循环中协同工作：模型对当前状态进行推理并判定该采取何种行动，选择并使用恰当的工具来执行该行动，观察结果，用新信息更新其记忆，再为下一步调整自己的策略。

!!! info "对话式编程（Conversational Programming）"
    上述行动—感知循环引出了一个实践性的问题：我们该如何在代码中实现这种「迭代式推理与行动」？

    一种强有力的思路是**对话式编程（conversational programming）**：把智能体循环中的每一步——推理、行动、处理结果——都表示为一段对话中的**消息（messages）**。这与**经过对话微调（chat-fine-tuned）的模型**天然契合，因为这类模型本就是为处理对话历史、并生成切合上下文的回复而设计的。

    这一范式让智能体能够把自然语言交互与代码执行、API 调用等具体行动无缝融合，并构成了诸如 AutoGen（Wu et al. 2023）这类多智能体框架的基础——在 AutoGen 中，智能体通过**消息传递（message passing）**进行协调，这一模式我们将在后续章节详细探讨。

### 1.4.3 智能体 vs. 模型：一个清晰的区分 / Agent vs. Model: A Clear Distinction

> **EN** While both agents and models can process natural language and generate responses, agents differ fundamentally in their ability to interact with the world beyond text generation:

**中** 尽管智能体与模型都能处理自然语言并生成回复，但智能体在一项能力上有着根本性的不同：它能在「文本生成」之外，与世界进行交互——

> **EN** - Models excel at text processing, analysis, and generation based on their training data
> - Agents can take actions, use tools, maintain context across interactions, and adapt their behavior based on results

**中**

- **模型**擅长基于其训练数据进行文本处理、分析与生成。
- **智能体**则能采取行动、使用工具、跨多次交互维持上下文，并根据结果调整自身行为。

> **EN** Our NVIDIA stock price example (Task 2 from Table 1.1) perfectly illustrates this distinction: a model might generate a plausible-sounding but potentially incorrect stock price based on its training data, while an agent would recognize the need for current information, use appropriate tools to fetch real-time data, and provide an accurate, up-to-date response. This ability to move beyond text generation into action-taking and adaptation is what makes agents powerful tools for addressing complex, real-world tasks that require more than just information synthesis.

**中** 英伟达股价的例子（表 1.1 中的任务 2）完美地说明了这一区分：模型可能会基于训练数据，生成一个**听起来合理但很可能是错的**股价（即**幻觉（Hallucination）**），而智能体则会意识到「需要当前信息」，使用恰当的工具去获取实时数据，并给出一个准确、最新的回复。正是这种「超越文本生成、迈向采取行动与适应」的能力，使智能体成为攻克复杂现实任务的有力工具——这些任务所需要的，远不止于信息的综合。

## 📌 本节精炼总结

- **从经典到生成式**：Russell & Norvig 把智能体定义为「通过传感器感知、通过执行器行动」的感知—行动循环实体（如扫地机器人按固定规则运作）。生成式 AI 智能体保留这一循环，但把驱动力换成了 LLM 的复杂推理与动态工具使用。
- **本书的智能体定义**：能**推理、行动、沟通、适应**以求解问题的实体。这四大核心能力是区分智能体与「基础模型 / 传统程序」的分水岭。
- **三大核心组件**：模型（推理的「大脑」）、工具（行动的手段，分通用与领域专用）、记忆（短期/长期、应用托管/智能体托管）。三者在「推理 → 选工具行动 → 观察 → 更新记忆 → 适应」的连续循环中协同。
- **行动—感知循环**是智能体的运作本质，也是多智能体系统的构件——多个智能体各自运行协调的循环。
- **智能体 ≠ 模型**：模型只能基于训练数据生成文本（可能幻觉），智能体能识别「需实时信息」、调工具取数、给出准确回复。

## 🔍 关键概念解析

- **感知—行动循环（Perception-Action Loop）**：源自经典 AI / 机器人学的核心范式——感知环境 → 经智能体函数映射 → 作用于环境。生成式 AI 智能体把「固定规则的映射」升级为「LLM 驱动的动态推理」，是理解智能体「迭代而非一次性」本质的钥匙。
- **四大能力（Reason / Act / Communicate / Adapt）**：推理=对上下文施加逻辑产生新信息；行动=执行代码/调 API/搜索等真实操作；沟通=与用户、其他智能体、外部系统交换信息；适应=据反馈或错误调整策略（如限流后重试或换源）。
- **三组件（Model / Tools / Memory）**：模型是「大脑」（也可由预定义逻辑或人类输入驱动）；工具分通用（代码执行器、UI 驱动器）与领域专用（特定 API）；记忆按时间分短期/长期、按掌控者分应用托管/智能体托管。
- **对话式编程（Conversational Programming）**：把推理、行动、结果都表示为对话消息，契合 chat 微调模型，并构成 AutoGen 等「消息传递」式多智能体框架的基础。

## 💡 升华与实践

- **用「四大能力」自检你的系统是不是真智能体**：很多号称「Agent」的产品其实只做了「推理 + 一次行动」，缺了**适应**（出错就直接报错、不会重试或换路）。当你设计系统时，刻意为「失败后怎么办」留出适应路径（重试、降级、换源、求助于人），往往才是智能体可靠性的分水岭——这也呼应了第 4 章的执行循环与第 11 章的优化。
- **记忆的「掌控权」是一个被低估的架构决策**：先想清楚哪些信息该由**应用代码**按固定策略自动存取（可控、可审计），哪些该交给**智能体自行策展**（灵活、但需防止其污染知识库）。在多智能体场景里，短期记忆里的「共享上下文」更是协调成败的关键——这部分的取舍详见第 4.8 节。
