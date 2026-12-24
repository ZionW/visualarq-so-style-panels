#! python 3
# 建好「SO-STYLE面板」元件樣式後執行一次：替各部件指定圖層（顏色）與材質。
# Rhino 8：指令 ScriptEditor 開啟本檔後執行。
import clr
clr.AddReference("VisualARQ.Script")
import VisualARQ
import Rhino
import System
from System.Drawing import Color

STYLE = "SO-STYLE面板"
va = VisualARQ.Script
doc = Rhino.RhinoDoc.ActiveDoc

# 部件名稱: (圖層, 顏色, 是否指定材質)。色值與圖示圖層名稱取自原專案。
PARTS = {
    "面板_霧黑": ("開關插座::霧黑", (38, 38, 38), True),
    "面板_霧灰": ("開關插座::霧灰", (118, 118, 120), True),
    "面板_霧白": ("開關插座::霧白", (240, 240, 237), True),
    "指示燈": ("開關插座::指示燈", (235, 235, 235), True),
    "孔位": ("開關插座::孔位", (20, 20, 20), True),
    "平面外框": ("開關插座::平面外框", (0, 0, 0), False),
    "圖示_110V": ("2D水電圖示::110V", (200, 30, 30), False),
    "圖示_220V": ("2D水電圖示::220V", (20, 80, 200), False),
    "圖示_110V專迴": ("2D水電圖示::110V專迴", (170, 40, 160), False),
    "圖示_220V專迴": ("2D水電圖示::220V專迴", (65, 65, 180), False),
    "圖示文字": ("2D水電圖示::文字", (0, 0, 0), False),
    "高度標註": ("2D水電圖示::高度標註", (0, 0, 0), False),
}


def layer(path, color):
    """依完整路徑取得圖層，沒有就建立；已存在的圖層不更動。"""
    parent = System.Guid.Empty
    names = path.split("::")
    index = -1
    for depth, name in enumerate(names):
        index = doc.Layers.FindByFullPath("::".join(names[:depth + 1]), -1)
        if index < 0:
            new = Rhino.DocObjects.Layer()
            new.Name = name
            new.ParentLayerId = parent
            new.Color = color if depth == len(names) - 1 else Color.Black
            index = doc.Layers.Add(new)
        parent = doc.Layers[index].Id
    return index


def material(name, color):
    name = "SO-STYLE_" + name
    index = doc.Materials.Find(name, True)
    if index >= 0:
        return index
    m = Rhino.DocObjects.Material()
    m.Name = name
    m.DiffuseColor = color
    return doc.Materials.Add(m)


def update_placed(style):
    """重建設定前就已放置的面板，否則它們會維持舊的圖層與材質。"""
    settings = Rhino.DocObjects.ObjectEnumeratorSettings()
    settings.HiddenObjects = False
    settings.LockedObjects = False
    ids = [o.Id for o in list(doc.Objects.GetObjectList(settings))
           if va.IsGenericElement(o.Id) and va.GetProductStyle(o.Id) == style]
    if not ids:
        return
    doc.Objects.UnselectAll()
    for i in ids:
        doc.Objects.Select(i)
    Rhino.RhinoApp.RunScript("_vaUpdate", False)
    doc.Objects.UnselectAll()
    print("已更新 %d 個已放置的面板" % len(ids))


def main():
    style = va.GetGenericElementStyleId(STYLE)
    if style == System.Guid.Empty:
        print("找不到元件樣式「%s」，請先用 vaElementStyles 建立。" % STYLE)
        return
    done = []
    for part in va.GetSubStyleComponents(style):
        name = va.GetStyleComponentName(part)
        if name not in PARTS:
            continue
        path, rgb, has_material = PARTS[name]
        color = Color.FromArgb(*rgb)
        index = layer(path, color)
        va.SetStyleComponentLayerSource(part, va.LayerSource.FromObject)
        va.SetStyleComponentLayerIndex(part, index)
        va.SetStyleComponentColorSource(part, Rhino.DocObjects.ObjectColorSource.ColorFromLayer)
        # 材質掛在圖層上。若直接指定給部件，每次改參數都會多出一批材質複本。
        if has_material and doc.Layers[index].RenderMaterialIndex < 0:
            doc.Layers[index].RenderMaterialIndex = material(name, color)
        va.SetStyleComponentMaterialSource(part, va.MaterialSource.FromLayer)
        # 上面的函式有時設定成功仍回傳 False，所以讀回來確認。
        if (va.GetStyleComponentLayerIndex(part) == index
                and va.GetStyleComponentColorSource(part) == Rhino.DocObjects.ObjectColorSource.ColorFromLayer
                and va.GetStyleComponentMaterialSource(part) == va.MaterialSource.FromLayer
                and (not has_material or doc.Layers[index].RenderMaterialIndex >= 0)):
            done.append(name)
    update_placed(style)
    doc.Views.Redraw()
    print("已設定：" + "、".join(done))
    missing = [n for n in PARTS if n not in done]
    if missing:
        print("未完成：" + "、".join(missing))


main()
