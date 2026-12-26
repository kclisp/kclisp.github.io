"""Cuts the page's manuscript details out of the library's full-page scans; nothing in the pictures is changed.

    python3 scripts/crops.py <folder of scans>      writes manuscripts/*.jpg

The scans are the Staatsbibliothek zu Berlin's (Public Domain Mark 1.0), one file for each image number below, at full size:
https://content.staatsbibliothek-berlin.de/dc/<number>/full/full/0/default.jpg. Fetch them one at a time, with long pauses: the server blocks an address after a quick run of requests.
Gerber's copies of the English Suites and Mempel's of BWV 816 (leipzig_...) are the Bach-Archiv Leipzig's (CC BY-SA 4.0), saved from its viewer; the last number is the image's in
https://digitalesammlungen.bach-leipzig.de/catalog/4-Bibliothek/r/<number>.
"""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "manuscripts")
CROPS = {                                                       # name -> (image, left, top, right, bottom)
    "807-P1072": ("819554944-0014", 1080, 1300, 1800, 1720), "807-NMus365": ("856891185-0015", 380, 2700, 1230, 3060),
    "813-P225": ("862771390-0096", 1450, 2371, 1996, 2678), "813-P420": ("817461868-0011", 1099, 1096, 1594, 1374),
    "813-P1221": ("821056670-0013", 923, 1277, 1402, 1550), "813-P418": ("770599850-0012", 1833, 1103, 2270, 1394),
    "814-P418": ("770599850-0023", 300, 3080, 900, 3520), "814-P1221": ("821056670-0023", 1080, 850, 1640, 1260), "814-P804": ("779693876-0354", 779, 2782, 1455, 3135),
    "811-2-P1072": ("819554944-0038", 750, 210, 1230, 610), "811-2-NMus365": ("856891185-0046", 800, 310, 1510, 730), "811-2-AmB489": ("833527568-0052", 470, 250, 890, 600),
    "811-20-P1072": ("819554944-0038", 1985, 1160, 2585, 1610), "811-20-NMus365": ("856891185-0046", 680, 2140, 1390, 2560), "811-20-AmB489": ("833527568-0052", 1090, 1210, 1510, 1560),
    "807a-P1072": ("819554944-0017", 1370, 690, 1930, 1000), "807a-NMus365": ("856891185-0019", 440, 2990, 1130, 3480), "807a-P803": ("788472127-0383", 230, 1440, 890, 1950),
    "807a-AmB489": ("833527568-0023", 1080, 850, 1700, 1100), "807a-NMus10484": ("1008957739-0031", 1100, 640, 2130, 1160),
    "812-P224": ("862847516-0001", 1187, 338, 1773, 847), "812-P225": ("862771390-0089", 2157, 1245, 2901, 1780), "812-P418": ("770599850-0008", 988, 1635, 1533, 2078),
    "812-P420": ("817461868-0006", 1275, 1474, 1869, 1936), "812-P1221": ("821056670-0006", 1128, 1661, 1711, 2066),
    "816-P420": ("817461868-0022", 1130, 1930, 1950, 2430), "816-P1221": ("821056670-0042", 560, 1680, 1130, 2060), "816-Mempel": ("leipzig_6462_53793", 325, 1455, 775, 1815),
    "816-1-P420": ("817461868-0022", 915, 130, 1540, 610), "816-1-P1221": ("821056670-0042", 370, 330, 915, 750), "816-1-Mempel": ("leipzig_6462_53793", 440, 190, 805, 505),
    "806-AmB489": ("833527568-0010", 975, 1610, 1320, 1950),
    "808-P1072": ("819554944-0019", 1050, 2240, 1575, 2740), "808-NMus365": ("856891185-0026", 1216, 300, 1904, 810), "808-AmB489": ("833527568-0027", 968, 245, 1584, 615),
    "808-33-P1072": ("819554944-0020", 70, 190, 610, 720), "808-33-NMus365": ("856891185-0026", 2250, 1180, 2870, 1720), "808-33-AmB489": ("833527568-0027", 380, 1560, 900, 1980),
    "808-33-Gerber": ("leipzig_6871_107629", 1390, 955, 1735, 1345), "806-Gerber": ("leipzig_8067_113269", 228, 2320, 448, 2575),
    "808-Gerber": ("leipzig_6871_107629", 690, 360, 1070, 670),
    "811-2-Gerber": ("leipzig_8068_113284", 640, 420, 1120, 720), "811-20-Gerber": ("leipzig_8068_113284", 740, 1370, 1110, 1670), "810-Gerber": ("leipzig_raraI12_48995", 1150, 630, 1385, 895),
    "808-186-P1072": ("819554944-0021", 1890, 2690, 2600, 3180),
    "810-P1072": ("819554944-0036", 110, 2400, 470, 2700), "810-NMus365": ("856891185-0041", 790, 794, 1110, 1100), "810-AmB489": ("833527568-0049", 1925, 1612, 2135, 1885),
}


def main(scans):
    os.makedirs(OUT, exist_ok=True)
    for name, (image, *box) in CROPS.items():
        im = Image.open(os.path.join(scans, image + ".jpg")).convert("RGB")
        assert box[2] <= im.width and box[3] <= im.height, (name, im.size)
        im.crop(box).save(os.path.join(OUT, name + ".jpg"), quality=88)
        print(name, box[2] - box[0], box[3] - box[1])


if __name__ == "__main__":
    main(sys.argv[1])
