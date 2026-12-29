# Tomato Speaking

[简体中文](README.zh-CN.md)

Tomato Speaking is a desktop app for practising IELTS speaking in your own words. Record an answer, review the transcript and corrections, then generate a model answer based on your own experiences. No Tomato Speaking account is required.

## Download and install

Choose the package for your computer from [Tomato Speaking v0.1.1](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/tag/v0.1.1).

| Platform | Package |
| --- | --- |
| Mac with Apple silicon | [TomatoSpeaking-0.1.1-macos-arm64.dmg](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/download/v0.1.1/TomatoSpeaking-0.1.1-macos-arm64.dmg) |
| Intel Mac | [TomatoSpeaking-0.1.1-macos-x64.dmg](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/download/v0.1.1/TomatoSpeaking-0.1.1-macos-x64.dmg) |
| Windows x64 | [TomatoSpeaking-0.1.1-windows-x64-setup.exe](https://github.com/CoolCoolTomato/TomatoSpeaking/releases/download/v0.1.1/TomatoSpeaking-0.1.1-windows-x64-setup.exe) |

On macOS, open the disk image and drag Tomato Speaking to Applications. Both Mac installers are signed with Developer ID and include Apple's notarization ticket. On Windows, open the unsigned installer and follow the prompts.

If you're upgrading from v0.1.0, enter your API key again in Settings. Your questions, recordings and practice history are kept.

## App screenshots

### Speaking practice

![Speaking practice screen with the question, your answer and a model answer](images/practice.png)

### Question bank

![Question bank with search, filters and practice progress](images/library.png)

## Start practising

1. Open the question library. You can import 430 bundled questions covering Parts 1, 2 and 3, add your own, or import JSON or CSV using the templates in the app.
2. Go to **Settings → AI connections**. Simple mode uses your SiliconFlow API key. Advanced mode lets you configure separate services for transcription, language feedback and speech synthesis. Your provider may charge for requests.
3. Open a question, record an answer, then stop and listen. Choose **Analyze** to save the attempt and request a transcript and corrections, or **Cancel** to discard the draft.
4. When a transcript is available, choose **Generate new answer** to create a new model answer. Listen to it for practice, and lock a version you want to keep using. If speech generation fails, you can retry the audio separately.

## IELTS speaking question bank

The bank contains 430 questions: 172 for Part 1, 48 cue cards for Part 2, and 210 questions for Part 3.

- [Original Markdown](question-banks/ielts-speaking/%E9%A2%98%E5%BA%93.md) for browsing the questions.
- [Download the importable JSON](https://raw.githubusercontent.com/CoolCoolTomato/TomatoSpeaking/main/question-banks/ielts-speaking/questions.json) for Tomato Speaking.
- [Python conversion script](scripts/convert-question-bank.py) for regenerating the JSON.

To import the downloaded JSON, put it in its own folder. In **Question library → Import folder**, select that folder. If your library is empty, you can also import the same questions directly from the app’s default question bank.

To regenerate the JSON, run this from the repository root with Python 3:

```sh
python3 scripts/convert-question-bank.py "question-banks/ielts-speaking/题库.md" question-banks/ielts-speaking/questions.json
```

## Your data

Questions, attempts, model answers and audio are saved on your computer. As of v0.1.1, API keys are stored in plain text in the local `practice.sqlite` database. Database backups and copies also contain the keys. When you request AI processing, the app sends the audio or text needed for that task to the provider you configured.

The target band guides the wording of model answers. The app provides language feedback and does not score your IELTS performance or assess pronunciation.
