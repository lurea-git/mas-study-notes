# 1.8 构建你的第一个多智能体系统 / Building Your First MAS

> 原书 pp.23–27 · Part I › 第1章 Understanding Multi-Agent Systems
{ .locator }

!!! abstract "本节导读（This section covers）"
    - **一次成型的环境搭建**：用虚拟环境隔离依赖，安装 `picoagents`，全书示例复用同一套环境。
    - **从单体到协作**：分四步构建「诗人—评审」系统——导入与模型客户端、创建第一个智能体、添加评审智能体、轮询编排。
    - **轮询编排（Round-Robin）+ 终止条件**：让两个智能体轮流对话、迭代改进，直到满足终止条件。
    - **可视化**：用一行 `serve()` 启动 Web UI，实时观察智能体协作与调试。

## 📖 中英对照

> **EN** Oh boy! If you have read this far, you are probably excited to get your hands dirty and start building your first agent. Starting in Chapter 4, we will collaboratively build a multi-agent library called picoagents from scratch.

**中** 哎呀！如果你读到了这里，那你多半已经迫不及待想亲自动手、构建自己的第一个智能体（Agent）了。从第 4 章开始，我们将一起从零构建一个名为 **picoagents** 的多智能体（Multi-Agent System）库。

> **EN** As a quick sneak peek, let us take a look at some of the functionality we will build and also use this as an opportunity to run your first multiagent application by creating a simple poet-critic collaboration system step by step. We will define two agents - a poet that writes haikus and a critic that provides feedback on the quality of poems. The idea is that feedback from the critic can iteratively improve the poet's output.

**中** 作为先睹为快，让我们瞧瞧后续将要构建的部分功能，并借此机会——通过逐步搭建一个简单的「诗人—评审」协作系统——来运行你的第一个多智能体应用。我们会定义两个智能体：一个负责写俳句的**诗人（poet）**，以及一个负责对诗歌质量给出反馈的**评审智能体（Critic Agent）**。其思路在于：评审给出的反馈可以**迭代地**改进诗人的产出。

### 1.8.1 环境搭建 / Environment Setup

> **EN** The first thing we will need to do before we write and run any code is to ensure we have our python environment setup correctly. Luckily, we only need to do this once and can reuse the same environment for all the examples in this book.

**中** 在编写和运行任何代码之前，我们要做的第一件事，是确保 Python 环境配置正确。幸运的是，这件事只需做一次，全书所有示例都能复用同一套环境。

> **EN** I always recommend using a virtual environment to manage dependencies - this means we want to ensure that we install the right version of python that we need, and that all the libraries we install are isolated from other projects on the same machine. You can create one using venv (built-in with Python) or conda if you prefer. Here, we'll use venv for simplicity.

**中** 我始终建议使用**虚拟环境（virtual environment）**来管理依赖——也就是说，我们既要确保安装到所需的正确 Python 版本，又要让安装的所有库与同一台机器上的其他项目相互隔离。你可以用 `venv`（Python 内置）或者 `conda`（如果你更习惯的话）来创建虚拟环境。这里为了简单起见，我们使用 `venv`。

下面的命令创建并激活一个虚拟环境，然后从 PyPI 安装 `picoagents`：

```bash
# 创建并激活虚拟环境
python -m venv multiagent_env
source multiagent_env/bin/activate
# Windows 上：multiagent_env\Scripts\activate

pip install picoagents  # 从 PyPI 安装
```

### 1.8.2 第 1 步：导入与模型设置 / Step 1: Import and Model Setup

> **EN** Let's start with the essential imports ( Agent and OpenAIChatCompletionClient classes).

**中** 让我们从必要的导入开始（`Agent` 与 `OpenAIChatCompletionClient` 两个类）。

下面导入核心类，为后续构建做准备：

```python
import asyncio
from picoagents import Agent
from picoagents.llm import OpenAIChatCompletionClient
import os
```

> **EN** Now, we need to setup our language model client. Here, we will use OpenAI's GPT-4.1-mini model via the OpenAIChatCompletionClient class. We can also use other model clients such as AzureOpenAIChatCompletionClient if we want to use Azure OpenAI service - or really any other model client that conforms to the expected interface.

