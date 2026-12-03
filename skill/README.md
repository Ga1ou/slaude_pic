# 畫圖規則

把「Sun 喜歡的圖長什麼樣」寫成一份文件，交給別的 AI（Codex、Hermes）照著畫。

![規則裡的首圖範例](examples/banner.svg)

![規則裡的步驟圖範例](examples/steps.svg)

| 檔案 | 做什麼 |
| --- | --- |
| [`drawing_skill.md`](drawing_skill.md) | **規則正本**：三套配色、版面、主角要畫多細、兩張完整範例、交付前的檢查清單。要改規則只改這一份 |
| [`check_svg.py`](check_svg.py) | **一秒鐘的檢查程式**：量出字有沒有超出框、有沒有太小的字、東西有沒有被邊緣切到。畫圖的 AI 每畫完一張都要跑 |
| [`install_drawing_skill.py`](install_drawing_skill.py) | 把正本和檢查程式裝成 Codex 和 Hermes 的技能 `sun-drawing`。改完就再跑一次 |
| [`check_doc.py`](check_doc.py) | 檢查文件裡的範例程式碼沒有壞，而且和 `examples` 裡實際看過的圖一模一樣 |
| [`examples`](examples) | 文件裡兩張範例的原檔 |

## 檢查一張圖

```powershell
python skill/check_svg.py log/03-rain-alarm/codex-4-fast.svg
```

這張是快的模型畫的，會報出四個錯：

```
ERROR line 99: this <rect> reaches 2 px past the bottom edge of the picture and is cut off. ...
ERROR line 106: "14:20" is about 36 px wide and runs 4 px past the side of its box ...
ERROR line 110: "rain_alarm" is about 64 px wide and runs 2 px past the side of its box ...
ERROR line 112: "30 分鐘後下雨" is 11 px; nothing may be smaller than 12 px
FAIL: fix every ERROR line, then run this again
```

它量不出好不好看：主角細節夠不夠、輪廓像不像，還是要人或 AI 自己判斷。

## 改完規則之後

在 repo 的最上層執行：

```powershell
python skill/check_doc.py
```

```powershell
python skill/install_drawing_skill.py
```

然後在 Codex 和 Hermes 各開一個新的對話，新規則才會生效。

每一次照這份規則畫出來的圖，和之後改了哪條規則，都記在 [`log`](../log)。
