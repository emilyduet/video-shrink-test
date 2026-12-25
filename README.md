# 一行指令把影片縮小 81～88%，畫面幾乎看不出差別（FFmpeg 實測）

> **English:** One FFmpeg command shrank two of our own 1080p clips by 88% and 81% (VMAF 94 and 92). Includes a comparison of 7 settings with file size, VMAF and time, plus three traps: scaling to 720p, over-compressing, and re-encoding an already small file.

![壓縮前後](screenshots/2_same_look.png)

## 3 步驟使用

1. 到 [FFmpeg 官網](https://ffmpeg.org/download.html) 安裝。
2. 在影片所在的資料夾打開命令視窗。
3. 輸入（把 `movie.mp4` 換成你的檔名）：

```
ffmpeg -i movie.mp4 -c:v libx265 -crf 28 -tag:v hvc1 -c:a copy small.mp4
```

原檔不會動，會多出一個 `small.mp4`。`-tag:v hvc1` 是讓 Apple 裝置認得這種格式；我們沒有用真的 iPhone 測。

![指令](screenshots/1_command.png)

## 測試結果（2026-12-25，每種設定 1 次）

素材是我們自己的兩段 1080p、40 秒影片：手繪風動畫（52.4 MB）和雨夜投籃遊戲錄影（87.2 MB）。VMAF 是 Netflix 開源的畫質分數，滿分 100，越高越像原檔。

| 設定 | 動畫 MB | 縮小 | VMAF | 遊戲 MB | 縮小 | VMAF |
|---|---|---|---|---|---|---|
| H.264 crf 23 | 17.7 | 66% | 95.5 | 31.9 | 63% | 96.0 |
| H.264 crf 28 | 8.4 | 84% | 91.9 | 17.0 | 81% | 90.7 |
| H.264 crf 35 | 3.8 | 93% | 80.4 | 7.1 | 92% | 76.1 |
| **H.265 crf 28（推薦）** | 6.1 | 88% | 94.1 | 16.3 | 81% | 91.6 |
| AV1 crf 35 | 6.6 | 87% | 97.0 | 24.6 | 72% | 96.5 |
| AV1 crf 50 | 3.7 | 93% | 95.6 | 8.0 | 91% | 90.6 |
| 先縮成 720p，H.264 crf 23 | 9.3 | 82% | 87.9 | 16.9 | 81% | 89.9 |

- 每段花 5 到 16 秒。只測兩段電腦產生的畫面，手機實拍的雜訊比較多，省的會不一樣，我們沒有測。
- AV1 更小或更清楚，但舊手機、舊電視可能放不出來，所以推薦 H.265。

## 踩到的坑

| 坑 | 解法 |
|---|---|
| 以為縮成 720p 會比較小。結果兩段都比 H.265 原尺寸更大、分數更低 | 先換格式，不要急著縮解析度 |
| crf 開到 35，檔案很小，但分數掉到 76～80 | H.264、H.265 從 28 開始試，嫌糊就把數字調小 |
| 已經壓過的 3.8 MB，再用 H.264 crf 18 壓一次，變成 16 MB | 壓過的不要再壓，永遠從原檔開始 |

![720p 的坑](screenshots/3_720p_trap.png)

## 影片

1 分鐘實測影片：上架後補上連結。

EmilyDuet 頻道：<https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ>

## 授權

- [FFmpeg](https://ffmpeg.org/) 有自己的授權，這裡沒有放它的程式。我們和 FFmpeg 沒有關係。
- 本專案的腳本、紀錄、截圖：[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hant)，分享請標示 EmilyDuet 並附上本專案連結，不可以商業使用。