**中** 接下来，我们需要配置语言模型客户端。这里我们通过 `OpenAIChatCompletionClient` 类来使用 OpenAI 的 GPT-4.1-mini 模型。如果想用 Azure OpenAI 服务，也可以换用 `AzureOpenAIChatCompletionClient` 这样的其他**模型客户端（Model Client）**——实际上，任何符合预期接口的模型客户端都可以。

下面创建模型客户端，指定模型名称并从环境变量读取 API 密钥：

```python
# 配置语言模型客户端
client = OpenAIChatCompletionClient(
    model="gpt-4.1-mini",
    api_key=os.getenv("OPENAI_API_KEY")
)
```

> **EN** Note that you will need to either pass in your API key directly or set it as an environment variable named OPENAI_API_KEY (recommended).

**中** 请注意，你需要**直接传入 API 密钥**，或将其设置为名为 `OPENAI_API_KEY` 的环境变量（推荐后者）。

### 1.8.3 第 2 步：创建你的第一个智能体 / Step 2: Create Your First Agent

> **EN** Next, let's create a single agent with a rather simple task - generate a haiku (a poem with a 5-7-5 syllable structure):

**中** 接下来，让我们创建一个任务相当简单的单一智能体——生成一首**俳句（haiku，一种 5-7-5 音节结构的短诗）**：

下面定义诗人智能体，通过 `instructions` 设定其角色：

```python
# 创建一个写俳句的诗人
poet = Agent(
    name="poet",
    description="Haiku poet.",
    instructions="You are a haiku poet.",
    model_client=client
)
```

> **EN** While we are building up towards a multi-agent system, it is always a good idea to test each component as you build it. Let's test our poet agent:

**中** 在我们一步步搭建多智能体系统的过程中，每构建一个组件就测试一下，总是个好习惯。让我们测试一下诗人智能体：

下面用 `asyncio` 异步调用 `run()` 方法测试诗人：

```python
# 测试诗人
async def test_poet():
    response = await poet.run("Write a haiku about cherry blossoms in spring")
    print(f"Poet says: {response}")

asyncio.run(test_poet())
```

> **EN** Running this code produces output similar to:

**中** 运行这段代码会产生类似如下的输出：

```text
[user] 12:09:14 | Write a haiku about cherry blossoms in spring
[poet] 12:09:16 | Petals softly fall,
Whispers drift on warm spring breeze,
Life wakes in colors.
[usage] duration: 2.0s, tokens: in:26, out:20 | finish: stop
```

> **EN** The output shows the conversation history (user request and agent response) followed by usage statistics. The run() method waits for the complete response before returning. For real-time updates as the agent works, you can use run_stream() instead—we'll explore streaming in detail in Chapter 4.

**中** 输出展示了对话历史（用户请求与智能体回复），随后是用量统计。`run()` 方法会等到完整回复生成后才返回。如果想在智能体工作时获得实时更新，可以改用 `run_stream()`——我们将在第 4 章详细探讨**流式（streaming）**输出。

### 1.8.4 第 3 步：添加评审智能体 / Step 3: Add a Critic Agent

> **EN** Let's create a poetry critic to provide feedback:

**中** 让我们创建一个诗歌评审智能体来提供反馈：

下面定义评审智能体，其指令要求给出 2-3 条可操作的改进建议，满意时回复 `APPROVED`：

```python
# 创建一个诗歌评审
critic = Agent(
    name="critic",
    description="Poetry critic who provides constructive feedback on haikus.",
    instructions="You are a haiku critic. \
When you see a haiku, provide 2-3 specific, actionable \
suggestions for improvement. . Be constructive and brief. \
If satisfied with the haiku, respond with 'APPROVED'",
    model_client=client
)
```

> **EN** Similarly, we can also test our critic agent:

**中** 同样地，我们也可以测试评审智能体：

下面构造一首俳句，请评审智能体给出点评：

```python
# 测试评审
async def test_critic():
    haiku = ("Cherry blossoms fall\n"
             "Petals dancing in spring breeze\n"
             "Nature's gentle song")
    response = await critic.run(f"Please critique this haiku: {haiku}")
    print(f"Critic says: {response}")

asyncio.run(test_critic())
```

### 1.8.5 第 4 步：轮询编排 / Step 4: Round-Robin Orchestration

> **EN** Now for the exciting part - let's make them collaborate using round-robin orchestration (a simple pattern where agents address tasks by taking turns in a shared conversation until a termination condition is met):

