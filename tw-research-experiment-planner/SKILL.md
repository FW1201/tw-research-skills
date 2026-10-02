---
name: tw-research-experiment-planner
description: 依推論目標、分派單位、效果量依據與限制規劃實驗、檢定力及可重跑分派。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 實驗與樣本規劃

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

先確認比較目標、操弄、分派單位、依變項、時間點、配對／羣聚、混淆與可行資源。無法隨機分派時提供準實驗選項與推論限制。
檢定力以明示效果量、alpha、power、方向與設計執行 scripts/power.py。支援獨立兩組與配對 t 檢定；羣聚設計需 ICC／羣大小與適用方法，不能拿個人 N 當班級 N。效果量來源不足做敏感度，不給唯一「中效果」答案；向上取整、區分每組／總 N、流失率與完成樣本。
使用 scripts/randomize.py 固定種子與受試者 ID，保存分派表；配對／分層／羣聚分派另確認。基線 p 值不證明隨機化成功。交付設計、計算輸入／輸出、分派紀錄、停止與實施檢核。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。

需要本機運算或檔案生成時讀取 [輸入與CLI](references/input-guide.md)。
