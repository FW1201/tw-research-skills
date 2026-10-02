# 本機輸入與執行

power.py：design independent/paired、effect_size>0、effect_basis、alpha、power、attrition(0≤值<1)、alternative(two-sided/larger)，independent 可加 ratio。randomize.py：ids、groups、seed；ID唯一且 seed 是整數。計算回報完成樣本與招募樣本，不混用單位。

[示例結構](../examples/example.json) 僅作格式參考，正式輸入換成使用者實際材料。

```bash
python3 "$SKILL_DIR/scripts/randomize.py" --input "$TASK_DIR/input.json" --output "$TASK_DIR/result.json"
```