**中** 现在到了激动人心的部分——让我们用**轮询编排（Round-Robin Orchestration）**让它们协作起来。轮询是一种简单的模式：智能体们在一个**共享对话**中**轮流（轮询）**处理任务，直到满足某个**终止条件（Termination）**为止。

下面导入编排器与两种终止条件，并用「或」组合成复合终止条件（消息数达上限，或出现 `APPROVED`）：

```python
from picoagents.orchestration import RoundRobinOrchestrator
from picoagents.termination import MaxMessageTermination, TextMentionTermination

# 创建终止条件
termination = (MaxMessageTermination(max_messages=8) |
               TextMentionTermination(text="APPROVED"))
```

下面创建编排器（Orchestrator），把诗人和评审纳入轮询、设定终止条件和最大迭代次数：

```python
# 创建编排器
orchestrator = RoundRobinOrchestrator(
    agents=[poet, critic],
    termination=termination,
    max_iterations=4
)
```

> **EN** Now, lets run the orchestrator with a task:

**中** 现在，让我们带着一个任务来运行编排器：

下面以流式方式运行编排，逐条打印协作过程中的消息：

```python
# 运行编排
async def run_orchestration():
    task = "Write a haiku about cherry blossoms in spring"
    stream = orchestrator.run_stream(task)
    async for message in stream:
        print(f"{message}")

asyncio.run(run_orchestration())
```

> **EN** The RoundRobinOrchestrator manages a turn-taking loop, while termination conditions ensure the conversation concludes appropriately - here either reaching the maximum number of messages or the critic approving the haiku with a specific text mentioned.

**中** `RoundRobinOrchestrator` 负责管理**轮流对话的循环**，而终止条件则确保对话能恰当地结束——这里要么是消息数达到上限，要么是评审通过俳句并提及特定文本（即 `APPROVED`）。

> **EN** The output of the code above looks like the following:

**中** 上述代码的输出形如下面这样：

```text
  Task: Write a haiku about cherry blossoms in spring
  Poet and Critic collaboration:

[user]: 22:58:25
==================================================
Write a haiku about cherry blossoms in spring

[poet]: 22:58:27
==================================================
Petals drift like dreams,
Whispers of a fleeting past,
Spring's soft blush unfolds.

[critic]: 22:58:28
==================================================
1. Consider incorporating a more vivid description of the cherry
blossoms to strengthen the imagery—what do they look or smell like?...
APPROVED

  RoundRobinOrchestrator: duration: 3.6s, tokens: in:232, out:121,
calls: 2 . Stop reason: Text mention found: 'APPROVED'
```

> **EN** Congratulations - you just built and ran your first multi-agent app!

**中** 恭喜——你刚刚构建并运行了自己的第一个多智能体应用！

!!! tip "可运行代码：第一个多智能体系统（Working Code）"
    这个俳句系统的完整可运行示例位于 `examples/orchestration`。用 `python round-robin.py` 运行它，或加上 `--web` 标志来启动 Web UI。

### 1.8.6 可视化你的多智能体系统 / Visualizing Your Multi-Agent System

> **EN** Watching agents collaborate through console output is helpful, but seeing the interaction visually makes debugging and understanding much easier. PicoAgents includes a web interface that lets you interact with your multi-agent system through a browser.

**中** 通过控制台输出来观察智能体协作固然有帮助，但**以可视化方式**查看交互，会让调试与理解都轻松得多。PicoAgents 内置了一个 Web 界面，让你能通过浏览器与多智能体系统交互。

> **EN** To launch the haiku system with a web interface, wrap the orchestrator with the serve() function:

**中** 要带 Web 界面启动这个俳句系统，只需用 `serve()` 函数把编排器包起来：

下面用一行 `serve()` 启动 Web 服务，自动在浏览器中打开界面：

```python
from picoagents.webui import serve

# 使用上面创建的编排器
serve(entities=[orchestrator], port=8070, auto_open=True)
```

> **EN** This single line starts a web server with a complete interface where you can see the conversation unfold between the poet and critic agents, inspect individual messages, and explore the orchestration pattern in real time (Figure 1.9).

