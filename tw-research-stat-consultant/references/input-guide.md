# 本機輸入與執行

mode：descriptive(values)、welch/paired/pearson(a,b)、anova(groups)、ols(x矩陣,y)、chi_square(table)。design 必填 independent 或 paired，missing_policy 必填 reject 或 omit。null 才是缺失；非有限數字拒絕。配對刪缺以整列處理。複雜群聚／重複模型未實作，需另訂適用程式。

[示例結構](../examples/example.json) 僅作格式參考，正式輸入換成使用者實際材料。

```bash
python3 "$SKILL_DIR/scripts/analyze.py" --input "$TASK_DIR/input.json" --output "$TASK_DIR/result.json"
```
