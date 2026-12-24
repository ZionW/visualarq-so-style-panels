# SO-STYLE 面板 for VisualARQ

把 Panasonic SO-STYLE 開關插座面板做成 VisualARQ 的可變元件：放一個面板，就能在「內容」面板切換類型、顏色、方向、高度與水電圖示。
概念與資料來自 [so-style-rhino](https://github.com/ZionW/so-style-rhino)。

![預覽](預覽.png)

- 15 種面板 × 3 色 × 直式、橫式、朝上
- 附平面水電圖示與高度標註
- 型號、款式、高度等屬性可隨 IFC 匯出

## 快速開始

需要 Rhino 8 與 VisualARQ 3。

1. 下載 [`SO-STYLE面板.val`](SO-STYLE面板.val)。
2. 在自己的檔案執行 `vaStylesImport`，按「瀏覽」選這個檔案，展開「多元素樣式」，勾選底下的 `SO-STYLE面板` 後匯入（「多元素樣式」會自動一起勾選）。
3. 執行 `vaElement`，把「樣式」改成 `SO-STYLE面板`，點選位置。

選取面板後，在「內容」面板的「輸入參數」調整類型、顏色、方向、高度與圖示：

![在 Rhino 8 選取面板並調整參數](操作畫面.webp)

完整說明見 [使用說明.md](使用說明.md)。

## 檔案

| 檔案 | 用途 |
|---|---|
| `SO-STYLE面板.val` | 樣式檔，一般使用只需要這個 |
| `SO-STYLE範例.3dm` | 6 個面板的展示檔 |
| `SO-STYLE面板.gh` | Grasshopper 定義，修改元件時使用 |
| `設定材質.py` | 設定圖層與材質 |

Panasonic 與 SO-STYLE 為其各自權利人的商標，本專案並非官方產品。