**中** 这一行代码就能启动一个带完整界面的 Web 服务器，你可以在其中看到诗人与评审智能体之间的对话逐步展开、检视单条消息、并实时探索编排模式（见图 1.9）。

> **EN** The Web UI provides several useful features: view message history between agents, inspect tool calls and responses, monitor termination conditions, and debug multi-agent interactions. We will explore how to build similar web interfaces that integrate agents and orchestrators from scratch in Chapter 8.

**中** 这个 Web UI 提供了若干实用功能：查看智能体之间的消息历史、检视**工具（Tool）**调用及其响应、监控终止条件，以及调试多智能体交互。我们将在第 8 章探索如何从零构建类似的、集成了智能体与编排器的 Web 界面。

!!! note "图 1.9：PicoAgents Web UI"
    Web UI 展示了带有诗人与评审智能体的轮询编排器。界面呈现了参与的智能体、终止条件、对话流程，以及一个用于检视智能体交互的调试面板。

> **EN** Depending on your level of expertise with AI models, you might have questions - how is the Agent class implemented? How does the RoundRobinOrchestrator work? What is a model_client ? How do termination conditions work? Don't worry - we will explore all these components - we will build them up from scratch in chapter Chapter 4 and subsequent chapters.

**中** 视你对 AI 模型的熟悉程度而定，你可能会有些疑问——`Agent` 类是怎么实现的？`RoundRobinOrchestrator` 是如何工作的？`model_client` 又是什么？终止条件是怎样运作的？别担心——所有这些组件我们都会逐一探索，并在第 4 章及后续章节中从零把它们构建出来。

## 📌 本节精炼总结

- **环境一次搭好、全书复用**：用 `venv` 隔离依赖、装好 `picoagents`，避免与其他项目互相干扰。
- **「先单体、再协作」的渐进式构建**：先做诗人单体并单测，再加评审单体并单测，最后用编排器让两者协作——每加一个组件就测一次。
- **轮询编排 = 轮流对话 + 终止条件**：`RoundRobinOrchestrator` 让智能体在共享对话里轮流发言，复合终止条件（消息上限 **或** 出现 `APPROVED`）保证对话适时收尾。
- **可视化只需一行**：`serve()` 即可启动 Web UI，把控制台日志变成可交互、可调试的图形界面。
- **这是「先尝后建」的预览**：所有底层组件（Agent、编排器、模型客户端、终止条件）将在第 4 章起从零实现。

## 🔍 关键概念解析

- **轮询（Round-Robin）**：最简单的编排模式——智能体在共享对话里按固定顺序**轮流发言**，一轮接一轮，直到触发终止条件。本例中顺序固定为「诗人 → 评审 → 诗人 …」，构成「产出—反馈—改进」的迭代回路。
- **评审智能体（Critic Agent）**：专门对另一个智能体的产出给出**建设性反馈**的角色。它把「自我评估」外置成一个独立视角，是「生成者—评审者」协作模式的核心，能驱动迭代改进。
- **终止条件（Termination）**：决定多智能体对话**何时停止**的规则，避免无限循环。本例用 `MaxMessageTermination`（消息数上限，兜底防失控）与 `TextMentionTermination`（出现 `APPROVED` 即停，目标达成即收）通过 `|` 组合为「任一满足即终止」。
- **模型客户端（Model Client）**：智能体与底层大语言模型（LLM）之间的统一接口适配层。只要符合预期接口，OpenAI、Azure OpenAI 等不同后端可以互换，业务代码无需改动。
- **编排（Orchestration）**：协调多个智能体「谁在何时做什么」的控制逻辑。编排器（Orchestrator）管理对话的轮转循环，并据终止条件决定何时结束。

## 💡 升华与实践

- **把「单测」当成多智能体的安全网**：本节每加一个智能体就立即用 `run()` 单独验证一次，这种习惯在系统变复杂后尤为关键——一旦协作出错，你能迅速定位是「某个智能体本身有问题」还是「编排/终止逻辑有问题」，而不必在一团乱麻的多方对话里大海捞针。
- **终止条件要「双保险」**：实战中务必像本例一样，把「目标达成型」条件（如 `APPROVED`）与「兜底上限型」条件（如 `MaxMessageTermination`）组合使用。只靠前者，模型若始终不输出约定文本就会无限循环、烧光预算；只靠后者，则可能在质量达标前就被强行截断。
