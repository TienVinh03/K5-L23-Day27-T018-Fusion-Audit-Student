"""Build the required five-page, image-free practice PDF. Holdout is pending.

Run: python ket-qua/tao_slide.py
Read flags/audit before building; this draft deliberately has no holdout result.
"""
import csv
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"ket-qua"
W,H=1280,720
M=56
NAVY=colors.HexColor("#17324d")
BLUE=colors.HexColor("#166c9c")
GRAY=colors.HexColor("#556878")
LIGHT=colors.HexColor("#edf3f6")
AMBER=colors.HexColor("#9a5e13")

def tidy(text):
    text=re.sub(r"\b(track|frame|sequence|của|cả|box|CVAT)(?=\d)",r"\1 ",str(text),flags=re.I)
    return text


def load(name):
    with (OUT/name).open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))


def main():
    for font,file in [("Arial","arial.ttf"),("ArialBold","arialbd.ttf"),("ArialItalic","ariali.ttf")]:
        pdfmetrics.registerFont(TTFont(font,str(Path("C:/Windows/Fonts")/file)))
    flags=sum((load(f"flags_{n:02d}.csv") for n in range(1,5)),[])
    audit=load("audit_log.csv")
    assert len(flags)==8 and all(r["checked"]==r["correct"]=="yes" for r in flags)
    assert len(audit)==23
    c=canvas.Canvas(str(OUT/"present.pdf"),pagesize=(W,H))
    c.setTitle("T018 - Day 27 Fusion Audit - Practice, cho holdout")
    c.setAuthor("T018 - Fusion Audit")
    body=ParagraphStyle("body",fontName="Arial",fontSize=20,leading=28,textColor=NAVY)
    def para(text,x,y,width,size=20,color=NAVY,bold=False):
        style=ParagraphStyle("p",parent=body,fontName="ArialBold" if bold else "Arial",fontSize=size,
                             leading=size*1.32,textColor=color)
        p=Paragraph(escape(tidy(text)),style); _,h=p.wrap(width,H)
        p.drawOn(c,x,y-h)
        return h
    def page(title,subtitle,num,source):
        assert not title.endswith(".") and pdfmetrics.stringWidth(title,"ArialBold",34)<=W-2*M
        c.setFillColor(colors.white); c.rect(0,0,W,H,fill=1,stroke=0)
        c.setFillColor(GRAY); c.setFont("Arial",13); c.drawString(M,H-34,"T018 / Day 27 / Kiểm định Camera - LiDAR")
        c.setFillColor(NAVY); c.setFont("ArialBold",34); c.drawString(M,H-89,title)
        para(subtitle,M,H-112,W-2*M,20,GRAY)
        c.setFont("ArialItalic",11); c.setFillColor(GRAY); c.drawString(M,30,source)
        c.setFont("Arial",12); c.drawRightString(W-M,30,f"{num}/5")
    def table(rows,widths,x,y,size=19,maxh=480):
        style=ParagraphStyle("cell",parent=body,fontSize=size,leading=size*1.2)
        hstyle=ParagraphStyle("header",parent=style,fontName="ArialBold",textColor=colors.white)
        cells=[[Paragraph(escape(tidy(v)),hstyle if i==0 else style) for v in row] for i,row in enumerate(rows)]
        t=Table(cells,colWidths=widths,hAlign="LEFT")
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("VALIGN",(0,0),(-1,-1),"TOP"),
            ("LEFTPADDING",(0,0),(-1,-1),12),("RIGHTPADDING",(0,0),(-1,-1),12),
            ("TOPPADDING",(0,0),(-1,-1),10),("BOTTOMPADDING",(0,0),(-1,-1),10),
            ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LIGHT]),
            ("LINEBELOW",(0,0),(-1,0),1,NAVY)]))
        _,height=t.wrap(sum(widths),H)
        assert height<=maxh,(height,maxh)
        assert y-height>=60,(y,height)
        t.drawOn(c,x,y-height)
        return height

    page("Ngưỡng có căn cứ từ 41 track practice",
         "Nhánh A. Bản thực hành đã đối chiếu, chờ thành viên xác nhận và holdout",1,
         "Nguồn: Bảng sức khỏe track, chẩn đoán và báo cáo kiểm tra của T018")
    table([["Ngưỡng","Chọn","Căn cứ trên sequence 01-04"],
        ["Calibration","0,5°","Tiêu chí cố định, tương đương 8,727 px ở fx = 1000"],
        ["Số frame liên tiếp","3","Cam03/01 vượt tiêu chí trong 12 frame từ 8 đến 19"],
        ["Gap xe chạy - xe đỗ","6 px","Các camera/sequence khác tối đa 4,482 px"],
        ["Size CV","0,05","40/41 track ≤ 0,0210. Track3/01 đạt 0,1111"],
        ["Yaw jump","120°","40/41 track không nhảy yaw. Track2/03 nhảy 180°"],
        ["Tốc độ bước tối đa","50 m/s","39/41 track ≤ 14,067 m/s. Track4/6 của03 khoảng 84 m/s"],
        ["Thiếu hỗ trợ LiDAR","3 frame","Track90/04 có 0 điểm trong 8 frame liên tiếp"]],
        [280,130,758],M,542,size=18.5,maxh=430)
    para("Nhóm giữ các giá trị mặc định, bổ sung lý do bằng số. Chưa dùng sequence 05 để chọn ngưỡng.",M,103,1168,18,BLUE)
    c.showPage()

    page("8/8 cờ xác nhận trong mẫu đã xem",
         "23/30 lượt ảnh. Hai cờ implied_speed cùng thuộc một sự kiện đổi ID",2,
         "Nguồn: Flags 01-04, nhật ký 23 lượt và bản đồ cờ - bằng chứng")
    names=["calib_step","moving_only","size_plausible","size_drift","yaw_flip","implied_speed","no_support"]
    data=[["Luật","Cờ đã xem","Đúng/đã xem"]]
    for name in names:
        n=sum(r["rule"]==name for r in flags); data.append([name,n,f"{n}/{n}"])
    table(data,[310,170,180],M,533,size=19,maxh=435)
    para("Một cờ đúng",766,524,455,24,BLUE,True)
    para("Track3/01 tại frame 9 và 10: L đổi 4,35 → 5,44 m (+25%). Cụm điểm không giãn tương ứng.",766,480,455,22)
    para("Cờ sai: chưa tìm thấy",766,355,455,24,AMBER,True)
    para("0 cờ sai trong 8 cờ đã xem. Nhóm chưa có ví dụ sai để trình bày.",766,310,455,22)
    para("8/8 là precision của mẫu cờ này. Chưa có mẫu số để tính recall toàn bộ lỗi.",766,204,455,19,GRAY)
    c.showPage()

    page("Tách calibration khỏi lệch đồng bộ",
         "So xe đỗ và xe chạy trong cùng camera, cùng cửa sổ thời gian",3,
         "Nguồn: Bảng residual, lượt CVAT và hình chiếu từ geometry của đề trên ảnh đã ghi lượt")
    para("01 / cam03: cả hai nhóm cùng tăng",M,540,556,24,BLUE,True)
    table([["Cửa sổ","Đỗ (px)","Chạy (px)"],["Frame 0-7","1,371","2,889"],
           ["Frame 8-19","18,707","20,528"]],[266,145,145],M,492,size=20,maxh=190)
    para("SNS từ frame 8",M,314,556,25,BLUE,True)
    para("Cuboid ôm LiDAR. Hình chiếu xe đỗ và xe chạy cùng lệch trái so với thân xe.",M,265,556,21)
    para("03 / cam05: xe chạy lệch nhiều hơn",668,540,556,24,BLUE,True)
    table([["Frame / track1,7","Đỗ (px)","Chạy (px)"],["0","3,86","18,36"],
           ["9","3,54","9,42"],["10","4,22","6,25"]],[266,145,145],668,492,size=20,maxh=240)
    para("SNS ở khoảng cờ 0-9",668,266,556,25,BLUE,True)
    para("Giữ Hold đoạn 10-19 để kiểm timestamp. Cờ ngừng báo chưa chứng minh hết lỗi.",668,217,556,21)
    para("CVAT2.74.1 hiện ảnh context. Các đường chiếu hỗ trợ dựng bằng script của lab, không phải overlay native.",M,111,1168,17.5,GRAY)
    c.showPage()

    page("Sequence 05 đã nhận ZIP, chờ khóa tag",
         "Chưa chạy holdout. Chưa có tag lock-d27 vì các thành viên sẽ tự commit output",4,
         "Nguồn: Trạng thái dữ liệu và hồ sơ chuẩn bị khóa ngưỡng của T018")
    para("Chưa có kết quả để đánh giá",M,540,1168,38,AMBER,True)
    steps=[("1","Nhận đủ commit T1-T3","Vinh kiểm đúng commit chứa ngưỡng, health, flags và bằng chứng."),
           ("2","Khóa và push lock-d27","Coach nhận tag trước khi phát hoặc cho chạy sequence 05."),
           ("3","Chạy đúng một lần","Mạnh dùng ngưỡng của tag, ghi kết quả thật và cập nhật slide này.")]
    for i,(number,title,detail) in enumerate(steps):
        y=444-i*98
        c.setFillColor(BLUE); c.circle(79,y-18,20,fill=1,stroke=0)
        c.setFillColor(colors.white); c.setFont("ArialBold",20); c.drawCentredString(79,y-25,number)
        para(title,121,y+3,1100,25,NAVY,True)
        para(detail,121,y-34,1100,20,GRAY)
    para("Còn 7 lượt ảnh cho holdout",M,123,1168,26,BLUE,True)
    para("Đầu ra flags_holdout.csv và quyết định của 05 sẽ bổ sung sau lần chạy thật.",M,79,1168,19,GRAY)
    c.showPage()

    page("Quyết định theo đơn vị nhỏ nhất",
         "Mỗi Rework/Hold có điều kiện kiểm lại. Sequence02 Release theo số đo và mẫu đã xem",5,
         "Nguồn: Phiếu QC 15 dòng và quyết định bàn giao. Phần05 còn chờ holdout")
    table([["Seq","Phạm vi","Quyết định","Điều kiện chính"],
        ["01","Track3, frame10-19","Rework/LBL","Đo lại kích thước, giữ ổn định và ôm cụm điểm"],
        ["01","cam03, frame8-19","Rework/SNS","Sửa calibration, kiểm cả xe đỗ và xe chạy"],
        ["02","Cả3 camera, frame0-19","Release","Giữ giới hạn lấy mẫu và mở lại nếu có bằng chứng mới"],
        ["03","Track2, frame6-9","Rework/LBL","Sửa hướng nhãn, đối chiếu chuỗi trước và sau"],
        ["03","Cặp track4/6, bước11-12","Rework/LBL","Sửa ID, soát liên tục tới cuối sequence"],
        ["03","cam05, frame0-9","Rework/SNS","Kiểm timestamp, sửa đồng bộ ảnh - LiDAR"],
        ["03","cam05, frame10-19","Hold","Kiểm tiếp sau sửa, chưa kết luận đoạn này sạch"],
        ["04","Track5, frame0-19","Rework/LBL","Đo lại box9,5m theo thân xe và điểm"],
        ["04","Track90, frame4-11","Rework/LBL","Soát nguồn ghost, sửa/loại sau đối chiếu"],
        ["05","Cả3 camera","Hold","Khóa tag, chạy và xác nhận holdout thật"]],
        [60,330,170,608],M,535,size=17.5,maxh=465)
    c.showPage()
    c.save()
    print(OUT/"present.pdf")


if __name__=="__main__": main()
