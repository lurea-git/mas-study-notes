# 1.2 生成式 AI 入门 / A Primer on Generative AI

> 原书 pp.5–6 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

## 📖 中英对照

> **EN** Generative models are a subset of deep neural networks skilled at identifying complex patterns within datasets, enabling them to generate new, similar data points. These models are distinct from discriminative models, which focus on differentiating between data types or classifying them. Generative models can be trained on data from various modalities. For instance, models trained on written text in human languages, such as the GPT series, are known as Large Language Models (LLMs); those trained on images, like the DALL-E series, are termed Image Generation Models (IGMs); and models trained on both, such as GPT4-V, are often referred to as Large Multimodal Models (LMMs). This book will concentrate on Generative Models that generate text output, including both large language models and large multimodal models.

**中** 生成式模型是深度神经网络的一个子集，擅长识别数据集中的复杂模式，从而能够生成新的、与原数据相似的数据点。它们有别于**判别式模型（discriminative models）**——后者专注于区分数据类型或对其进行分类。生成式模型可以在多种模态（modality）的数据上训练。例如，用人类语言的书面文本训练出来的模型（如 GPT 系列）被称为**大语言模型（LLM）**；用图像训练的（如 DALL-E 系列）被称为**图像生成模型（Image Generation Models, IGMs）**；而两者皆用的（如 GPT4-V）则常被称作**大型多模态模型（Large Multimodal Models, LMMs）**。本书将聚焦于**生成文本输出**的生成式模型，既包括大语言模型，也包括大型多模态模型。

> **EN** The fundamental concept for training generative models is relatively simple. In the case of LLMs, these models are trained to predict the next word in a sequence or to fill in blanks for masked or hidden sections of text - aka sequence prediction. By applying this training objective to a sufficiently large dataset, the models learn representations of the world as depicted through text. In turn, the models can leverage these representations in generating text that is coherent, relevant, and contextually appropriate.

**中** 训练生成式模型的基本理念其实相当简单。以 LLM 为例，这类模型被训练来**预测序列中的下一个词**，或者**填补文本中被遮蔽（masked）或隐藏部分的空缺**——也就是所谓的**序列预测（sequence prediction）**。把这一训练目标施加到足够大的数据集上，模型便学到了「以文本所描绘的方式」对世界的表征（representation）。反过来，模型又可以利用这些表征，去生成连贯、相关、且符合上下文（Context）的文本。

> **EN** To apply these models to solve tasks, early efforts focused on framing multiple tasks as sequence prediction problems. For example, to classify text, a description of the classification problem is provided, followed by a list of labels and a prompt asking, "<problem> <labels> Which of the provided labels is the correct class?". Similarly, to summarize a given passage, given a prompt structured as "<passage> The summary of the passage above is ..", the model is induced to generate a summary of the passage. It turns out that framing tasks as sequence prediction problems allows the models to leverage knowledge gained during training to perform a wide range of tasks (e.g., language translation, sentiment analysis, question answering, dialogue generation, named entity recognition, syntax parsing, code synthesis, paraphrasing, grammar correction etc.) beyond their initial training objectives.

**中** 为了让这些模型去解决任务，早期的努力集中在**把各类任务都构造成序列预测问题**。例如，要做文本分类，就先给出对分类问题的描述，再附上标签列表，并以这样的提示词（Prompt）发问：「`<问题> <标签> 在所提供的标签中，哪一个是正确的类别？`」。同样，要概括一段文字，给出形如「`<段落> 上面这段话的摘要是……`」结构的提示词，就能诱导模型生成该段落的摘要。事实证明，把任务构造为序列预测问题，能让模型调用训练中习得的知识，去完成远超其初始训练目标的广泛任务（例如：语言翻译、情感分析、问答、对话生成、命名实体识别、句法解析、代码合成、改写、语法纠错等等）。

> **EN** This background is important to understand the capabilities and limitations of these models when applied to complex tasks. For example, the reasoning capabilities observed in these models (e.g. 2 apples + 10 apples = 12 apples) are often limited to scenarios well represented in training data, with failures to inherently generalize to rare or unseen scenarios (e.g. solving linear equations in base 3).

**中** 理解这一背景，对于看清这些模型在应对复杂任务时的**能力与局限**很重要。举例来说，人们在这些模型身上观察到的**推理（Reasoning）**能力（比如「2 个苹果 + 10 个苹果 = 12 个苹果」），往往局限于训练数据中充分出现过的场景；一旦遇到罕见或未见过的情形（例如**在三进制下求解线性方程**），它们就难以从本质上泛化、从而失败。

