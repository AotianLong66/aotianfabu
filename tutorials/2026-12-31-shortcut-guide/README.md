# AI俠客行新手攻略 02｜自定快捷鍵：一鍵調息、修煉

> 2026-12-31 正式服文字版實測。遊戲仍在早期測試，界面及數值可能隨版本更新。圖片均是本次實際操作中裁切的遊戲畫面，只保留教學相關界面與測試角色。

[直接進入免費文字版江湖](https://aixkx.go.altare.global/) · [第一篇：從創角到第一門武學](../2026-12-30-first-steps/README.md)

## 1. 打開快捷鍵

登入角色後，在聊天輸入框左側點「自定」。方向按鈕區切換為十個快捷位置；「方向」可以切回行走方向。已有快捷鍵可點按執行、長按修改；也可用「編輯」。本次選擇第一排第四個空白「＋」。

![打開自定快捷鍵](01-shortcut-bar.jpg)

## 2. 建立一個安全的練功按鈕

- 按鈕名稱：`調息練功`（最多六字）。
- 展開「日常與移動」，依序點選 `/調息` 和 `/修煉`，也可手動輸入：

```text
/調息；/修煉
```

- 指令可用分號或換行分隔。執行次數設定為 1，不勾選「持續循環」。
- 點右上角「保存」。

![已填妥的快捷鍵編輯器](02-editor.jpg)

這個例子不用加入門派、裝備武器、進行戰鬥或配置 AI API，也不需要發送任何聊天訊息給其他玩家。請先在安全地點試用。

## 3. 點一次，讓伺服器依序執行

返回江湖後點「調息練功」。本次實際看到伺服器批量進度 1/2，接着兩條紀事均出現，而且運行提示自行消失：

- 調息休整：體力由 97 恢復到 117（+20）。
- 修煉：消耗 12 體力，修為 +13，最後體力 105。

![本次測試角色兩條真實紀事](03-result.jpg)

![保存後的快捷鍵與最終角色狀態](04-saved-shortcut.jpg)

修為獲得和調息恢復量會因角色與當下狀態而不同，以上只是本次結果；如遇冷卻、體力不足等情況，仍按遊戲實際規則處理。

## 4. 循環與停止

需要多次重複時，可以在編輯器設定執行次數；「持續循環，直到手動停止」則會一直嘗試執行符合條件的指令。新手建議先試一次，再設少量次數；使用中請留意體力、安全區和伺服器進度，按運行提示旁的「停止／停止循環」可中止。遊戲説明指出調息、修煉、打坐、練習、等待、出招、增益、逃跑及切換內輕功等循環由伺服器處理，斷線後短暫保留，恢復連接可繼續；其他複雜交互仍使用瀏覽器原有流程。本篇只實測單次兩條指令，未啟用無限循環或刻意斷線測試。

## English quick start

1. Open the free browser game, sign into your character, and select **Keys** (自定) to show the shortcut bar.
2. Select an empty slot. Set a short name and enter `/調息；/修煉` (rest, then cultivate). Choose one execution, leave continuous looping unchecked, and save.
3. Tap the saved shortcut once. The live test character recovered 20 stamina, spent 12 stamina cultivating, and gained 13 cultivation EXP. The amount varies with character and state.
4. For repeated actions, set a finite count first. Use the stop button if you need to interrupt a running sequence. Continuous looping and reconnect behavior are explained by the UI, but were not tested in this walkthrough.

No AI API key is needed for this basic shortcut.
