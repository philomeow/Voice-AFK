# Discord Voice Auto-Join Bot
一個使用 discord.py 撰寫的機器人腳本，可在機器人上線時自動加入指定的語音頻道，並在被移出或中斷語音連線時自動重新加入。
功能說明
 * 機器人登入完成後，會自動尋找指定的語音頻道 ID 並建立連線。
 * 監聽語音狀態變化，當機器人本身從語音頻道中斷或被移出時，會嘗試重新連線至目標語音頻道。
環境需求
 * Python 3.8 以上版本
 * discord.py 套件（需包含語音相關相依套件，例如 PyNaCl）
**安裝套件範例：**
pip install -U discord.py PyNaCl
設定方式
在執行程式前，請先修改以下設定值：
 * CHANNEL_ID：填入目標語音頻道的數字 ID。
 * YOUR_BOT_TOKEN：填入你的 Discord 機器人 Token。
此外，請確認你的機器人在 Discord Developer Portal 已開啟必要的 Intents，且在伺服器中擁有連線至該語音頻道的權限。
執行方式
python voice.py
# 注意事項
 * 請勿將真實的 Bot Token 直接上傳至公開的 GitHub 儲存庫，建議改用環境變數或本機設定檔讀取。
 * 若目標頻道不存在、不是語音頻道，或機器人缺少權限，連線可能會失敗或略過。
如果你希望把 CHANNEL_ID 或 Token 改成從環境變數讀取，或是加上錯誤重試延遲，我可以幫你調整程式碼。
