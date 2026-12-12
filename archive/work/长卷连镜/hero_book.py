"""Editorial register for the existing film. Every cue names a story, never an extra."""
from pathlib import Path
from dataclasses import dataclass
import os
HOME=Path(__file__).resolve().parent
OUT=Path(os.getenv('MV_OUTPUT',HOME.parents[1]/'outputs'/'上下五千年·连镜版'))
OUT.mkdir(exist_ok=True,parents=True)
LINKS={
 '帝辛':'https://www.cssn.cn/skgz/bwyc/202305/t20230530_5641110.shtml',
 '姜尚':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=67529&la=0&powerMode=0',
 '褒姒':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=15609&la=0&powerMode=0',
 '周幽王':'https://ygx.sxu.edu.cn/portals/07z',
 '老子':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=61889&la=0&powerMode=0',
 '孔子':'https://zgjnds.jining.gov.cn/art/2015/4/29/art_62661_2657011.html',
 '勾践':'https://dflt.qdu.edu.cn/__local/1/45/88/8AA7445A95A232A2E93250989A4_5CA1CD12_2F5F04.pdf#page=9',
 '商鞅':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=131776&la=0&powerMode=0',
 '蔺相如':'https://www.mianchi.gov.cn/136963/617099616/2014942.html',
 '屈原':'https://www.kflz.gov.cn/sitesources/nysjwjw/page_pc/xcjd/wh/article2958d501bc524c9aa74a928230fa522c.html',
 '秦始皇':'https://hk.history.museum/sc/web/mh/publications/spa_2011-07-20_01.html',
 '胡亥':'https://chiculture.org.hk/sc/china-five-thousand-years/4400',
 '陈胜':'https://www.zhoukou.gov.cn/page_pc/zjzk/zkyx/rwzk/articleADD58E749CE0480F8AFED38AA38900CA.html',
 '刘邦':'https://www.gjrwls.com/people/20260526/1244010657309786112.html',
 '项羽':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=110262',
 '虞姬':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=163393&la=0&powerMode=0',
 '刘彻':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=63654',
 '张骞':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=116998',
 '霍去病':'https://dfz.shaanxi.gov.cn/zslm/fzzlk/dqcs/201706/P020240925327773844412.pdf#page=27',
 '司马迁':'https://sjyj.wnu.edu.cn/index.htm',
 '刘协':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=82101&la=0&powerMode=0',
 '曹操':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=141475',
 '刘备':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=63616&la=0&powerMode=0',
 '孙权':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=146103',
 '司马炎':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=143104&la=0&powerMode=0',
 '杨广':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=157591&la=0&powerMode=0',
 '李世民':'https://museum.njucm.edu.cn/2024/0103/c6499a122717/page.htm',
 '武则天':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=159780&la=0&powerMode=0',
 '黄巢':'https://dict.revised.moe.edu.tw/dictView.jsp?ID=86597&la=0&powerMode=0',
 '赵匡胤':'https://www.dpm.org.cn/lemmas/242238.html',
 '岳飞':'https://www.dcqjw.gov.cn/ljcq/lsbl/201402/t20140208_477526.html',
 '铁木真':'https://afe.easia.columbia.edu/mongols/pop/genghis/genghis_pop.htm',
 '朱元璋':'https://www.dpm.org.cn/lemmas/242999.html?hl=%E6%9C%B1%E5%85%83%E7%92%8B',
 '朱祁镇':'https://wwj.beijing.gov.cn/bjww/wwjzzcslm/1737418/1738090/wwgs/623144/index.html',
 '于谦':'https://www.hzzx.gov.cn/zxyw/content/2024-12/09/content_8823378.htm',
 '朱由检':'https://theme.npm.edu.tw/exh105/calligraphy10510/ch/index.html',
 '吴三桂':'https://archaeology.pku.edu.cn/2014wusanguizhengquanshiqizhuqiangongyichutan_liushunqiang.pdf#page=1',
 '陈圆圆':'https://fzg.changzhou.gov.cn/html/fzg/2016/POBKOFQN_0627/30866.html',
 '施琅':'https://www.quanzhou.gov.cn/lyb/lswh/zdww/201609/t20160913_372282.htm',
 '玄烨':'https://www.dpm.org.cn/collection/handwriting/234834.html?hl=%E9%99%A4%E5%A4%95',}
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
 LINKS[name]='https://zh.wikisource.org/wiki/'+path
LABEL={'秦始皇':'嬴政','炎黄':'炎帝·黄帝','尧舜':'尧·舜'}
@dataclass(frozen=True)
class Story:
 a:float
 b:float
 key:str
 pos:str
 caption:str
 @property
 def name(self):return LABEL.get(self.key,self.key)
 def as_dict(self):
  return dict(start=self.a,end=self.b,name=self.name,caption=self.caption,url=LINKS[self.key])
