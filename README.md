# 边做边理解 · 课程包

这是 B 站系列「边做边理解」的课程包。`my-notes-app` 文件夹就是你的应用以后住的地方，每一课的「课程指令」已经放在里面了。

> 当前包含：第 00 课 `/l00`（先导小测试）、第 01 课 `/l01`（做出第一版笔记应用）。后面的课跟着视频更新。

## 文件夹里有什么

```
my-notes-app/
├── README.md          ← 就是这份说明，可以留着，也可以删
├── .agents/skills/    ← 给 DeepSeek Harness 和 Codex 用的课程指令
└── .claude/skills/    ← 给 Claude Code 用的课程指令
```

名字前面带点的是「隐藏文件夹」，Mac 的访达里默认看不到，这是正常的。想看的话，在访达里按 `Cmd + Shift + .`（句号）。不要删它们，也不要改里面的文件。

## 三步准备

### 第一步：装一个 AI 编程助手（三选一）

| 你的情况 | 用哪个 | 官方安装说明 |
|---|---|---|
| 在国内，手上没有 Claude 或 ChatGPT 会员 | DeepSeek Harness 桌面端 | https://deepseek.com/harness |
| 有 Claude 会员 | Claude Code | https://code.claude.com/docs/zh-CN/quickstart |
| 有 ChatGPT 会员 | Codex | https://developers.openai.com/codex/cli |

- **DeepSeek Harness**：官方桌面端支持 macOS 13 及以上（Apple 芯片）和 Windows 10 及以上（64 位），Intel 芯片的 Mac 暂时用不了桌面端。它现在是官方标注的「开发者预览版」，界面可能会变。模型按用量付费，账号和充值在 DeepSeek 开放平台：https://platform.deepseek.com
- **Intel 芯片的 Mac** 想用 DeepSeek Harness，官方还有一种方式：先装 Node.js，再运行 `npx @deepseek-ai/dsh web`。嫌麻烦就选 Claude Code 或 Codex。
- **Claude Code** 和 **Codex** 装好后，第一次运行会让你登录会员账号。

### 第二步：把 my-notes-app 文件夹放好

- 把 `my-notes-app` 文件夹放到你好找的地方，比如「文稿」里。这门课以后一直用它。
- 已经照视频新建了一个空文件夹的：直接改用这个 `my-notes-app` 就行（推荐）。想继续用自己那个，要把 `.agents` 和 `.claude` 两个隐藏文件夹一起挪过去，只挪 `README.md` 没有用。
- **只在这个文件夹里打开 AI 助手**，不要在桌面或整个用户目录里打开。助手弹窗问「能不能读文件夹外面的文件」，先选「拒绝」。

### 第三步：在文件夹里打开助手，输入指令

| 助手 | 怎么在 my-notes-app 里打开 | 输入 |
|---|---|---|
| DeepSeek Harness | 打开桌面端，在左侧「工作区」点「添加工作区」，选中 `my-notes-app`，再点它旁边的「新建会话」 | `/l01` |
| Claude Code | 在终端里进入 `my-notes-app`，运行 `claude` | `/l01` |
| Codex | 在终端里进入 `my-notes-app`，运行 `codex` | `$l01` |

DeepSeek Harness 一打开默认在「默认工作区」里，那里没有课程指令，输入 `/l01` 是找不到的，一定要先换到 `my-notes-app` 这个工作区。输入 `/` 时弹出的「技能」列表里能看到 `l00` 和 `l01`，就说明放对了。

也可以不打指令，直接说「开始第一课」。先导小测试是 `/l00`（Codex 里是 `$l00`），想先看看你的助手老不老实，可以先跑它。

**怎么在终端里进入文件夹**

- Mac：打开「终端」，输入 `cd `（cd 后面有一个空格），把 `my-notes-app` 文件夹从访达拖进终端窗口，按回车。
- Windows：打开 `my-notes-app` 文件夹，点上方的地址栏，输入 `powershell`，按回车。

### 没反应怎么办

- 先确认助手是在 `my-notes-app` 里打开的：问它「当前文件夹是哪个？」。
- 再问它「你能看到叫 l01 的技能吗？」。看不到的话，多半是隐藏文件夹没跟过来，回到第二步。
- 指令是助手启动时读进去的。刚放好文件夹的话，关掉助手重新打开。

## 新课怎么更新

每出一课新视频，课程包会多一节指令。重新下载课程包，把新包里的 `.agents` 和 `.claude` 两个文件夹复制到你的 `my-notes-app` 里，提示重名时选「替换」。你的 `my-notes.html` 和 `my-app.md` 不在这两个文件夹里，不会被动到。

最新课程包的下载链接在每期视频的简介里。