> **EN** The practice of creating sequences that increase the likelihood of successfully completing a task is known as prompt engineering. Techniques such as few-shot prompting (Brown et al. 2020), where examples of the task and solution are included in the sequence, chain-of-thought prompting (J. Wei et al. 2022), where examples of tasks broken down into solution steps are included, and ReAct prompting (Yao et al. 2022), which combines reasoning and acting in language models, have become leading prompt engineering approaches. Beyond prompt engineering, fine-tuning models on task-specific instruction data and explicitly collected human feedback data (Ouyang et al. 2022) have proven to enhance model alignment - efforts aimed at ensuring that generated outputs align with human intentions, preferences, and values.

**中** 通过精心构造序列来提高任务成功完成几率的做法，被称为**提示词工程（prompt engineering）**。一些技术已成为主流的提示词工程手段，例如：**少样本提示（few-shot prompting）**（Brown 等，2020），即在序列中加入「任务—解答」的示例；**思维链提示（chain-of-thought prompting）**（J. Wei 等，2022），即加入「把任务拆解为求解步骤」的示例；以及 **ReAct 提示**（Yao 等，2022），它在语言模型中把推理（Reasoning）与行动（acting）结合起来。除了提示词工程之外，用任务专属的指令数据、以及显式收集的人类反馈数据来对模型做**微调（fine-tuning）**（Ouyang 等，2022），也被证明能增强模型的**对齐（alignment）**——也就是设法确保模型生成的输出契合人类的意图、偏好与价值观。

> **EN** Finally, while LLMs can be instructed to generate text sequences that solve tasks, the amount of text they can process at a time is fixed, constrained by what is known as the context window. The context window size defines the maximum number of tokens (words or word pieces) the model can handle in a single input and output sequence. This limit is dictated by the model's architecture, particularly its computational and memory constraints. Understanding the context window is crucial for developers as it affects how input data should be structured and how tasks should be framed. Strategies like truncation, sliding window techniques, summarization, chunking, and optimized prompt engineering are essential to operate effectively within these constraints, maximizing the model's potential in various applications while balancing computational resources.

**中** 最后，尽管可以指示 LLM 生成解决任务的文本序列，但它一次能处理的文本量是固定的，受所谓**上下文窗口（context window）**的约束。上下文窗口的大小，定义了模型在单次输入与输出序列中所能处理的 token（词或词片）的最大数量。这一上限由模型的架构决定，尤其受其计算与内存的限制。理解上下文窗口对开发者至关重要，因为它影响着输入数据该如何组织、任务该如何构造。诸如**截断（truncation）、滑动窗口、摘要、分块（chunking）以及优化的提示词工程**等策略，对于在这些约束内高效运作不可或缺——它们能在各类应用中最大化模型潜力，同时平衡计算资源。

### 1.2.1 获取生成式 AI 模型的访问权 / Getting Access to Generative AI Models

> **EN** State-of-the-art models like GPT-4 or Claude are primarily accessible through cloud-based APIs due to their computational requirements and proprietary nature. Model providers including OpenAI, Anthropic, Google, and Microsoft Azure offer API-level access through software development kits (SDKs). The typical workflow involves creating a developer account, configuring billing (most providers offer usage-based pricing with free tiers), and generating API keys for authentication.

**中** GPT-4、Claude 这样的前沿模型，由于其计算需求和专有（proprietary）性质，主要通过**基于云的 API** 来访问。包括 OpenAI、Anthropic、Google 与 Microsoft Azure 在内的模型提供方，都通过软件开发工具包（SDK）提供 API 级别的访问。典型的工作流（Workflow）包括：创建一个开发者账号、配置计费（多数提供方采用按用量计费、并带有免费额度），以及生成用于身份验证的 **API 密钥**。

> **EN** Throughout this book, we standardize on the OpenAI API specification for a pragmatic reason: it has emerged as a de facto standard adopted across multiple providers. The OpenAI SDK natively supports both OpenAI's services and Azure OpenAI—Microsoft's managed enterprise deployment of OpenAI models that offers additional security, compliance, and regional availability guarantees. This standardization means code written for OpenAI's API can work with minimal changes across providers like Together AI, Anyscale, and even local model deployments.

**中** 本书通篇统一采用 **OpenAI API 规范**，出于一个务实的理由：它已成为被多家提供方所采纳的**事实标准（de facto standard）**。OpenAI 的 SDK 原生支持 OpenAI 自家的服务，也支持 Azure OpenAI——即微软对 OpenAI 模型所做的、面向企业的托管部署，它额外提供安全性、合规性与区域可用性方面的保障。这种标准化意味着：为 OpenAI API 编写的代码，只需极小的改动，便能在 Together AI、Anyscale 等提供方、乃至本地部署的模型上运行。

