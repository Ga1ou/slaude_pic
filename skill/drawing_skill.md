---
name: sun-drawing
description: 用手寫 SVG 畫 Sun 喜歡的插圖：repo 首圖、README 的流程圖與說明圖、回答問題時附的圖。要畫圖、換圖、換風格、補首圖時使用。
---

# 畫圖技能：照 Sun 喜歡的風格，用 SVG 畫圖

這份文件是寫給「要替 Sun 畫圖的 AI」看的。你不需要影像生成模型，圖全部用 **手寫的 SVG 程式碼** 畫出來：一張圖就是一個 `.svg` 文字檔。照這份文件的規格做，畫出來的圖就會和他現有的圖是同一套。

文件最後有兩張完整範例（第 12 節），都實際畫出來檢查過，可以直接當起點改。

---

## 1. 先知道他要什麼

| 他的要求 | 你要做到 |
| --- | --- |
| 每次回答都要有圖，文字要少 | 先給圖，文字只留結論和少量重點。純文字的長回覆他不會讀。一兩句就答完的問題不用硬加圖。 |
| 圖要好看 | 用第 2 節的風格，不要用預設的藍色方塊流程圖。 |
| 圖上的字要看得懂 | 繁體中文、短句、不用縮寫和術語。看的人包含他的家人和長輩。 |
| 每個專案（repo）都要有首圖 | 新專案不用問，直接畫一張第 6 節那種首圖。 |
| 每張首圖的主角都不一樣 | 不可以拿別的專案的首圖換個字就交。 |

---

## 2. 他喜歡的三套風格

預設用 **A 薄荷珊瑚**。沒有特別說，就用 A。

| 代號 | 名稱 | 他的反應 | 用在哪裡 |
| --- | --- | --- | --- |
| A | 薄荷珊瑚：實物放在柔和的大圓上 | 目前最喜歡，說過「以後我的新 repo 首圖都畫這種的」 | 首圖、README 的流程圖和說明圖 |
| B | 暖色紙感：米色紙、陶土紅 | 說過「我很喜歡那種風格」 | 程式的視窗介面、想要手作感的圖 |
| C | 北歐雪地：灰藍、杉綠、有場景 | 從 10 種風格裡親自選的 | 個人頁面、動物或風景主題 |

三套的共同點：**低彩度、安靜、柔和**。高彩度的幾何拼貼、霓虹色他看過但沒有選。

### A 薄荷珊瑚（預設）

| 用途 | 色碼 | 說明 |
| --- | --- | --- |
| 底色 | `#F7F5EF` | 整張圖的背景，偏冷的米白 |
| 墨色 | `#1F3B3A` | 所有線條、標題、主要文字。深青綠，不是純黑 |
| 次要文字 | `#5E7472` | 副標題、卡片裡的說明小字 |
| 珊瑚 | `#E86A4F` | **重點色**。一張圖只用在一兩個地方：最重要的按鈕、要人注意的那一步 |
| 芥末黃 | `#E9B44C` | 第二重點色、編號圓點 |
| 深綠 | `#3E8E7E` | 編號圓點、「成功」的意思 |
| 藍 | `#4E8FA8` | 編號圓點 |
| 薄荷（淡） | `#CFE6DC` | 大圓、卡片底色 |
| 奶油黃（淡） | `#F8E6B8` | 大圓、卡片底色 |
| 天藍（淡） | `#D6E8EE` | 卡片底色 |
| 粉膚（淡） | `#F6DCD2` | 卡片底色、次要按鈕 |
| 淡珊瑚 | `#E9B9A1` | 最後一步的卡片底色 |
| 白 | `#FFFFFF` | 紙張、視窗內部 |

特徵：
- 主角是一個 **具體的實物**（車票、看板、夾板、球拍），有粗的墨色外框線、右下角的陰影，稍微斜放。
- 背景有兩個沒有外框的柔和大圓（一個薄荷、一個奶油黃），一部分超出畫面被裁掉。
- 標題用襯線粗體，其他字用無襯線。
- 色塊是平塗的，**不用漸層**，不用模糊陰影。

### B 暖色紙感

| 用途 | 色碼 |
| --- | --- |
| 紙底 | `#F5F0E6` |
| 墨色 | `#26231E` |
| 次要文字 | `#6B655A` |
| 陶土紅（重點色） | `#C96442` |
| 灰藍 | `#6F8FA8` |
| 灰綠 | `#7F9A83` |
| 芥末黃 | `#D9A441` |
| 沙色（分隔、次要按鈕） | `#EBE3D3` |
| 卡片底 | `#FBF8F1` |

特徵：圓角大卡片、襯線粗體標題、編號圓點、簡單的幾何小圖示（火車、齒輪、資料夾、盾牌、瀏覽器視窗）。

做 **程式視窗** 時用這一套：頂端一條陶土紅色帶配白字標題，下面是編號的卡片（「1　要搭哪一班」），字要大（內文 14pt），右下角一顆陶土紅的主要按鈕、旁邊一顆沙色的取消按鈕。

### C 北歐雪地

| 用途 | 色碼 |
| --- | --- |
| 天空（背景） | `#DCE4E6` |
| 灰藍（主體） | `#4A5D6B` |
| 米白 | `#F4F1EA` |
| 深石板（最深的部分） | `#2E3B45` |
| 杉綠 | `#5F7F73` |
| 陶粉（重點色） | `#D98C7A`、`#C4705C` |

