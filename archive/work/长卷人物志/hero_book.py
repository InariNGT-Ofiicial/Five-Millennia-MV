"""Editorial register for the existing film. Every cue names a story, never an extra."""
from pathlib import Path
from dataclasses import dataclass
import json
HOME=Path(__file__).resolve().parent
OUT=HOME.parents[1]/'outputs'/'上下五千年·人物志'
OUT.mkdir(exist_ok=True,parents=True)
R={}
for sheet in ('early','middle','late'):
 for row in (HOME/f'{sheet}_dates.tsv').read_text(encoding='utf-8-sig').splitlines():
  name,life,url,note=row.strip().split('|')
  assert name not in R and url.startswith('https://')
  R[name]=(life,url,note)
TALES={
 '盘古':('三五曆記','《三五历记》叙开天辟地。'),
 '女娲':('太平御覽_(四部叢刊本)/卷之七十八','《太平御览》卷七十八引《风俗通》抟土造人一说。'),
 '炎黄':('史記/卷001','炎帝、黄帝并题。两岸部族是画面意象。'),
 '仓颉':('淮南子/本經訓','《淮南子》作「蒼頡」。'),
 '后羿':('淮南子/本經訓','原典称羿，片中依歌词题后羿。'),
 '精卫':('山海經/北山經','女娃化鸟，衔木石往东海。'),
 '大禹':('孟子/離婁下','据《孟子》禹、稷过门的叙述。'),
 '共工':('淮南子/天文訓','共工触不周山，天柱折。'),
 '尧舜':('尚書/堯典','尧、舜并题。铜鼎承接典籍叙事。')}
for name,(path,note) in TALES.items():
 R[name]=('', 'https://zh.wikisource.org/wiki/'+path,note)
SHORT={'帝辛':'约前1046年卒','姜尚':'生卒待考','褒姒':'生卒待考','周幽王':'前771年卒',
 '老子':'生卒待考','孔子':'前551—前479','勾践':'约前465年卒','商鞅':'约前390—前338',
 '蔺相如':'生卒待考','屈原':'约前340—前278','秦始皇':'前259—前210','胡亥':'前207年卒',
 '陈胜':'前208年卒','虞姬':'生卒待考','张骞':'前114年卒','黄巢':'884年卒','陈圆圆':'生卒存疑'}
LABEL={'秦始皇':'嬴政','炎黄':'炎帝·黄帝','尧舜':'尧·舜'}
@dataclass(frozen=True)
class Story:
 a:float
 b:float
 key:str
 seal:str
 pos:str
 sign:str
 caption:str
 @property
 def name(self):return LABEL.get(self.key,self.key)
 @property
 def dates(self):return SHORT.get(self.key,R[self.key][0])
 @property
 def size(self):return .86 if self.pos in ('SHU','WEI','WU') else .91 if not self.dates else 1
 def as_dict(self):
  life,link,note=R[self.key]
  if self.key=='陈圆圆':life='生卒存疑'
  return dict(start=self.a,end=self.b,name=self.name,seal=self.seal,life=self.dates or '传说人物',caption=self.caption,
              url=link,note=note if note.endswith('。') else note+'。')
