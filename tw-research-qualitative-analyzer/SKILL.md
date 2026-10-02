---
name: tw-research-qualitative-analyzer
description: 按反身性主題、codebook 或 coding-reliability 取向分析逐字稿，保留引述與反例。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 質性資料分析

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

先確認分析問題、材料範圍、認識論與取向：reflexive TA 強調分析者反身性與意義建構，不自動要求 Kappa；codebook TA 保留代碼定義與版本；coding-reliability 需要獨立編碼、適用指標與調和記錄。
記錄熟悉資料、初始編碼、主題候選、審視／命名與書寫過程；主題不是詞頻聚類或訪談問題標題。保留負例、同段多義與分析者 memo，AI 建議與研究者決定分欄。
每條直接引述有 document_id、起止字符位置；scripts/validate_quotes.py 覈對原文，改寫不得標原話。交付編碼史、主題證據與限制；材料不足保留候選，不機械要求固定主題數。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。

需要本機運算或檔案生成時讀取 [輸入與CLI](references/input-guide.md)。