特徵：**沒有外框線**，靠色塊疊出形狀；有場景（杉樹、雪丘、飄雪）。

---

## 3. 畫布與版面

所有圖寬度固定 **1000**，高度看內容。

| 圖的種類 | 尺寸 | 例子 |
| --- | --- | --- |
| 首圖 | 1000 × 360 | repo 最上面那張 |
| 一排三張卡片的步驟圖 | 1000 × 330 | 三個步驟 |
| 兩排卡片的流程圖 | 1000 × 560 | 六個步驟 |
| 視窗示意加三個重點 | 1000 × 480 | 畫一個視窗，右邊三張小卡 |
| 其他說明圖 | 1000 × 430 上下 | 下載流程、發布流程 |

固定的位置（說明圖）：

| 元素 | 位置與大小 |
| --- | --- |
| 背景 | 整張一個圓角矩形，`rx="28"`，填底色 |
| 左右留白 | 50（內容從 x=50 到 x=950） |
| 大標題 | `x=50 y=62`，襯線粗體 30px |
| 副標題 | `x=50 y=92`，無襯線 17px，次要文字色 |
| 內容開始 | `y=120` |
| 底部留白 | 最下面的元素往下再留 40 |

三欄卡片的格線：卡片寬 280、高 170、圓角 20，三張的 x 是 **50、360、670**，中間各空 30（箭頭畫在這 30 裡）。第二排的 y 是 346。

圖層順序（先畫的在下面）：背景 → 大圓 → 連接線和箭頭 → 卡片 → 卡片裡的字 → 最上層的標註。

---

## 4. 字

不能載入外部字型，所以用字型清單，讓每台電腦各自挑到有的字型。**每個 SVG 都要放這一段：**

```xml
<style>
  .serif { font-family: Georgia, 'Noto Serif TC', 'Noto Serif CJK TC', 'Songti TC', 'PMingLiU', serif; }
  .sans  { font-family: 'Helvetica Neue', Helvetica, Arial, 'Noto Sans TC', 'Noto Sans CJK TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif; }
  .mono  { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, 'Noto Sans TC', 'Noto Sans CJK TC', monospace; }
</style>
```

| 用途 | 字體 | 大小 |
| --- | --- | --- |
| 首圖的大標題 | 襯線粗體 | 44 到 50px（標題短就用 50） |
| 首圖的小字標語（英文大寫） | 無襯線粗體，`letter-spacing="3"`，珊瑚色 | 15px |
| 首圖的一行說明 | 無襯線 | 21px |
| 說明圖的大標題 | 襯線粗體 | 30px |
| 卡片標題 | 襯線粗體 | 20 到 23px |
| 卡片內文、說明小字 | 無襯線 | 14 到 15px |
| 指令、檔名、時間 | 等寬 | 15px |
| 圖上最小的字 | | **不小於 12px** |

### 字會不會超出去：先算再畫

SVG 的文字不會自動換行，也不會自動縮小。**寫每一行字之前先估寬度：**

- 一個中文字的寬度 ≈ 字級。15px 的字，10 個中文字約 150px。
- 一個英文字母或數字的寬度 ≈ 字級的 0.6 倍。44px 的 `weekly_report`（13 個字元）約 340px。
- 估出來的寬度要比容器窄，左右至少各留 14px。
- 放不下就 **刪字**，不要縮小字級，也不要把字擠出框。
- 需要兩行就寫兩個 `<text>`，行距約字級的 1.35 倍。

圓角標籤（膠囊）的寬度 = 文字寬度 + 30。置中的字用 `text-anchor="middle"`，x 放在容器正中間。

### 圖上寫什麼

- 一張卡片最多三樣：標題、一格重點、一行說明。
- 用使用者看得到的字，例如按鈕上真的寫的「開始」「訂票」。
- 範例資料用假的：身分證字號寫 `A123456789`，不要放真的姓名、電話、信箱、公司內部資料。

---

## 5. 常用元件

下面是片段，放進 `<svg>` 裡用。色碼是風格 A 的。

**背景**

```xml
<rect width="1000" height="430" rx="28" fill="#F7F5EF"/>
```

**編號卡片**（280 × 170）

```xml
<rect x="50" y="120" width="280" height="170" rx="20" fill="#D6E8EE"/>
<circle cx="86" cy="156" r="19" fill="#4E8FA8"/>
<text x="86" y="162" text-anchor="middle" class="sans" font-size="18" font-weight="700" fill="#F7F5EF">1</text>
<text x="118" y="164" class="serif" font-size="23" font-weight="700" fill="#1F3B3A">卡片標題</text>
<rect x="70" y="190" width="240" height="34" rx="10" fill="#F7F5EF"/>
<text x="84" y="212" class="sans" font-size="15" fill="#1F3B3A">一格重點</text>
<text x="72" y="258" class="sans" font-size="15" fill="#5E7472">一行說明</text>
```

卡片底色和圓點顏色的搭配：天藍 `#D6E8EE` 配 `#4E8FA8`、薄荷 `#CFE6DC` 配 `#3E8E7E`、奶油黃 `#F8E6B8` 配 `#E9B44C`、淡珊瑚 `#E9B9A1` 配 `#E86A4F`。

**要人注意的那一步**：不填色，改成珊瑚色虛線框。一張圖只能有一個。

