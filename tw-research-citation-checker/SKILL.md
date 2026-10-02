---
name: tw-research-citation-checker
description: 核實學術引用的文獻存在性與 metadata 差異，保留查詢證據與受阻狀態。格式修改另處理。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 引用存在性查核

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

逐筆解析題名、作者、年度、出版物、DOI。優先以 DOI 出版者、機構典藏或 Crossref 查詢；無 DOI 的中文文獻可用國圖、期刊或學校典藏。題名近似不能直接當同一文獻。
每筆輸出 verified／partially_verified／not_found／blocked，附支持頁、取得日期、欄位差異與查詢範圍。not_found 只表示本次未找到；網路失敗是 blocked。搜尋片段不冒充全文。文獻存在、引用格式與支持主張分開判斷。
可使用 scripts/check_metadata.py 比對使用者引用與已取得的 metadata；此腳本只做欄位比對，不自動宣告文獻真實。多筆逐筆完成，無必要子 agent 依賴。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。

需要本機運算或檔案生成時讀取 [輸入與CLI](references/input-guide.md)。
