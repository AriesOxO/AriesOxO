"""使用 Pillow 绘制像素夜景，运行目录为仓库根目录。"""
from PIL import Image, ImageDraw, ImageFont
import random

sky = Image.new('RGB', (400, 128))
d = ImageDraw.Draw(sky)
rng = random.Random(17)
for y in range(128):
    d.line((0,y,400,y), (12+y//2, 11+y//5, 42+y))
for _ in range(180):
    d.point((rng.randrange(400),rng.randrange(105)), rng.choice(['#65629b','#9f8bd6','#e3d6ff']))
for r,c in [(61,'#48317c'),(53,'#614093'),(45,'#9360b6'),(39,'#ff98bb')]:
    d.ellipse((306-r,62-r,306+r,62+r), c)
for y in range(24,99):
    w = int((39**2-(62-y)**2)**.5)
    if y<61 or y%7>1:
        d.line((306-w,y,306+w,y),(255,226-(y-24)*2,148))
for layer,color in enumerate(['#392561','#22184a','#100f2d']):
    for x in range(0,400,12):
        y=rng.randrange(68,101)+layer*10
        d.rectangle((x,y,x+12,128),color)
        if rng.random()<.4:
            d.line((x+6,y,x+6,y-10),color)
            d.point((x+6,y-10),'#ff98ac')
        for a in range(x+2,x+12,4):
            for b in range(y+3,128,5):
                if rng.random()<.35:
                    d.line((a,b,a+1,b),rng.choice(['#7275db','#ec7ba6','#69c9eb']))
d.rectangle((245,109,399,128),'#09091e')
d.line((245,109,399,109),'#ff91c1')
d.rounded_rectangle((17,17,205,99),5,'#0f1028','#8676ce')
for x,c in zip([28,35,42],['#ff839f','#ffdb92','#6bf6da']):
    d.ellipse((x-2,24,x+2,28),c)
d.line((18,34,204,34),'#343156')
font=ImageFont.truetype("consolab.ttf",11)
d.text((58,20),'ariesoxo ~ /dev',font=font,fill='#b5b1e3')
d.text((29,80),'FULL STACK  /  INDIE DEV',font=font,fill='#80efe9')
for i,letter in enumerate(['11111/10101/10101/10101/10101','11111/10000/11110/10000/11111','01110/10001/10001/10001/01110','10001/10001/10101/10101/11111']):
    for y,row in enumerate(letter.split('/')):
        for x,v in enumerate(row):
            if v=='1':
                a,b=30+i*34+x*5,46+y*5
                d.rectangle((a+2,b+2,a+6,b+6),'#9d56dc')
                d.rectangle((a,b,a+4,b+4),'#faf5ff')
frames=[]
for t in range(16):
    im=sky.copy()
    d=ImageDraw.Draw(im)
    if t%4<2:
        d.rectangle((169,67,183,71),'#69f9e3')
    for x,y,n in [(227,34,0),(371,19,2),(251,58,4),(114,9,6)]:
        r=abs((t+n)%8-4)
        d.line((x-r,y,x+r,y),'#ffecff')
        d.line((x,y-r,x,y+r),'#ffecff')
    ink='#0b0b23'
    d.line([(321,104),(343,104),(350,97),(350,88),(355,83),(359,83+abs(t-8))],ink,8)
    d.ellipse((286,70,328,116),ink)
    d.polygon([(280,65),(280,40),(295,51),(314,51),(330,40),(330,69),(323,80),(287,80)],ink)
    d.polygon([(283,47),(292,54),(283,58)],'#db74af')
    d.polygon([(327,47),(318,54),(327,58)],'#db74af')
    for x in (291,314):
        d.rectangle((x,62,x+5,62 if t==10 else 68),'#61ffed')
    d.rectangle((303,70,307,71),'#ff9eb6')
    for y in (69,74):
        d.line((275,y,286,y),'#c5a0ed')
        d.line((324,y,335,y),'#c5a0ed')
    d.line([(294,83),(305,86),(319,83)],'#ef668c',3)
    d.rectangle((303,86,307,90),'#ffd480')
    frames.append(im.resize((1200,384),Image.Resampling.NEAREST))
frames[0].save('assets/meow.gif',save_all=True,append_images=frames[1:],duration=220,loop=0)
