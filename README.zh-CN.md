# Tomato Speaking 番茄口语

[English](README.md)

番茄口语是一款雅思口语练习桌面应用。你可以录下自己的回答，查看转写和纠错，再根据自己的经历生成参考答案。使用应用无需注册账号。

## 下载安装

在 [Tomato Speaking v0.1.1 发布页](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/tag/v0.1.1)选择与你电脑匹配的安装包。

| 平台 | 安装包 |
| --- | --- |
| 搭载 Apple 芯片的 Mac | [TomatoSpeaking-0.1.1-macos-arm64.dmg](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/download/v0.1.1/TomatoSpeaking-0.1.1-macos-arm64.dmg) |
| 搭载 Intel 芯片的 Mac | [TomatoSpeaking-0.1.1-macos-x64.dmg](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/download/v0.1.1/TomatoSpeaking-0.1.1-macos-x64.dmg) |
| Windows x64 | [TomatoSpeaking-0.1.1-windows-x64-setup.exe](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/download/v0.1.1/TomatoSpeaking-0.1.1-windows-x64-setup.exe) |

macOS 上打开磁盘映像，将 Tomato Speaking 拖入「应用程序」。两份 Mac 安装包均使用 Developer ID 签名，并附有 Apple 公证票据。Windows 上打开未签名的安装包，按提示安装。

从 v0.1.0 升级后，请在设置中重新输入 API Key。原有题目、录音和练习记录会保留。

## 应用截图

### 口语练习

![口语练习页，展示题目、自己的回答和参考答案](images/practice.png)

### 题库

![题库页，展示搜索、筛选和练习进度](images/library.png)

## 开始练习

1. 打开题库。可以导入内置的 430 道题目，涵盖 Part 1、2、3，也可以手动添加，或用应用中的模板导入 JSON 或 CSV。
2. 进入 **设置 → AI 接口**。简易设置使用你自己的硅基流动 API Key。高级设置可以分别配置转写、纠错和语音合成服务。服务商可能按调用收费。
3. 打开一道题并录音，结束后可以先试听。点击 **分析** 保存本次练习并开始转写和纠错，点击 **取消** 则丢弃暂存录音。
4. 有转写后，点击 **生成新回答** 创建新的参考答案版本。可以回听、跟读，也可以锁定想继续练习的版本。合成语音失败时，可以单独重试语音。

## 雅思口语题库

题库共 430 道题，包括 Part 1 的 172 道题、Part 2 的 48 张题卡和 Part 3 的 210 道题。

- [原始 Markdown 题库](question-banks/ielts-speaking/%E9%A2%98%E5%BA%93.md)，可在线浏览原题。
- [下载可导入的 JSON](https://raw.githubusercontent.com/CoolCoolTomato/TomatoSpeaking/main/question-banks/ielts-speaking/questions.json)，可导入 Tomato Speaking。
- [Python 转换脚本](scripts/convert-question-bank.py)，用于重新生成 JSON。

将下载的 JSON 单独放入一个文件夹，然后在应用的 **题库 → 导入文件夹** 中选择该文件夹。题库为空时，也可以直接在应用里导入同一份默认题库。

如需重新生成 JSON，在仓库根目录用 Python 3 运行：

```sh
python3 scripts/convert-question-bank.py "question-banks/ielts-speaking/题库.md" question-banks/ielts-speaking/questions.json
```

## 数据与隐私

题库、练习记录、参考答案和音频保存在本机。从 v0.1.1 起，API Key 以明文存入本地 `practice.sqlite` 数据库，数据库的备份和副本也包含 Key。使用 AI 功能时，应用会将本次任务所需的录音或文本发送给你配置的服务商。

目标分数用于调整参考答案的措辞。应用提供语法和表达建议，不评估发音，也不提供雅思成绩预测。
