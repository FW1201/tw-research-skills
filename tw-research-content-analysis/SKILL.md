---
name: tw-research-content-analysis
description: 設計文本內容分析的編碼單位、類別與信度程序，從原始編碼矩陣計算適用指標。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 內容分析

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

先定義母體、抽樣單位、分析／編碼單位、語境單位，以及單標籤或多標籤規則。每個類別有定義、納入／排除條件、正例與邊界例；保留 codebook 版本與修訂原因。
先以少量材料試編，記錄分歧與是否修改類別；信度用調和前原始獨立編碼。兩位編碼者名目型、完整配對資料可執行 scripts/reliability.py；連續／序位／多編碼者需要適用方法，不硬套名目 Kappa。全同一類別導致不可計算時回報 undefined。
交付取樣紀錄、codebook、單位定位、原始矩陣、指標與分歧處理；計數、解釋、代表引述分開，不由文本頻率自動推論母體或因果。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。

需要本機運算或檔案生成時讀取 [輸入與CLI](references/input-guide.md)。
