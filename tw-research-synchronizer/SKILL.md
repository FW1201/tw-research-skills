---
name: tw-research-synchronizer
description: 建立或更新工作區研究偏好與專案情境，供研究技能按需讀取；不執行版本同步。
metadata:
  version: 5.0.0
  author: 奇老師・數位敘事力社群
---

# 研究者偏好設定

適用 Codex 與 Claude Code；可獨立安裝。

## 開始

讀取 [工作方式與資料交換](references/common/workflow.md)，並按需讀取目前工作區的 `researcher-profile.md` 或 `.json`；不存在仍可工作。

## 任務程序

優先複用已有信息，按任務詢問研究領域、語言、寫作風格、常用格式與工具偏好。項目 RQ、階段、資料位置與倫理狀態放 project context，不混成永久偏好。
工作區 researcher-profile.md 可用 Markdown，或 researcher-profile.json 用結構化鍵。只保存用戶同意內容；姓名、受試者、原始資料不必要。展示修改差異後按已授權範圍保存，不寫入安裝技能。
其它入口在開始時明確讀取選定工作區 profile，文件不存在仍可工作。報告這次保存／未保存及位置，不承諾跨聊天記憶或 GitHub 同步。

## 完成檢查

核對輸入與成品、主張與證據；未執行／未取得／未確認項逐一明示。技能生成成功與真實教學、學術成效分別判斷。
