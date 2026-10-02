# 本機輸入與執行

documents 是 document_id→原文字串；quotes 是 quote_id、document_id、start、end、text。位置為 0起算 Unicode 字元，end不含；改寫不能標逐字引述。輸出 failed 保留實際字串，不能因腳本跑完就說引述通過。

[示例結構](../examples/example.json) 僅作格式參考，正式輸入換成使用者實際材料。

```bash
python3 "$SKILL_DIR/scripts/validate_quotes.py" --input "$TASK_DIR/input.json" --output "$TASK_DIR/result.json"
```