```xml
<rect x="671.5" y="121.5" width="277" height="167" rx="20" fill="#F7F5EF" stroke="#E86A4F" stroke-width="3" stroke-dasharray="9 7"/>
```

**箭頭**：先在 `<defs>` 定義箭頭，再畫線。

```xml
<marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
  <path d="M0 0 L10 5 L0 10 Z" fill="#1F3B3A"/>
</marker>

<line x1="334" y1="205" x2="356" y2="205" stroke="#1F3B3A" stroke-width="2.5" marker-end="url(#arrow)"/>
<!-- 從第一排最右邊繞到第二排最左邊 -->
<path d="M810 290 V314 H190 V336" fill="none" stroke="#1F3B3A" stroke-width="2.5" marker-end="url(#arrow)"/>
```

**視窗外框**（畫程式視窗或瀏覽器）

```xml
<rect x="50" y="120" width="440" height="320" rx="16" fill="#FFFFFF" stroke="#1F3B3A" stroke-width="2.5"/>
<path d="M50 154 V136 Q50 120 66 120 H474 Q490 120 490 136 V154 Z" fill="#1F3B3A"/>
<circle cx="74" cy="137" r="5" fill="#E86A4F"/>
<circle cx="92" cy="137" r="5" fill="#E9B44C"/>
<circle cx="110" cy="137" r="5" fill="#3E8E7E"/>
```

**輸入欄位和按鈕**

```xml
<text x="150" y="225" text-anchor="end" class="sans" font-size="14" fill="#1F3B3A">出發站</text>
<rect x="160" y="206" width="150" height="28" rx="6" fill="#F7F5EF" stroke="#1F3B3A" stroke-width="1.5"/>
<text x="172" y="225" class="sans" font-size="14" fill="#1F3B3A">臺北</text>

<rect x="160" y="394" width="90" height="32" rx="6" fill="#E86A4F"/>
<text x="205" y="415" text-anchor="middle" class="sans" font-size="15" font-weight="700" fill="#F7F5EF">開始</text>
```

**圓角標籤**

```xml
<rect x="64" y="234" width="90" height="34" rx="17" fill="#CFE6DC"/>
<text x="109" y="256" text-anchor="middle" class="sans" font-size="15" font-weight="600" fill="#1F3B3A">不用手寫</text>
```

**陰影**：把同一個形狀再畫一次，填墨色、透明度 0.18、往右下移。畫在本體的前一行。

```xml
<rect x="620" y="52" width="240" height="270" rx="18" fill="#1F3B3A" opacity="0.18" transform="translate(8 10)"/>
<rect x="620" y="52" width="240" height="270" rx="18" fill="#E9B44C" stroke="#1F3B3A" stroke-width="4"/>
```

線條粗細：首圖裡的實物外框 4、視窗外框和箭頭 2.5、小欄位 1.5。線頭和轉角用圓的（`stroke-linecap="round" stroke-linejoin="round"`）。

---

## 6. 首圖怎麼畫

首圖 1000 × 360，分左右兩半。

| 區域 | 放什麼 |
| --- | --- |
| 左半（x 64 到 400） | 由上到下：英文大寫小字標語（y=104）、專案名稱大標題（y=166）、一行中文說明（y=206）、三顆圓角標籤（y=234） |
| 右半（x 560 到 960） | 一個實物主角，斜放 4 到 7 度，有陰影，**畫得很細**（見下面「畫到位」）；旁邊加一個也是實物的配角 |
| 背景 | 右上一個薄荷大圓（半徑約 170），中下一個奶油黃大圓（半徑約 120） |

整張用 `clipPath` 裁成圓角 28，大圓超出的部分才會被切掉。**只有背景的大圓可以被邊緣切掉**；主角和配角要完整留在畫布裡，四邊各留 16px 以上（吸管、天線這種細長的部分也一樣）。

配角是主角的搭檔（手搖杯配集點卡、車票配路線），要 **貼著主角**：和主角的邊緣相距 60px 以內，或稍微重疊。不要讓配角單獨漂在畫面中間或奶油黃大圓上，那樣看起來像放錯位置。

### 主角怎麼選

1. 問自己：這個專案在現實生活中對應到哪一樣 **拿得起來的東西**？訂票 → 車票；排程 → 日曆；報告 → 夾板和清單。
2. 用矩形、圓、簡單的路徑拼出來，再把這樣東西在現實中有的細節一個一個加上去（車票的票頭、打孔線、站名、時間、條碼）。**至少六個**，見下面「畫到位」。
3. 主角上可以有少量的字，但要是有意義的內容（站名、時間），不要寫假文字，也不要和左邊的標題、說明或三顆標籤寫同一句話。同一句話在一張圖上只出現一次。

### 畫到位：細節要夠多

規格全對不代表他喜歡。他看過一張配色、版面、標籤都照規定的珍珠奶茶首圖，只說「還好」。同一個題目再畫三個版本（細節很多的實物、加場景、加有表情的角色），**他選的是細節很多的實物**。差別在這裡：

| | 只得到「還好」的畫法 | 他選的畫法（第 12 節範例一） |
| --- | --- | --- |
| 主角 | 杯子、一張標籤、杯底幾顆珍珠 | 封膜、露在外面的粗吸管、杯裡半透明的那截吸管、奶泡、三塊冰、三排珍珠、號碼貼紙、兩顆水珠、杯壁反光 |
| 主角上的字 | 和左邊標籤一樣的「微冰微糖」 | 「27 號」「大杯 · 外帶」，是這樣東西上真的會印的內容 |
| 配角 | 一顆有笑臉的珍珠，單獨放在畫面中間 | 一張集點卡，十格蓋了六格，墊在杯子後面；杯腳邊三顆掉出來的珍珠 |

