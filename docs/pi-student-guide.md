# Pi 课程助教上手指南

Pi 是课程推荐的日常助学入口，可用来学概念、练习和获得实验提示。按这页操作，在本机装好 Pi 并连接个人模型账号，就可以用课程知识库完成一次图遍历复习。终端命令可直接从网页复制。

[从安装开始](#install-pi){ .md-button .md-button--primary }
[直接做 BFS 复习](#first-review){ .md-button }

这是课外自愿试用。还没有 API Key 时，可以先在[课程知识地图](knowledge-graph/index.md)做自测、核对概念卡。

## 1. 下载并安装 Pi Agent { #install-pi }

从 [Node.js 官网](https://nodejs.org/en/download)下载并安装 LTS 版，版本至少为 **22.19**。安装后重新打开终端。macOS 用「终端」，Windows 用 Windows Terminal 中的 **PowerShell**，Linux 用 Bash。

**macOS / Linux**

```bash
node --version
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
pi --version
```

**Windows PowerShell**

```powershell
node --version
npm.cmd install -g --ignore-scripts @earendil-works/pi-coding-agent
pi.cmd --version
```

看到 Pi 版本号就可以继续。本指南以 Pi 1.10.0 为验证版本。Windows 使用 `npm.cmd` 和 `pi.cmd` 可直接运行 npm 安装的启动脚本。更多安装方式见 [Pi 官方快速入门](https://docs.pi.dev/latest/quickstart)和 [Windows 说明](https://docs.pi.dev/latest/windows)。

## 2. 下载课程知识库和 Skill { #download-course }

[下载课程 ZIP（含知识库与 Skill）](https://github.com/jinyh/cs0502-2026/archive/refs/heads/main.zip){ .md-button .md-button--primary }

**用 ZIP**：把 ZIP 完整解压。用 `cd` 进入解压后含有 `README.md` 的文件夹。路径中有空格时用引号包住。macOS 可以先在终端输入 `cd `（末尾有空格），把解压后的文件夹拖进终端，再按回车。Windows 可以在解压后的文件夹空白处右键，选择「在终端中打开」。

**已安装 Git**：也可以在终端运行下面两行，然后保持在课程目录中。

```bash
git clone https://github.com/jinyh/cs0502-2026.git
cd cs0502-2026
```

在终端运行下面这行。三项显示 `OK`，就找到了课程目录以及 Pi 要读取的文件。

```bash
node -e "for (const p of ['opencode/knowledge.md','.opencode/skills/retrieval-review/SKILL.md','.pi/extensions/course-tutor.ts']) console.log(require('node:fs').existsSync(p) ? 'OK ' + p : '缺少 ' + p)"
```

**课程 Skill 如何安装**：下载整个仓库就已取得知识库和 Skill。第 4 步启动 Pi 后，课程扩展会自动加载 5 个课程 Skill 和 10 个学习命令。课程知识库在 `docs/`，共享 Skill 目前保存在 `.opencode/skills/`。安装 Pi 并保留仓库目录结构即可。

## 3. 配置百炼模型与 API Key { #configure-model }

### 申请个人 API Key

1. 登录[阿里云百炼控制台](https://bailian.console.aliyun.com/)，开通模型服务。
2. 按[百炼 API Key 指南](https://help.aliyun.com/zh/model-studio/get-api-key)，在 **华北2（北京）**的 API Key 页面创建并复制普通模型 API Key。
3. 调用可能产生费用，使用前查看[百炼模型价格](https://help.aliyun.com/zh/model-studio/model-pricing)。本页示例使用普通按量 API，已有其他地域或计费方案的同学可按[百炼 Base URL 总览](https://help.aliyun.com/zh/model-studio/base-url)同时匹配地址和密钥。

### 保存 Pi 模型配置

先打开个人配置文件。路径在你的主目录内。

**macOS / Linux**

```bash
mkdir -p "$HOME/.pi/agent"
nano "$HOME/.pi/agent/models.json"
```

在 `nano` 中按 `Ctrl+O`、回车保存，按 `Ctrl+X` 退出。也可以用自己熟悉的文本编辑器打开同一路径。

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force "$HOME\.pi\agent" | Out-Null
notepad.exe "$HOME\.pi\agent\models.json"
```

如果记事本询问是否创建文件，选择「是」。保存的文件名为 `models.json`，请检查扩展名。

把下面这段复制到新文件并保存。如果已经配置过 Pi 模型，只把 `bailian-course` 这一项合并到原有的 `providers` 对象中，保留其他配置。

```json
{
  "providers": {
    "bailian-course": {
      "name": "阿里云百炼（课程）",
      "baseUrl": "https://dashscope.aliyuncs.com/compatible-mode/v1",
      "api": "openai-completions",
      "apiKey": "$DASHSCOPE_API_KEY",
      "models": [
        {
          "id": "qwen3.8-max",
          "name": "Qwen3.8 Max",
          "reasoning": true,
          "compat": { "thinkingFormat": "qwen" }
        }
      ]
    }
  }
}
```

`apiKey` 那一行保持原样。Pi 会从当前终端的环境变量读取真实密钥。配置格式见 [Pi 模型配置](https://docs.pi.dev/latest/models-configuration)。如果改用百炼控制台可用的其他千问模型，例如 `qwen4-max`，同时修改 JSON 内的 `id` 与第 4 步命令里的模型 ID。

### 在当前终端输入密钥

运行与你的系统对应的代码。看到提示后粘贴 Key，再按回车。输入时密钥会隐藏或以星号显示。请在**同一个终端窗口**继续第 4 步。新开终端后，要重新执行这里的输入步骤。

**macOS / Linux**

```bash
printf '粘贴百炼 API Key 后按回车：'; read -rs DASHSCOPE_API_KEY && export DASHSCOPE_API_KEY; printf '\n'
```

**Windows PowerShell**

```powershell
$env:DASHSCOPE_API_KEY = [System.Net.NetworkCredential]::new('', (Read-Host '粘贴百炼 API Key 后按回车' -AsSecureString)).Password
```

可以用下面这一行确认变量已经设置。它只显示状态。

```bash
node -e "console.log(process.env.DASHSCOPE_API_KEY ? 'API Key 已设置' : '请先输入 API Key')"
```

请把 API Key 留在个人终端。复习时不要把密钥发给助教，也不要把它写进课程文件。模型服务会接收你发出的消息及本轮相关上下文，请只使用可分享的学习材料。

## 4. 启动助教并检查连接 { #start-tutor }

在第 2 步的课程目录中，用已经设置 Key 的终端执行对应的完整命令。

**macOS / Linux**

```bash
pi --no-context-files --no-skills --no-prompt-templates --no-extensions -e .pi/extensions/course-tutor.ts --model bailian-course/qwen3.8-max --thinking off
```

**Windows PowerShell**

```powershell
pi.cmd --no-context-files --no-skills --no-prompt-templates --no-extensions -e .pi/extensions/course-tutor.ts --model bailian-course/qwen3.8-max --thinking off
```

- **初次启动**：如果看到 `Trust project folder?`，确认路径指向刚下载的课程文件夹，再选 **Trust** 或 **Trust (this session only)**。公开仓库可查看 [Pi 课程扩展](https://github.com/jinyh/cs0502-2026/blob/main/.pi/extensions/course-tutor.ts)。
- **确认 Skill 已加载**：按 `Ctrl+O` 展开启动信息，查看 Extensions 下的 `course-tutor.ts`、Skills 下的 `retrieval-review` 和 Prompts 下的 `/review`。也可以键入 `/rev`，看看是否提示 `/review`。完整命令会关闭通用资源的自动发现，并明确加载课程扩展。
- **确认模型能回复**：在 **Pi 的输入框**里发送下面这句。收到回复后，就可以进入课程练习。

```text
只回复“连接成功”。
```

## 5. 做一轮图遍历复习 { #first-review }

题目使用广度优先搜索（Breadth-First Search，BFS）。无向图有三条边 `A–B`、`A–C`、`B–D`。从 `A` 开始，每次按字母顺序检查当前顶点的邻居。**先自己写下出队顺序，并记下 `B` 出队后的队列。**

把下面**一整行**复制到 Pi，按实际作答替换末尾的 `在这里写你的答案`，再按回车。

```text
/review 广度优先搜索（topic:bfs）。题目：无向图的边为 A–B、A–C、B–D；从 A 开始 BFS，按字母顺序检查邻居，写出出队顺序。我的答案：在这里写你的答案。
```

想观察助教如何纠错，可以用样例作答 `A、B、D、C`。助教应指出第一处偏差，用队列状态解释，并给出可核对的课程卡片和一道变式。打开[《图的探索》概念卡](cards/06-graph-exploration.md)的「核心知识点」核对规则，再独立做助教给的变式。

??? success "核对原题，并做一道变式"
    正确出队顺序为 **A、B、C、D**。A 出队后队列为 `[B, C]`。B 出队并发现 D 后，D 加到队尾，此时队列为 `[C, D]`，所以 C 先于 D 出队。

    **变式**：沿用原图，把邻居检查顺序改为字母倒序。先算出新的出队顺序，再发给助教检查。

下一次可以打开[课程知识地图](knowledge-graph/index.md)，将「地图层级」切到 **按课细化**，搜索并选择一个学过的知识点。在「我的作答」里写下答案，然后点 **复制 /review 指令**，粘贴到 Pi 后发送。只有主题时可直接输入 `/review 图遍历`，由助教先出一道题。

## 用 Pi 学概念、看演示和做实验 { #daily-learning }

| 在 Pi 里输入 | 你可以做什么 |
|---|---|
| `/start 第5讲` | 先做一道诊断题，决定从哪个知识点开始。 |
| `/learn 第5讲 图遍历` | 根据实际授课讲次找到相关概念卡，练习预测和解释。 |
| `/demo 第5讲 图遍历` | 先预测图遍历的输出，再到 PAI-DSW 运行示例并核对。 |
| `/lab lab-02-graph` | 先预测一个测试结果，再到 PAI-DSW 初始化并运行形成性实验。 |
| `/review 第 12 教学周` | 按实际教学日历圈定范围，做一道主动回忆题。 |
| `/practice 队列` | 做一道围绕队列的新题。 |
| `/mock 图与数据结构` | 做一次练习测验，作答后逐题订正。 |
| `/exam-notes 图遍历` | 回忆学过的规则，把已练内容整理成可复制的纸质资料草稿。 |

### 把实验结果带回 Pi

1. 在 Pi 输入 `/demo 第5讲 图遍历`，先写出预测。
2. 在自己的 [PAI-DSW 课程环境](../notebooks/modelscope/CS0502-quickstart.ipynb)打开 Quickstart，运行初始化代码后执行 Pi 给出的辅助命令。例如 `run_example("06_graph_bfs_dfs.py")`。
3. 把运行结果中的 `[CS0502_RESULT]` 摘要贴回 Pi，请助教帮你找预测和结果的第一处差异。

## 卡住时怎么检查 { #troubleshooting }

| 看到的现象 | 在哪里修 |
|---|---|
| `node`、`npm` 找不到 | 安装 Node.js LTS 后重新打开终端。Windows 运行 `npm.cmd`。 |
| npm 提示 `EACCES` | 按 [npm 官方权限排查](https://docs.npmjs.com/resolving-eacces-permissions-errors-when-installing-packages-globally)检查全局安装路径。 |
| 安装成功，终端仍找不到 `pi` | 重新打开终端。macOS / Linux 用 `npm prefix -g` 查安装位置，检查其 `bin` 子目录是否在 PATH。Windows 用 `npm.cmd prefix -g`，检查返回的目录是否在用户 PATH，启动时用 `pi.cmd`。 |
| 找不到 `bailian-course/qwen3.8-max` 或报 JSON 错误 | 检查个人目录里的 `models.json` 是否保存、括号与逗号是否完整，以及模型 ID 是否与启动命令一致。修改后退出 Pi，再启动。 |
| `401`、`Invalid API-key` 或连接测试没有回复 | 在启动 Pi 的同一终端先检查环境变量。再核对 Key 的地域、计费方案和模型地址是否匹配。 |
| 提示配额、余额、限流或模型无权限 | 在百炼控制台查看用量、余额和 Key 的模型权限。限流可以稍后重试。 |
| 找不到 `/review` 或 `retrieval-review` | 回第 2 步检查三项 `OK`。确认受信任的目录就是课程根目录，退出 Pi 后复制第 4 步完整命令重新启动。 |

更新时，Git 用户先退出 Pi，再在课程目录运行 `git pull --ff-only`。ZIP 用户下载最新 ZIP，完整解压到新目录。

## 什么时候用 OpenCode { #opencode-supplement }

Pi 的课程工具以只读方式访问本地资料。暂停复习时，可以请助教生成「主题、错因、下次练习」摘要，或用 `/resume` 恢复原会话。

需要启用匿名学习进度、让助教保存复习笔记，或联网查证前沿资料时，按 [OpenCode 补充指南](student-guide.md)配置相应功能。两种入口的权限与实测记录见[入口能力与验收记录](agent-compatibility.md)。正式期末考试只允许[规定的纸质材料](course/policies.md)。