# Left and right refer to the screen. No subtitle follows the movement of a supporting actor.
CUTS=[
 (3.44,4.81,'盘古','L','混沌初开'),
 (4.99,6.39,'女娲','R','掌中化生'),
 (6.63,8.37,'炎黄','TL','黄河两岸'),
 (9.40,10.69,'仓颉','L','刻字成日'),
 (10.82,12.31,'后羿','R','十日并出'),
 (12.76,14.53,'精卫','R','衔石东海'),
 (15.93,18.18,'大禹','R','治水过门'),
 (18.65,20.32,'共工','L','天柱倾折'),
 (28.25,30.07,'尧舜','R','从铜鼎转入上古'),
 (34.57,37.38,'帝辛','R','鹿台空座与夜火寄写商末'),
 (40.64,43.03,'姜尚','TL','渭水垂钓'),
 (46.67,48.04,'褒姒','L','回眸一幕取烽火故事'),
 (48.51,51.13,'周幽王','L','烽火故事所述的西周末王'),
 (59.15,62.18,'老子','L','竹院左侧，倚杖受礼'),
 (60.13,62.28,'孔子','R','竹院右侧，拱手问礼'),
 (65.32,66.91,'勾践','R','会稽与卧薪尝胆'),
 (66.97,68.50,'商鞅','L','南门徙木，取信于民'),
 (68.56,69.99,'蔺相如','TR','完璧归赵的使者'),
 (70.02,71.56,'屈原','R','汨罗江上的楚辞'),
 (74.92,78.47,'秦始皇','L','由咸阳宫阶推至秦印'),
 (78.99,80.50,'胡亥','L','宫门将合，灯火渐微'),
 (84.37,86.87,'陈胜','R','火光中的大泽乡起义'),
 (93.21,94.89,'项羽','L','乌江的落日与西楚霸王'),
 (95.02,96.31,'虞姬','R','乌江的叠影借指垓下之别'),
 (96.43,99.27,'刘邦','R','汉初异姓王印，燕王臧荼、卢绾先后在位'),
 (103.89,105.16,'刘彻','L','竹简所指的汉代儒学'),
 (105.56,107.06,'张骞','L','以河西驼队写出使西域'),
 (107.10,108.61,'霍去病','TL','河西疾驰的冠军侯'),
 (108.68,110.18,'司马迁','TL','一笔落在史字上'),
 (111.89,114.70,'刘协','R','汉末朝局借提线偶呈现'),
 (117.51,120.12,'刘备','SHU','三分图左，蜀汉'),
 (117.56,120.12,'曹操','WEI','三分图中，曹魏奠基者，称帝者为曹丕'),
 (117.61,120.12,'孙权','WU','三分图右，孙吴'),
 (120.81,122.43,'司马炎','L','三光合一，借指西晋统一'),
 (128.83,130.30,'杨广','L','运河龙舟所指的隋炀帝'),
 (138.73,141.09,'李世民','L','玄武门后接大唐朝堂'),
 (141.27,144.14,'武则天','R','宫中人物与无字碑串起女皇的故事'),
 (171.45,173.88,'黄巢','HC','朱雀大街花开，戎装版画取意《不第后赋菊》'),
 (178.54,181.28,'赵匡胤','R','陈桥黄袍接杯酒'),
 (193.63,196.29,'岳飞','L','急诏所指的将军，骑马人是驿使'),
 (198.38,200.16,'铁木真','R','草原白发与铁骑，成吉思汗'),
 (204.62,207.58,'朱元璋','L','空碗转应天宫阙，写明太祖的早年'),
 (210.98,213.49,'朱祁镇','TR','土木堡行迹所指的明英宗'),
 (213.88,215.65,'于谦','R','京师守御的主事者，城上奔走的是守城人'),
 (217.42,220.05,'朱由检','R','空袍与煤山，明思宗'),
 (226.68,229.30,'吴三桂','L','棋局引向山海关，动机依歌词留疑'),
 (229.54,232.31,'陈圆圆','L','团扇借指圆圆，屏风上的「传言」点出故事性质'),
 (237.30,239.73,'施琅','R','澎湖海面，题签指清代水师将领')]
STORIES=[Story(*r) for r in CUTS]
assert all(s.key in LINKS and 1.20<s.b-s.a<5 for s in STORIES)
assert len({s.key for s in STORIES})==len(STORIES)
def sec(t):return f'{int(t)//60:02d}:{int(t)%60:02d}'
def export():
 rows=[s.as_dict() for s in STORIES]
 md=['# 上下五千年 · 人物索引','','点姓名查阅相关资料。画中以人物、地点和器物写故事，部分镜头借旁观者的视角展开。','','|镜头|姓名|画面|','|---|---|---|']
 for d in rows:md.append('|{t}|[{name}]({url})|{caption}|'.format(t=sec(d['start']),**d))
 (OUT/'人物索引.md').write_text('\n'.join(md)+'\n',encoding='utf8')
 return rows
if __name__=='__main__':print('cues',len(export()))
