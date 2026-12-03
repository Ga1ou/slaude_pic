# 畫圖規則

把「Sun 喜歡的圖長什麼樣」寫成一份文件，交給別的 AI（Codex、Hermes）照著畫。

![規則裡的首圖範例](examples/banner.svg)

![規則裡的步驟圖範例](examples/steps.svg)

| 檔案 | 做什麼 |
| --- | --- |
| [`drawing_skill.md`](drawing_skill.md) | **規則正本**：三套配色、版面、主角要畫多細、兩張完整範例、交付前的檢查清單。要改規則只改這一份 |
| [`install_drawing_skill.py`](install_drawing_skill.py) | 把正本裝成 Codex 和 Hermes 的技能 `sun-drawing`。正本改完就再跑一次 |
| [`check_doc.py`](check_doc.py) | 檢查文件裡的範例程式碼沒有壞，而且和 `examples` 裡實際看過的圖一模一樣 |
| [`examples`](examples) | 文件裡兩張範例的原檔 |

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
