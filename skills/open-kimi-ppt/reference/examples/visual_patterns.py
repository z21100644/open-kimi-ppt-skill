"""Build five editable visual page patterns. All content and artwork are synthetic."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from PIL import Image, ImageDraw  # noqa: E402
from pptd_kit import Kit, module_body  # noqa: E402


def draw_station(path):
    """Draw a fictional bicycle service point with three recognizable objects."""
    path.parent.mkdir(parents=True, exist_ok=True)
    image = Image.new("RGB", (1200, 550), "#E7ECE0")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 335, 1200, 550), fill="#C7D5C4")
    draw.polygon([(580, 360), (760, 360), (1060, 550), (310, 550)], fill="#E1CDB0")
    draw.rounded_rectangle((60, 110, 330, 381), 24, fill="#2D5951")
    draw.rounded_rectangle((82, 128, 308, 296), 14, fill="#F4F5DF")
    for y, length in [(160, 148), (195, 181), (230, 105), (262, 148)]:
        draw.rounded_rectangle((106, y, 106 + length, y + 12), 6, fill="#618675")
    draw.line([(195, 379), (195, 449)], fill="#2D5951", width=20)
    for x in (455, 605):
        draw.ellipse((x, 250, x + 116, 366), outline="#2A4744", width=12)
    draw.line([(513, 308), (570, 232), (625, 308), (513, 308), (551, 257),
               (639, 257), (663, 308)], fill="#2A4744", width=9, joint="curve")
    draw.line([(625, 308), (654, 219), (685, 219)], fill="#2A4744", width=9)
    for x in (810, 925, 1040):
        draw.rounded_rectangle((x, 243, x + 64, 396), 14, fill="#54796C")
        draw.rounded_rectangle((x + 12, 258, x + 52, 275), 6, fill="#F0CA8F")
    image.save(path)


def annotated_scene(kit):
    page = kit.page()
    page.header(1, "入口先回答三個取車問題", "站點配置示意")
    scene, notes = kit.layout("split-2-1", 2)
    page.card(*scene, "站點配置")
    page.annotated_image(*module_body(*scene, "card"), "station.png",
                         [(0.19, 0.30), (0.50, 0.47), (0.82, 0.51)])
    page.module({"kind": "list", "title": "現場應查看的資訊", "text": [
        "指引牌<br/>取車與還車方向",
        "備用車<br/>可借狀態與車況",
        "鎖車柱<br/>空位與入鎖提示",
    ]}, *notes, frame="card")
    page.takeaway("指引牌依取車順序呈現方向、車況與空位")
    return page


def interrupted_process(kit):
    page = kit.page()
    page.header(1, "解鎖與還車各有一個等待點", "依實際作業順序定位問題")
    box = kit.layout("single", 1)[0]
    page.card(*box, "租還車流程")
    x, y, w, h = module_body(*box, "card")
    page.steps(x, y, w, h - 85, [["查詢"], ["解鎖"], ["騎乘"], ["還車"]])
    step = w / 4
    for i, label, detail in [(1, "等待付款授權", "逾時可重新授權"), (3, "等待入鎖確認", "紅燈時重插車鎖")]:
        left = x + i * step + 6
        page.pill(left + 6, y + h - 78, step - 24, label, page.th["orange"], filled=True)
        page.text(left, y + h - 38, step - 12, 28, detail, 18,
                  align=["center", "middle"], wrap=False)
    page.takeaway("在等待的當下顯示可採取的下一步")
    return page


def compare_scenarios(kit):
    page = kit.page()
    page.header(2, "尖峰時段換車比等待更快", "各欄使用相同計時口徑，時間越短越好")
    page.modules({"layout": "split-2-1", "modules": [
        {"role": "main", "kind": "table", "title": "平均取車時間（分鐘）",
         "data": {"rows": [["處理選項", "平峰", "尖峰"],
                           ["等待原車", "2", "9"], ["改借備用車", "4", "5"],
                           ["轉往鄰站", "7", "7"]], "col_widths": [2, 1, 1]}},
        {"kind": "list", "title": "切換條件", "text": [
            "平峰先等待<br/>原車的平均等待較短",
            "尖峰改借備用車<br/>確認站內有可用車",
            "無備用車時<br/>先查鄰站車況",
        ]},
    ]}, frame="card")
    page.takeaway("尖峰且有備用車時，優先引導換車")
    return page


def worked_calculation(kit):
    page = kit.page()
    page.header(2, "完借率以有效嘗試為分母", "同一時段、同一站點的嘗試與完成紀錄")
    x, y, w, _ = kit.layout("single", 1)[0]
    page.card(x, y, w, 124)
    cell = w / 3
    for i, (label, unit) in enumerate([
        ("完成借車次數", "計入已解鎖紀錄"),
        ("有效嘗試次數", "計入成功及失敗紀錄"),
        ("完借率", "以百分比呈現"),
    ]):
        left = x + i * cell + 24
        page.title_text(left, y + 18, cell - 48, 52, label, 28,
                        page.th["navy"], align=["center", "middle"], wrap=False)
        page.text(left, y + 78, cell - 48, 30, unit, 18, page.th["gray"],
                  align=["center", "middle"], wrap=False)
    for i, operator in enumerate(["÷", "＝"], 1):
        page.text(x + i * cell - 28, y + 18, 56, 52, operator, 28,
                  page.accent(), align=["center", "middle"], wrap=False)
    for left, width, title, copy in [
        (x, 480, "代入算式", ["完成 45 次 ÷ 有效嘗試 50 次", "45 ÷ 50 × 100% ＝ 90%"]),
        (x + 496, w - 496, "計算範圍", ["扣除測試紀錄", "同一使用者重試時獨立計次"]),
    ]:
        page.module({"kind": "text", "title": title, "text": copy},
                    left, y + 140, width, 170, frame="card")
    page.takeaway("分母口徑固定後，才可比較各站的完借率")
    return page


def evidence_chart(kit):
    page = kit.page()
    page.header(2, "晚間完借率低於九成目標", "站點試行結果｜各時段 100 次有效嘗試")
    page.modules({"layout": "split-2-1", "modules": [
        {"role": "main", "kind": "chart", "title": "各時段完借率",
         "data": {"cols": ["時段", "完借率"], "rows": [["早間", 95], ["午間", 92], ["晚間", 78]],
                  "format": '0"%"', "horizontal": True}},
        {"kind": "list", "title": "判讀與下一步", "text": [
            "試行門檻 90%<br/>早間與午間達標",
            "晚間差 12 個百分點<br/>先核對付款與鎖車紀錄",
            "複測時固定口徑<br/>以相同時段追蹤達標率",
        ]},
    ]}, frame="card")
    page.takeaway("先從晚間未完成的借車紀錄找出常見原因")
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="output PPTD project directory")
    args = parser.parse_args()
    examples = [annotated_scene, interrupted_process, compare_scenarios, worked_calculation, evidence_chart]
    kit = Kit(args.out, total=len(examples), theme="sage-mist", chapters=["情境", "分析"])
    draw_station(args.out / "media" / "station.png")
    for index, example in enumerate(examples, 1):
        page = example(kit)
        page.footer(index, source="示例｜圖像與數據均為編製")
        page.save(f"{index:02d}_{example.__name__}.page")
    kit.write_manifest("visual-patterns.pptd", "自助單車租借｜版型示例")


if __name__ == "__main__":
    main()