所以：

- 主角要數得出 **至少六個真實細節**。畫完自己數一次。不到六個，就再想這樣東西在現實中還有什麼：接縫、蓋子、標籤、刻度、內容物、反光、水珠、陰影。
- **先讓輪廓對，再加細節。** 一塊三角形加幾條橫紋不會自己變成三明治。先畫出這樣東西最好認的樣子（兩片吐司夾著料、切面朝前），把圖縮小來看，只憑輪廓認得出是什麼，才開始加細節。主角和配角都一樣。
- 配角也要是 **有內容的實物**（車票配 12 站的路線、手搖杯配蓋了六格的集點卡），不是裝飾。
- 沒有被要求時，**不要自己加有臉的角色或吉祥物**，也不要把一個主角換成一整個場景。
- 細節多的主角，以它自己的中心當原點來畫（例如杯口正中間是 0,0），最後用一個 `<g transform="translate(...) rotate(...)">` 整組搬到位置上，座標才好算。要畫在容器裡面的東西（飲料、冰塊）用 `clipPath` 裁在容器的形狀裡。

已經用過的主角，**不要重複**：斜放的車票加路線、車站發車看板加時鐘、羽球拍加日曆、訂票小抄卡片、調色盤、財報卡片、手機線圖、邀請卡、儀表板、地球、ETL 三步驟、散佈圖、影片播放器、咖啡杯、證書、程式編輯器、雙線圖、決策樹、機器人對話框、封膜手搖杯加集點卡、夾板上打過分數的考卷加鉛筆。

三顆標籤寫這個專案對使用者的三個好處，各四到五個字，例如「長輩也能用」「免安裝 exe」「自動填表」。

---

## 7. 說明圖怎麼畫

先選版型，再填內容。

| 要說明的事 | 版型 |
| --- | --- |
| 做事的先後順序 | 編號卡片由左到右，用箭頭連起來。超過三步就排兩排 |
| 誰呼叫誰、資料怎麼流 | 幾個方塊加箭頭，箭頭旁邊寫傳的是什麼 |
| 一個視窗或網頁長什麼樣子 | 左邊畫視窗，右邊三張小卡各講一個重點 |
| 兩種做法的差別 | 左右兩欄，同一列比同一件事 |
| 數字的大小或變化 | 長條圖或折線圖，軸和數字要標清楚 |

規則：
- **一張圖只講一件事。** 想講兩件事就畫兩張。
- 最重要的那一步用珊瑚色，其他步驟用淡色卡片。
- 箭頭只能有一種顏色和粗細。
- 程式真的有的畫面，優先放 **真的截圖**（用假資料），示意圖當輔助。

---

## 8. 作業流程

照這個順序做。**他要的是快：一張圖幾分鐘內交出來，最慢不超過五分鐘。** 先想清楚再下筆，寫一次就到位。他嫌過畫太久，時間都花在反覆檢查，不是花在畫。所以量得出來的錯（字超出框、字太小、東西被邊緣切到）交給檢查程式，一秒鐘就有答案，不要自己一行一行對座標。

1. **弄清楚這張圖要讓人看懂哪一件事。** 一句話寫得出來才開始畫。
2. **列出圖上會出現的每一行字。** 先寫成清單，刪到最短。首圖還要列出主角的六個細節。
3. **選版型和尺寸**（第 3、6、7 節）。
4. **排座標。** 先定每個方塊的 x、y、寬、高，再用第 4 節的方法檢查每一行字放不放得下。
5. **寫 SVG，一次寫完。** 從第 12 節的範例改最快。
6. **跑檢查程式，跑到 `PASS`。** 存檔後執行 `python check_svg.py banner.svg`（用法見下面）。`ERROR` 的每一行都要改，改完再跑。最多跑三輪；三輪後還有 `ERROR`，就照樣交付，並把剩下的 `ERROR` 原文附上。
7. **看一次成品（看得到圖片才做）。** 用下面的指令轉成 PNG，整張看一次，只看檢查程式量不出來的事：主角的輪廓像不像、細節夠不夠、整體順不順眼。**這個指令只試一次。** 轉不出來，或你看不到圖片，就跳過這一步：不要去找別的轉檔工具，也不要安裝東西。
8. **有問題一次改完，再跑一次檢查程式。** 看圖總共不超過兩次，不要一小塊一小塊放大看。
9. **交付**：說明檔案放在哪、圖上講了什麼、檢查程式的最後一行是什麼、有沒有哪裡是你不確定的。第 7 步跳過的話，要說「沒有實際看過圖」。檔案已經存好就不用在回覆裡再貼一次整份程式碼，除非對方要你直接貼。

### 檢查程式 `check_svg.py`

它和這份規則放在一起：在正本旁邊，裝成技能後在技能資料夾的 `scripts` 裡（這份檔案最上面寫了它在這台電腦上的完整路徑）。只需要 Python，不用安裝別的東西，一張圖不到一秒。

```
python check_svg.py banner.svg
```

它會量這些，每個問題一行，開頭是 `ERROR` 或 `WARN`，後面是 SVG 檔裡的行號：