> **EN** For local development and privacy-sensitive applications, tools like vLLM (vLLM Team 2023) enable self-hosting of open-source models while maintaining OpenAI API compatibility. This architectural pattern—where different providers conform to a common API specification—allows the multi-agent systems we build to remain agnostic to the underlying model provider, whether cloud-based or locally deployed.

**中** 对于本地开发以及对隐私敏感的应用，像 **vLLM**（vLLM Team 2023）这样的工具，能够在**自托管（self-hosting）**开源模型的同时，保持与 OpenAI API 的兼容。这种架构模式——不同提供方都遵循同一套通用的 API 规范——使得我们所构建的多智能体系统，能够对底层的模型提供方保持「无感知（agnostic）」：无论它部署在云端还是本地。

!!! info "为何选 OpenAI API 规范作为标准（设计取舍）"
    选择 OpenAI 规范并非因为它「最好」，而是因为它已成为**跨提供方的通用接口**。好处是代码可移植、生态成熟；代价是被绑定到某一套接口约定上。在自己的项目中，建议把模型调用封装在一层适配器（adapter）之后，以便日后无痛切换底层提供方。

## 📌 本节精炼总结

- **生成 vs 判别**：生成式模型擅长「捕捉模式并生成相似新数据」，区别于只做区分/分类的判别式模型；按训练模态分为 LLM（文本）、IGM（图像）、LMM（多模态），本书聚焦「生成文本」的 LLM 与 LMM。
- **训练原理极简**：核心就是**序列预测**（预测下一个词 / 填空）。在足够大的数据上反复训练，模型便习得对世界的文本表征，进而生成连贯且贴合上下文的文本。
- **万能套路是「把任务变成序列预测」**：分类、摘要、翻译、问答、代码生成等都能用统一的提示词框架解决——这正是 LLM 通用性的来源，也埋下了它的局限。
- **能力有边界**：推理只在训练充分覆盖的场景下可靠，罕见/未见情形会失效（如三进制解方程）；调教手段有提示词工程（少样本、思维链、ReAct）与微调/对齐。
- **上下文窗口是硬约束**：一次能处理的 token 数有上限，需用截断、滑动窗口、摘要、分块等策略应对——这是后续「记忆（Memory）」与上下文管理的根本动因。

## 🔍 关键概念解析

- **序列预测（Sequence Prediction）**：LLM 的根本训练目标——预测下一个 token 或填补被遮蔽的文本。一切看似高级的能力，底层都建立在这个简单目标之上。
- **提示词工程（Prompt Engineering）**：通过构造输入序列提高任务成功率的技艺。三种主流范式：少样本（给示例）、思维链（给分步推理示例）、ReAct（推理 + 行动结合）——ReAct 是后续智能体执行循环的直接思想来源。
- **微调与对齐（Fine-tuning & Alignment）**：用指令数据和人类反馈数据继续训练模型，使其输出契合人类意图、偏好与价值观；微调是提示词工程之外更深一层的能力塑造手段。
- **上下文窗口（Context Window）**：模型单次输入 + 输出可处理的最大 token 数，由架构与算力/内存决定。它直接决定了「能塞多少信息进去」，是工程上绕不开的约束。
- **幻觉（Hallucination）的根源**：本节其实道出了上一节「幻觉」的成因——模型只是在做序列预测、依赖训练表征，对训练未充分覆盖的内容会「一本正经地编造」。

## 💡 升华与实践

- **从「序列预测」反推工程直觉**：既然模型本质是序列预测器，那么它的所有行为（包括幻觉、推理失败）都不是 bug 而是机制使然。这意味着真正的杠杆在于**怎么组织喂进去的上下文**——这正是后续章节「工具（Tool）调用、记忆、检索增强」的共同出发点。把 LLM 当成「给定上下文做下一步预测」的引擎，而非「无所不知的大脑」，能避免大量过度设计。
- **上下文窗口约束直接塑造架构选择**：因为窗口有限，单个 LLM 无法把一个大型多步任务的全部信息一次性装下——这从工程层面解释了「为何需要多智能体与编排」：把任务拆给多个智能体、各自只携带必要上下文，本身就是对窗口约束的一种应对。同时，统一到 OpenAI API 规范、并在调用外包一层适配器，是让后续多智能体代码可移植、可换模型的实用做法。