# Left and right refer to the screen. No subtitle follows the movement of a supporting actor.
CUTS=[
 (3.44,4.81,'盘古','神话','L','sky','混沌初开'),
 (4.99,6.39,'女娲','神话','R','clay','掌中化生'),
 (6.63,8.37,'炎黄','传说','TL','earth','黄河两岸'),
 (9.40,10.69,'仓颉','传说','L','bone','刻字成日'),
 (10.82,12.31,'后羿','神话','R','sun','十日并出'),
 (12.76,14.53,'精卫','神话','R','feather','衔石东海'),
 (15.93,18.18,'大禹','传说','R','river','治水过门'),
 (18.65,20.32,'共工','神话','L','storm','天柱倾折'),
 (28.25,30.07,'尧舜','传说','R','ding','从铜鼎转入上古'),
 (34.57,37.38,'帝辛','商末','R','fire','鹿台空座与夜火寄写商末'),
 (40.64,43.03,'姜尚','太公','TL','fish','渭水垂钓'),
 (46.67,48.04,'褒姒','西周','L','flower','回眸一幕取烽火故事'),
 (48.51,51.13,'周幽王','西周','L','tower','烽火故事所述的西周末王'),
 (59.15,62.18,'老子','春秋','L','cloud','竹院左侧，倚杖受礼'),
 (60.13,62.28,'孔子','春秋','R','book','竹院右侧，拱手问礼'),
 (65.32,66.91,'勾践','越王','R','jade','会稽与卧薪尝胆'),
 (66.97,68.50,'商鞅','秦国','L','coin','南门徙木，取信于民'),
 (68.56,69.99,'蔺相如','赵国','TR','disc','完璧归赵的使者'),
 (70.02,71.56,'屈原','楚国','R','orchid','汨罗江上的楚辞'),
 (74.92,78.47,'秦始皇','始皇','L','crown','由咸阳宫阶推至秦印'),
 (78.99,80.50,'胡亥','二世','L','flame','宫门将合，灯火渐微'),
 (84.37,86.87,'陈胜','秦末','R','torch','火光中的大泽乡起义'),
 (93.21,94.89,'项羽','西楚','L','horse','乌江的落日与西楚霸王'),
 (95.02,96.31,'虞姬','楚汉','R','moon','乌江的叠影借指垓下之别'),
 (96.43,99.27,'刘邦','汉初','R','seal','汉廷封王'),
 (103.89,105.49,'刘彻','武帝','R','scroll','竹简所指的汉代儒学'),
 (105.56,107.06,'张骞','西汉','L','desert','以河西驼队写出使西域'),
 (107.10,108.61,'霍去病','西汉','TL','hoof','河西疾驰的冠军侯'),
 (108.68,110.18,'司马迁','太史','TL','quill','一笔落在史字上'),
 (111.89,114.70,'刘协','献帝','R','knot','汉末朝局借提线偶呈现'),
 (117.51,120.12,'刘备','蜀','SHU','leaf','三分图左，蜀汉'),
 (117.56,120.12,'曹操','魏','WEI','raven','三分图中，曹魏奠基者，称帝者为曹丕'),
 (117.61,120.12,'孙权','吴','WU','wave','三分图右，孙吴'),
 (120.81,122.43,'司马炎','西晋','L','star','三光合一，借指西晋统一'),
 (128.83,130.30,'杨广','隋帝','L','boat','运河龙舟所指的隋炀帝'),
 (138.73,141.09,'李世民','唐初','L','gate','玄武门后接大唐朝堂'),
 (141.27,144.14,'武则天','武周','R','lotus','宫中人物与无字碑串起女皇的故事'),
 (154.25,157.39,'黄巢','晚唐','R','mum','以菊花题诗人，风车和执花者是叙事意象'),
 (178.54,181.28,'赵匡胤','宋初','R','cup','陈桥黄袍接杯酒'),
 (193.63,196.29,'岳飞','南宋','L','geese','急诏所指的将军，骑马人是驿使'),
 (198.38,200.16,'铁木真','蒙古','R','tent','草原白发与铁骑，成吉思汗'),
 (204.62,207.58,'朱元璋','明初','L','bowl','空碗转应天宫阙，写明太祖的早年'),
 (210.98,213.49,'朱祁镇','英宗','TR','pass','土木堡行迹所指的明英宗'),
 (214.01,216.97,'于谦','明代','R','snow','京师守御的主事者，城上奔走的是守城人'),
 (217.42,220.05,'朱由检','崇祯','R','branch','空袍与煤山，明思宗'),
 (226.68,229.30,'吴三桂','明清','L','game','棋局引向山海关，动机依歌词留疑'),
 (229.54,232.31,'陈圆圆','明清','L','fan','团扇借指圆圆，屏风上的「传言」点出故事性质'),
 (237.30,239.73,'施琅','清初','R','sail','澎湖海面，题签指清代水师将领')]
STORIES=[Story(*r) for r in CUTS]
assert all(s.key in R and 1.20<s.b-s.a<5 for s in STORIES)
assert len({s.key for s in STORIES})==len(STORIES)
def sec(t):return f'{int(t)//60:02d}:{int(t)%60:02d}'
def export():
 rows=[s.as_dict() for s in STORIES]
 md=['# 上下五千年 · 人物题记','','点击人名查看生卒出处或典故。前为公元前，约为推定。只列卒年的条目未采用确切生年。题记指向这段歌词和史事，画面中也有虚构的见证者。','','|镜头|人名|落印|生卒|镜头说明|纪年依据|','|---|---|---|---|---|---|']
 for d in rows:
  md.append('|{t}|[{name}]({url})|{seal}|{life}|{caption}|{note}|'.format(t=sec(d['start']),**d))
 (OUT/'人物题记与出处.md').write_text('\n'.join(md)+'\n',encoding='utf8')
 return rows
if __name__=='__main__':print('cues',len(export()))
