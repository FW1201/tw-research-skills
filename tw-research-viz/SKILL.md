---
name: tw-research-viz
description: 以真實資料生成 PRISMA、架構與統計圖，核對 records／reports／studies 與來源。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 研究圖表

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

先確定研究圖類型、輸入資料、發表用途與圖中文字語言。圖表的每個數值、關係或箭頭有數據／解釋，概念因果關係是提案而非已證實因果。
PRISMA 使用 scripts/generate_prisma.py --input JSON，保存 counts、排除理由、未取得全文與 studies 映射；負數與守恆矛盾拒絕。--example 纔可用示例，圖表附數字摘要與輸入 hash。
概念架構可用 scripts/generate_framework.py 的節點／邊 JSON 產 SVG，支持循環但不稱 DAG；外部繪圖工具選用。交付 SVG／PNG 與可編輯來源、文字替代及未查項。中文字體選擇實際可用字體，不給拉丁字體硬畫中文。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。

需要本機運算或檔案生成時讀取 [輸入與CLI](references/input-guide.md)。
