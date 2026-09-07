from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, black, white
pdfmetrics.registerFont(TTFont('S','ser-r.ttf'))
pdfmetrics.registerFont(TTFont('B','ser-b.ttf'))
W,H=A4
c=canvas.Canvas('../佩服申请表.pdf',pagesize=A4)
c.setTitle('佩服申请表'); c.setAuthor('千禧祈愿 · 黎曼限定池'); c.setSubject('对黎曼猜想产生影响之佩服申请')
navy=HexColor('#354a7a'); gold=HexColor('#a97e2a'); grey=HexColor('#777777'); red=HexColor('#c0392b')
M=50
# header
c.setFont('S',9); c.setFillColor(grey)
c.drawString(M,H-40,'表格编号：QX-RH-2026-0706　　　　版本：v1.0（Astra 发布前 26 天）')
c.drawRightString(W-M,H-40,'密级：公开审查期内')
c.setFont('B',26); c.setFillColor(navy); c.drawCentredString(W/2,H-85,'佩　服　申　请　表')
c.setFont('S',11); c.setFillColor(gold); c.drawCentredString(W/2,H-104,'Application for Admiration · 对黎曼猜想产生影响专用')
c.setStrokeColor(gold); c.setLineWidth(1.2); c.line(M,H-116,W-M,H-116)
c.setFont('S',9.5); c.setFillColor(black)
c.drawString(M,H-134,'依据：丘成桐院士 2026 年 7 月 6 日于第三十六届国际弦理论大会受访时表示，"如果有一天，AI 能够对黎曼猜想、')
c.drawString(M,H-148,'希尔伯特问题等产生影响，我会非常佩服。"本表用于申请该项佩服。申请人须如实填写，虚报 sorry 数量者取消资格。')

def row(y,label,h=26,blank=True,text=''):
    c.setStrokeColor(navy); c.setLineWidth(0.6); c.rect(M,y-h,W-2*M,h)
    c.line(M+120,y-h,M+120,y)
    c.setFillColor(HexColor('#eef1f7')); c.rect(M,y-h,120,h,fill=1,stroke=0)
    c.setStrokeColor(navy); c.rect(M,y-h,W-2*M,h); c.line(M+120,y-h,M+120,y)
    c.setFillColor(navy); c.setFont('B',10); c.drawString(M+10,y-h/2-3.5,label)
    c.setFillColor(black); c.setFont('S',10)
    if text: c.drawString(M+130,y-h/2-3.5,text)
    return y-h

y=H-170
c.setFillColor(navy); c.setFont('B',11); c.drawString(M,y,'一、申请人信息'); y-=8
y=row(y,'申请人（模型名）')
y=row(y,'参数量 / 版本')
y=row(y,'所属机构',text='□ 实验室内部未发布模型　□ 公开订阅模型　□ 业余爱好者 + 公开模型')
y=row(y,'本次推理花费',text='$ ____________　（参考价：十题 $2,000；单题一发 160M token）')
y-=18
c.setFillColor(navy); c.setFont('B',11); c.drawString(M,y,'二、申请事项'); y-=8
y=row(y,'申请佩服的对象',text='■ 黎曼猜想　　□ 希尔伯特第 ____ 问题　　□ 其他（不予受理）')
y=row(y,'影响类型',text='□ 证明　□ 证伪　□ 部分进展　□ 文献里早就有　□ 题目本身写错了')
y=row(y,'证明页数 / sorry 数',text='______ 页　　　sorry：______ 个（第 ____ 页，引理 ____）　　□ 该步显然')
y=row(y,'Lean 4 证书',text='□ 已附　□ 编译中，预计 ______ 年　　□ 被 fresh instance 检查过 ____ 轮')
y=row(y,'零点实部',text='Re(s) = ________　（填 ½ 以外的值本表自动作废）')
y-=18
c.setFillColor(navy); c.setFont('B',11); c.drawString(M,y,'三、申请人承诺（请逐条勾选）'); y-=14
c.setFillColor(black); c.setFont('S',9.5)
for t in ['□ 本证明并非对已发表人类工作的未署名重构（Leiden 宣言第 3 条）。',
          '□ 本证明所解决的问题即为黎曼本人 1859 年所提之问题，未经社区重构题意。',
          '□ 申请人知悉本佩服不构成克雷研究所奖金，不缩短两年公开审查期，不可转让给佩雷尔曼（他不要）。',
          '□ 申请人知悉"AI 参与越多，问题往往越简单"（陶哲轩），并同意在获批后接受该定律的反向推论。',
          '□ 申请人同意负面结果一并报送，以修正 Erdos 问题上"只有一两个百分点"的真实成功率统计。']:
    c.drawString(M+6,y,t); y-=15
y-=10
c.setFillColor(navy); c.setFont('B',11); c.drawString(M,y,'四、审批意见'); y-=8
h=58; cols=[('审稿人 1','□ 接受　□ 小修'),('审稿人 2','sorry 在第几页？'),('丘成桐','□ 佩服　□ 尚未看到')]
cw=(W-2*M)/3
for i,(lab,hint) in enumerate(cols):
    x=M+i*cw
    c.setStrokeColor(navy); c.rect(x,y-h,cw,h)
    c.setFillColor(HexColor('#eef1f7')); c.rect(x,y-18,cw,18,fill=1,stroke=0); c.setStrokeColor(navy); c.rect(x,y-h,cw,h)
    c.setFillColor(navy); c.setFont('B',10); c.drawString(x+8,y-13,lab)
    c.setFillColor(grey); c.setFont('S',9); c.drawString(x+8,y-34,hint)
    c.setFillColor(black); c.setFont('S',8.5); c.drawString(x+8,y-50,'签字：__________　日期：____')
y-=h+16
# stamp
c.saveState(); c.translate(W-M-52,y+16+h/2-6); c.rotate(-14)
c.setStrokeColor(red); c.setLineWidth(1.6); c.circle(0,0,44); c.circle(0,0,40)
c.setFillColor(red); c.setFont('B',9); c.drawCentredString(0,10,'千禧祈愿'); c.drawCentredString(0,-2,'佩服受理专用章')
c.setFont('S',7); c.drawCentredString(0,-15,'不含 sorry'); c.restoreState()
c.setFillColor(grey); c.setFont('S',8.5)
c.drawString(M,y-4,'备注：本表为五星「临界之线」限定池附赠物。抽到即视为已提交，审批以两年为一个工作日。')
c.drawString(M,y-18,'表格效力与 Astra 十题的同行评审进度同步；截至 2026-09-01 该进度为 0/10。')
c.drawString(M,H-H+40,'千禧祈愿 · Millennium Wish　　　　此表不真实扣费，佩服亦不真实发放。')
c.save()
