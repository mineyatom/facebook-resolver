# Facebook 貼文解析與 AI 摘要系統

一個結合 **FastAPI、Playwright 與 Gemini API** 的 Facebook 貼文解析系統，可輸入 Facebook 貼文網址，自動擷取資訊並產生繁體中文摘要。

## 專案介紹

本專案可針對 Facebook 貼文網址進行解析，自動擷取貼文資訊，並透過 Gemini AI 生成重點摘要，方便快速了解貼文內容。

## 專案功能

* Facebook 貼文網址解析
* 自動辨識貼文類型（貼文 / Reels / 影片 / 圖片）
* 使用 Playwright 擷取頁面資訊
* 使用 Gemini AI 生成繁體中文摘要
* 貼文歷史紀錄儲存
* Web 介面操作
* 雲端部署（Render）

## 使用技術

### 後端開發

* Python
* FastAPI
* SQLAlchemy
* Jinja2

### AI 與自動化

* Gemini API
* Playwright

### 部署技術

* Docker
* Render
* GitHub

## 系統流程

Facebook 貼文網址
↓
Playwright 擷取貼文資訊
↓
系統解析貼文類型
↓
Gemini AI 生成摘要
↓
儲存至資料庫
↓
前端頁面顯示結果

## 線上展示

https://facebook-resolver.onrender.com

## 未來規劃

* 支援 Facebook 粉專最新貼文追蹤
* 自動抓取最新貼文
* 情緒分析（Sentiment Analysis）
* 社群趨勢分析
* 支援 Threads 與新聞來源

## 作者

林侑昕（Louis Lin）
