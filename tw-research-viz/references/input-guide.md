# 本機輸入與執行

PRISMA 欄位見示例：identified=duplicates+removed_other+screened；screened=screened_excluded+reports_sought；reports_sought=reports_not_retrieved+reports_assessed；reports_assessed=排除理由合計+included_reports。每份納入 report 有一個 study ID，去重後才算研究數。framework 輸入 title、nodes(id,label,x,y) 與 edges(from,to,label)，画布1000×700。

[示例結構](../examples/example.json) 僅作格式參考，正式輸入換成使用者實際材料。

```bash
python3 "$SKILL_DIR/scripts/generate_prisma.py" --input "$TASK_DIR/input.json" --output "$TASK_DIR/result.svg"
```
