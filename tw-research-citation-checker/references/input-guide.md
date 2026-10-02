# 本機輸入與執行

citation 與 metadata 為使用者欄位／已取得來源欄位；可有 title、authors(姓名字串陣列)、year、container、doi。evidence_url 附來源；缺項列 unknown。腳本不連線、不驗證來源是否真實。

[示例結構](../examples/example.json) 僅作格式參考，正式輸入換成使用者實際材料。

```bash
python3 "$SKILL_DIR/scripts/check_metadata.py" --input "$TASK_DIR/input.json" --output "$TASK_DIR/result.json"
```
