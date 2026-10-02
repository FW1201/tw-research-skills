---
name: tw-research-grounded-dialogue
description: 用可追溯材料探討研究問題，區分來源、推論、反證與待查主張。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 來源錨定研究對話

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

先確認使用者材料範圍、搜尋需求與時間／輪次限制；只有提供材料也能工作。每個重要主張附 source_id 與頁／段定位，區分原文、摘要、搜尋片段、研究者推論。
多視角對話是同一分析過程，不是多個獨立研究者驗證。保留支持與矛盾證據；每輪只擴展影響研究問題的缺口，達預算或來源不足時停止並列待查。
交付來源表、主張證據表、已修正觀點與下一個可檢驗問題。用 scripts/validate_quotes.py 核對逐字引用，意譯不標直接引文。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。

需要本機運算或檔案生成時讀取 [輸入與CLI](references/input-guide.md)。