| 它會量的 | 沒過是 |
| --- | --- |
| 每一行字有沒有超出自己的框、有沒有跑出畫布、有沒有疊在別的字上、有沒有被後面畫的東西蓋住或被裁切框切掉 | `ERROR` |
| 有沒有比 12px 小的字 | `ERROR` |
| 有外框的物件或矩形有沒有被畫布邊緣切到 | `ERROR` |
| `width`、`height`、`viewBox` 一不一致；有沒有 `<title>`、`<desc>`；有沒有外部的字型、圖片、腳本 | `ERROR` |
| 字離框邊太近、物件離畫布邊緣不到 16px、同一句話寫了兩次、用了規則沒有的色碼 | `WARN` |

`ERROR` 一定要改。`WARN` 看一眼，確實是問題才改（例如從上面垂下來的吊桿本來就會碰到上緣）。

**直接執行它，報什麼就改什麼。** 不要先去讀它的原始碼，也不要自己另外想辦法量字的寬度（查字型檔、寫程式算字寬都不要）。實測過一次：畫圖的 AI 花了四分多鐘研究怎麼精確量字寬，一張圖都沒畫出來。字的寬度照第 4 節估就夠了，估錯的地方檢查程式會告訴你。

**它量不出好不好看。** 主角是不是只有一個實物、細節夠不夠六個、輪廓認不認得出來、配角有沒有貼著主角，還是要你自己照第 6 節和第 9 節判斷。

把 SVG 轉成 PNG 來檢查（Windows，用內建的 Edge，不用另外安裝）：

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless --disable-gpu --hide-scrollbars --screenshot="C:\temp\banner.png" --window-size=1000,360 "file:///C:/temp/banner.svg"
```

`--window-size` 要和這張圖的寬、高一樣。

---

## 9. 交付前的檢查清單

- [ ] `check_svg.py` 的最後一行是 `PASS`。下面有（量）記號的項目它會量，不用自己再對一次。
- [ ] （量）每一行字都在自己的框裡，沒有超出去，也沒有和別的字或線重疊。
- [ ] （量）沒有比 12px 小的字。
- [ ] 珊瑚色只出現在一兩個地方。
- [ ] 同一份文件裡的圖是同一套風格、同一套色碼。
- [ ] 箭頭的頭沒有被卡片蓋住，方向正確。
- [ ] （量）`<svg>` 有寫 `width`、`height` 和 `viewBox`，三個數字一致。
- [ ] （量）有 `<title>` 和 `<desc>`（給螢幕閱讀器，`<desc>` 用一句話描述畫面）。
- [ ] （量）沒有外部的字型、圖片、腳本。整個檔案自己就能顯示。
- [ ] 圖上沒有真的個人資料或公司內部資料。
- [ ] 首圖的主角沒有和別的專案重複。
- [ ] 首圖的主角數得出至少六個真實細節；配角是有內容的實物，不是裝飾，也不是自己加的角色。
- [ ] 把圖縮到一半寬來看，主角和配角只憑輪廓就認得出是什麼。認不出來先改形狀，不要用加細節來補。
- [ ] （量前半）首圖的主角和配角完整在畫布裡，沒有被邊緣切掉；配角貼著主角，沒有單獨漂在空白處。
- [ ] 同一句話沒有在圖上出現兩次（例如標籤上寫過的，主角上不要再寫）。
- [ ] 看得到圖片的話，實際畫出來看過了（最多兩次）。看不了的話，交付時有說明。

---

## 10. 他的喜好與地雷

| 情況 | 要這樣做 |
| --- | --- |
| 他說「換風格」「我要不同的插圖」 | 換掉 **整套設計語言**：畫面主題、構圖、線條、配色一起換。**只換顏色不算**，他為此糾正過兩次。 |
| 圖的規格都對，他卻只說「還好」 | 通常是主角太單薄。照第 6 節「畫到位」把真實細節補到六個以上，再給他看。不要改去加場景或角色。 |
| 他要你提案、還沒決定要哪種 | 一次給 8 到 10 個選項，排成 **一張有編號的對照圖**，讓他報編號。 |
| 畫動物或吉祥物 | 用曲線和正確的比例。用直線多邊形湊出來的他說過「太醜了」。正面對稱的造型（畫一半再鏡射）比側臉好畫，他也比較喜歡。 |
| 他點名某個遊戲、品牌、學校的風格 | 畫原創的畫面去抓那種氣氛。**不照描** 別人的角色、商標、校徽，也不寫它們的名字。 |
| 題材自由發揮 | 他喜歡台灣的日常：臭豆腐、珍珠奶茶、夜市、早餐店、台北 101、柴犬。 |
| 試了新的風格 | 交付時問他喜不喜歡，把他的反應記下來，下次才知道。 |

他看過、可以拿來提案的其他畫風：貼紙風、粉彩、蠟筆、像素畫、剪紙、黑板手寫、等距視角、黑白線稿、朱紅印章。這些還沒有確認他喜歡哪幾種。

---

## 11. 放到 GitHub 的注意事項

- 圖放在專案的 `docs/` 資料夾，首圖叫 `docs/banner.svg`，其他照內容命名（`flow.svg`、`steps.svg`）。
- README 裡用 Markdown 的圖片語法，**不要用 HTML 的 `<img>` 標籤**（有些檢視器會把標籤原樣印出來）：

  ```markdown
  ![執行流程圖](docs/flow.svg)
  ```

- wiki 和 README 不在同一個地方，wiki 裡的圖要寫完整網址：`https://raw.githubusercontent.com/帳號/專案/分支/docs/flow.svg`。
- 改了圖，GitHub 上卻還是舊的：把檔名改掉，README 裡的路徑一起改。
- 首圖放在 README 的第一行，在標題的上面。
- README 的每個大段落配一張圖：做了什麼（流程圖）、怎麼下載和使用、設定畫面。

