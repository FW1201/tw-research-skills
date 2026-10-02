# 本機輸入與執行

ratings 是兩位編碼者的完整名目單標籤矩陣，例如 [["A","A"],["A","B"]]。不接受缺失；缺失處理需先決定。全相同類別的 Kappa 是 undefined 而非完美信度。

[示例結構](../examples/example.json) 僅作格式參考，正式輸入換成使用者實際材料。

```bash
python3 "$SKILL_DIR/scripts/reliability.py" --input "$TASK_DIR/input.json" --output "$TASK_DIR/result.json"
```