---

## 12. 完整範例

### 範例一：首圖（1000 × 360）

主角是封膜的手搖杯，配角是集點卡和三顆掉出來的珍珠。這張是他從三個版本裡親自選的，**主角要畫多細，以這張為準**。要畫新的首圖時，保留底色、兩個大圓和左邊的文字結構，把「主角」和「配角」換掉，細節的份量不要少於這張。

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="360" viewBox="0 0 1000 360" role="img" aria-labelledby="t d">
  <title id="t">珍珠奶茶</title>
  <desc id="d">Banner: a sealed cup of bubble tea with ice, pearls, a fat straw and an order sticker, leaning on a stamp card.</desc>
  <defs>
    <clipPath id="card"><rect width="1000" height="360" rx="28"/></clipPath>
    <!-- 杯身的形狀，用來把奶茶、冰塊、珍珠裁在杯子裡 -->
    <clipPath id="cup"><path d="M-76 0 L-58 192 Q-57 204 -45 204 H45 Q57 204 58 192 L76 0 Z"/></clipPath>
    <style>
      .serif { font-family: Georgia, 'Noto Serif TC', 'Noto Serif CJK TC', 'Songti TC', 'PMingLiU', serif; }
      .sans  { font-family: 'Helvetica Neue', Helvetica, Arial, 'Noto Sans TC', 'Noto Sans CJK TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif; }
    </style>
  </defs>
  <g clip-path="url(#card)">
    <!-- 1. 底色，加兩個柔和的大圓 -->
    <rect width="1000" height="360" fill="#F7F5EF"/>
    <circle cx="860" cy="70" r="170" fill="#CFE6DC"/>
    <circle cx="540" cy="350" r="120" fill="#F8E6B8"/>

    <!-- 2. 配角：集點卡，十格蓋了六格。先畫它，杯子才會壓在它上面 -->
    <g transform="rotate(6 897 258)">
      <rect x="822" y="206" width="150" height="104" rx="12" fill="#1F3B3A" opacity="0.18" transform="translate(6 8)"/>
      <rect x="822" y="206" width="150" height="104" rx="12" fill="#FFFFFF" stroke="#1F3B3A" stroke-width="4"/>
      <text x="836" y="232" class="serif" font-size="16" font-weight="700" fill="#1F3B3A">集點卡</text>
      <text x="958" y="231" text-anchor="end" class="sans" font-size="12" fill="#5E7472">滿 10 送 1</text>
      <g stroke="#1F3B3A" stroke-width="2.5">
        <g fill="#E86A4F">
          <circle cx="842" cy="258" r="9.5"/><circle cx="869.5" cy="258" r="9.5"/><circle cx="897" cy="258" r="9.5"/>
          <circle cx="924.5" cy="258" r="9.5"/><circle cx="952" cy="258" r="9.5"/><circle cx="842" cy="286" r="9.5"/>
        </g>
        <g fill="#F7F5EF">
          <circle cx="869.5" cy="286" r="9.5"/><circle cx="897" cy="286" r="9.5"/><circle cx="924.5" cy="286" r="9.5"/><circle cx="952" cy="286" r="9.5"/>
        </g>
      </g>
      <g fill="#F7F5EF">
        <circle cx="842" cy="258" r="3"/><circle cx="869.5" cy="258" r="3"/><circle cx="897" cy="258" r="3"/>
        <circle cx="924.5" cy="258" r="3"/><circle cx="952" cy="258" r="3"/><circle cx="842" cy="286" r="3"/>
      </g>
    </g>

    <!-- 3. 配角：杯腳邊掉出來的三顆珍珠 -->
    <g fill="#1F3B3A"><circle cx="664" cy="322" r="9"/><circle cx="644" cy="331" r="8"/><circle cx="673" cy="337" r="6"/></g>
    <g fill="#F7F5EF" opacity="0.55"><circle cx="661.3" cy="319.3" r="2.3"/><circle cx="641.6" cy="328.6" r="2.1"/><circle cx="671.2" cy="335.2" r="1.6"/></g>

    <!-- 4. 主角：封膜的手搖杯。以杯口正中間當 (0,0) 來畫，杯底在 y=204，最後整組搬到 (742,116) 再轉 -6 度 -->
    <g transform="translate(742 116) rotate(-6 0 100)">
      <!-- 陰影 -->
      <path d="M-76 0 L-58 192 Q-57 204 -45 204 H45 Q57 204 58 192 L76 0 Z" fill="#1F3B3A" opacity="0.18" transform="translate(9 10)"/>
      <!-- 粗吸管露在外面的一截 -->
      <rect x="6" y="-78" width="20" height="74" rx="4" fill="#E9B44C" stroke="#1F3B3A" stroke-width="4" transform="rotate(8 16 0)"/>
      <!-- 杯身先塗白，裡面的東西都裁在杯子的形狀裡 -->
      <path d="M-76 0 L-58 192 Q-57 204 -45 204 H45 Q57 204 58 192 L76 0 Z" fill="#FFFFFF"/>
      <g clip-path="url(#cup)">
        <!-- 奶茶、最上面一層奶泡 -->
        <rect x="-80" y="26" width="160" height="180" fill="#E9B9A1"/>
        <rect x="-80" y="26" width="160" height="8" fill="#F6DCD2"/>
        <!-- 泡在杯子裡的那截吸管，半透明 -->
        <rect x="6" y="-8" width="20" height="186" fill="#E9B44C" opacity="0.45" transform="rotate(8 16 0)"/>
        <!-- 杯壁的反光 -->
        <path d="M-61 44 L-54 128" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity="0.5"/>
        <!-- 三塊冰 -->
        <g fill="#F7F5EF" fill-opacity="0.8" stroke="#1F3B3A" stroke-width="2.5">
          <rect x="-48" y="42" width="30" height="30" rx="6" transform="rotate(-12 -33 57)"/>
          <rect x="-10" y="36" width="30" height="30" rx="6" transform="rotate(10 5 51)"/>
          <rect x="24" y="46" width="30" height="30" rx="6" transform="rotate(24 39 61)"/>
        </g>
        <!-- 三排珍珠，每顆上面一個亮點 -->
        <g fill="#1F3B3A">
          <circle cx="-42" cy="190" r="10"/><circle cx="-21" cy="190" r="10"/><circle cx="0" cy="190" r="10"/><circle cx="21" cy="190" r="10"/><circle cx="42" cy="190" r="10"/>
          <circle cx="-46" cy="171" r="10"/><circle cx="-25" cy="171" r="10"/><circle cx="-4" cy="171" r="10"/><circle cx="17" cy="171" r="10"/><circle cx="38" cy="171" r="10"/>
          <circle cx="-45" cy="153" r="10"/><circle cx="-23" cy="153" r="10"/><circle cx="-1" cy="153" r="10"/><circle cx="21" cy="153" r="10"/><circle cx="43" cy="153" r="10"/>
        </g>
        <g fill="#F7F5EF" opacity="0.55">
          <circle cx="-45" cy="187" r="2.6"/><circle cx="-24" cy="187" r="2.6"/><circle cx="-3" cy="187" r="2.6"/><circle cx="18" cy="187" r="2.6"/><circle cx="39" cy="187" r="2.6"/>
          <circle cx="-49" cy="168" r="2.6"/><circle cx="-28" cy="168" r="2.6"/><circle cx="-7" cy="168" r="2.6"/><circle cx="14" cy="168" r="2.6"/><circle cx="35" cy="168" r="2.6"/>
          <circle cx="-48" cy="150" r="2.6"/><circle cx="-26" cy="150" r="2.6"/><circle cx="-4" cy="150" r="2.6"/><circle cx="18" cy="150" r="2.6"/><circle cx="40" cy="150" r="2.6"/>
        </g>
      </g>
      <!-- 杯身的外框線，畫在內容物之後才不會被蓋住 -->
      <path d="M-76 0 L-58 192 Q-57 204 -45 204 H45 Q57 204 58 192 L76 0 Z" fill="none" stroke="#1F3B3A" stroke-width="4" stroke-linejoin="round"/>
      <!-- 封膜 -->
      <rect x="-84" y="-12" width="168" height="18" rx="8" fill="#E86A4F" stroke="#1F3B3A" stroke-width="4"/>
      <!-- 兩顆水珠 -->
      <g fill="#D6E8EE" stroke="#1F3B3A" stroke-width="2">
        <path d="M0 -7 C 4 -2, 5.5 1, 5.5 3.5 A5.5 5.5 0 1 1 -5.5 3.5 C -5.5 1, -4 -2, 0 -7 Z" transform="translate(57 100)"/>
        <path d="M0 -7 C 4 -2, 5.5 1, 5.5 3.5 A5.5 5.5 0 1 1 -5.5 3.5 C -5.5 1, -4 -2, 0 -7 Z" transform="translate(51 128)"/>
      </g>
      <!-- 號碼貼紙：寫這樣東西上真的會印的內容，不重複左邊的標籤 -->
      <g transform="rotate(-3 2 110)">
        <rect x="-40" y="86" width="84" height="48" rx="8" fill="#FFFFFF" stroke="#1F3B3A" stroke-width="3"/>
        <text x="2" y="108" text-anchor="middle" class="serif" font-size="19" font-weight="700" fill="#1F3B3A">27 號</text>
        <text x="2" y="126" text-anchor="middle" class="sans" font-size="12" fill="#5E7472">大杯 · 外帶</text>
      </g>
    </g>

    <!-- 5. 左邊的文字：小字標語、襯線大標題、一行說明、三顆標籤 -->
    <text x="64" y="104" class="sans" font-size="15" font-weight="700" letter-spacing="3" fill="#E86A4F">TAIWAN · EVERYDAY</text>
    <text x="62" y="166" class="serif" font-size="50" font-weight="700" fill="#1F3B3A">珍珠奶茶</text>
    <text x="64" y="206" class="sans" font-size="21" fill="#5E7472">一杯冰的，珍珠多一點</text>
    <g class="sans" font-size="15" font-weight="600">
      <rect x="64" y="234" width="96" height="34" rx="17" fill="#F6DCD2"/>
      <text x="112" y="256" text-anchor="middle" fill="#1F3B3A">微冰微糖</text>
      <rect x="172" y="234" width="96" height="34" rx="17" fill="#CFE6DC"/>
      <text x="220" y="256" text-anchor="middle" fill="#1F3B3A">大顆珍珠</text>
      <rect x="280" y="234" width="110" height="34" rx="17" fill="#D6E8EE"/>
      <text x="335" y="256" text-anchor="middle" fill="#1F3B3A">三分鐘一杯</text>
    </g>
  </g>
</svg>
```

### 範例二：三個步驟的說明圖（1000 × 330）

三張編號卡片，第三張是「要人注意的那一步」，用珊瑚色虛線框。要畫六個步驟時，高度改成 560，第二排的卡片 y 改成 346。

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="330" viewBox="0 0 1000 330" role="img" aria-labelledby="t d">
  <title id="t">三個步驟</title>
  <desc id="d">Three steps from left to right: read this week's issues, sort them into a table, post the report on Friday.</desc>
  <defs>
    <style>
      .serif { font-family: Georgia, 'Noto Serif TC', 'Noto Serif CJK TC', 'Songti TC', 'PMingLiU', serif; }
      .sans  { font-family: 'Helvetica Neue', Helvetica, Arial, 'Noto Sans TC', 'Noto Sans CJK TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif; }
      .mono  { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, 'Noto Sans TC', 'Noto Sans CJK TC', monospace; }
      .title { font-size: 23px; font-weight: 700; fill: #1F3B3A; }
      .code  { font-size: 15px; fill: #1F3B3A; }
      .note  { font-size: 15px; fill: #5E7472; }
      .num   { font-size: 18px; font-weight: 700; fill: #F7F5EF; }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="#1F3B3A"/>
    </marker>
  </defs>

  <rect width="1000" height="330" rx="28" fill="#F7F5EF"/>

  <text x="50" y="62" class="serif" font-size="30" font-weight="700" fill="#1F3B3A">三個步驟</text>
  <text x="50" y="92" class="sans" font-size="17" fill="#5E7472">weekly_report.py 每週五依序做這三件事</text>

  <!-- 箭頭畫在卡片之間 30px 的空隙裡 -->
  <g stroke="#1F3B3A" stroke-width="2.5" fill="none" marker-end="url(#arrow)">
    <line x1="334" y1="205" x2="356" y2="205"/>
    <line x1="644" y1="205" x2="666" y2="205"/>
  </g>

  <g>
    <rect x="50" y="120" width="280" height="170" rx="20" fill="#D6E8EE"/>
    <circle cx="86" cy="156" r="19" fill="#4E8FA8"/>
    <text x="86" y="162" text-anchor="middle" class="sans num">1</text>
    <text x="118" y="164" class="serif title">讀這週的工作</text>
    <rect x="70" y="190" width="240" height="34" rx="10" fill="#F7F5EF"/>
    <text x="84" y="212" class="mono code">Redmine 週一到週五</text>
    <text x="72" y="258" class="sans note">只讀我負責的項目</text>
  </g>

  <g>
    <rect x="360" y="120" width="280" height="170" rx="20" fill="#CFE6DC"/>
    <circle cx="396" cy="156" r="19" fill="#3E8E7E"/>
    <text x="396" y="162" text-anchor="middle" class="sans num">2</text>
    <text x="428" y="164" class="serif title">整理成表格</text>
    <rect x="380" y="190" width="240" height="34" rx="10" fill="#F7F5EF"/>
    <text x="394" y="212" class="sans code">完成、進行中、卡住</text>
    <text x="382" y="258" class="sans note">逾期的排在最上面</text>
  </g>

  <g>
    <rect x="671.5" y="121.5" width="277" height="167" rx="20" fill="#F7F5EF" stroke="#E86A4F" stroke-width="3" stroke-dasharray="9 7"/>
    <circle cx="706" cy="156" r="19" fill="#E86A4F"/>
    <text x="706" y="162" text-anchor="middle" class="sans num">3</text>
    <text x="738" y="164" class="serif title">貼出週報</text>
    <rect x="690" y="190" width="240" height="34" rx="10" fill="#F6DCD2"/>
    <text x="704" y="212" class="sans code">週五 17:30</text>
    <text x="692" y="258" class="sans note">送出前由你本人看過</text>
  </g>
</svg>
```

---

## 13. 請 AI 畫圖時可以直接貼的話

把這份文件一起給它，再貼下面其中一段，方括號裡換成你的內容。

**畫首圖**

> 請照 drawing_skill.md 的風格 A，替 [專案名稱] 畫一張首圖（1000 × 360）。這個專案是做 [一句話]。三顆標籤寫 [好處一]、[好處二]、[好處三]。主角請選一個和這個專案有關的實物，不要和文件裡列出用過的重複。畫完請跑 check_svg.py 到 PASS，再給我 SVG 的完整程式碼。

**畫流程圖**

> 請照 drawing_skill.md 的風格 A，畫一張 [幾] 個步驟的說明圖。步驟依序是：[步驟一]、[步驟二]、[步驟三]。最需要人注意的是第 [幾] 步，請用珊瑚色虛線框。每張卡片的字先算過寬度，不要超出框。

**換風格**

> 這張圖請照 drawing_skill.md 第 10 節的規則換一種風格：畫面主題和構圖都要換，不能只換顏色。請一次給我 8 個有編號的方向，排成一張對照圖，我再選。
