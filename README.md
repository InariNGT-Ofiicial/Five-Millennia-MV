# 上下五千年 · 掠城版

![龙首与手写片名](docs/cover.jpg)

**一支用 Python 逐帧绘制的国风木刻 MV**　·　1920 × 1080　·　30 fps　·　4 分 42.2 秒

我们用 Codex 协作写下画面、动作和运镜，再对着小少焱的演唱调整每一处落点。长安这一镜，镜头从纸风车的握杆移到花茎，等到「开」字，花瓣才向四周铺开。

![从左到右分别是帧号 4832、4833 和 4836](docs/bloom.jpg)

从 0 开始计数。帧号 4833 对应 02:41.10，右图已经过去三帧。[花怎么开](work/长卷掠城/capital_camera.py) · [纸风车怎么转](work/长卷掠城/paperwheel.py) · [镜头如何运动](work/长卷掠城/lens.py)

## 先跑三个画面

制作端使用 Windows、Python 3.12、OpenGL 3.3 和中文字体。下面的试渲染不需要原曲、歌词、FFmpeg 或在线模型服务。用 PowerShell 在仓库根目录执行。

```powershell
py -3.12 -m venv .venv
$python = '.\.venv\Scripts\python.exe'
& $python -m pip install -r 'work/长卷掠城/requirements.txt'
& $python -B workflow.py sample
```

打开 `render/bloom.jpg` 查看结果。只想看结构或检查源文件时，运行 `python -B tools/check.py` 即可，仅使用 Python 3.12 标准库。

## 制作与复现

- [工作流与命令](docs/workflow.md)　从歌词时间轴、分镜协作、渲染、改一处镜头到全片验收。
- [完整镜头表与复现笔记](work/长卷掠城/制作与复现.md)　按时间码找到负责该画面的模块。
- [地形与史料](work/长卷掠城/山川与王印.md) · [题签与典籍](work/长卷掠城/典籍索引.md) · [神话与典籍](work/长卷掠城/神话与典籍.md)
- [封面生成器](work/掠城发布/poster.py)　重排片中的龙首、骑将和飞白字稿，输出两套封面，各有三种比例。
- [历史源码](archive/README.md)　包括早期分镜、运河样片、历版画面程序及制作脚本。相同源码只存一次。

| 画面或环节 | 技术与入口 |
| --- | --- |
| 节奏与分片 | [NumPy、SciPy、SoundFile](work/长卷掠城/score.py) 处理节拍和 166 句时间点，32 个分片共用 8466 帧时钟 |
| 画面与字形 | [Pycairo](work/长卷掠城/ink.py)、[fontTools](work/长卷掠城/writing.py) 绘制矢量图形与字形，片名有[独立的 19 笔轨迹](work/长卷掠城/brush_paths.py) |
| 地形、光影与纸纹 | [ModernGL](work/长卷掠城/epic.py) 调用 [GLSL](work/长卷掠城/paper.frag)，[山地和城关](work/长卷掠城/guan.py) 共用透视投影 |
| 合成与验收 | [FFmpeg、libx264、libass](work/长卷掠城/finish.py) 处理音画和字幕，[PyAV 与 SciPy](work/长卷掠城/verify.py) 检查时间戳、音轨和字幕 |

## 素材与署名

[小少焱《上下五千年》](https://music.163.com/song?id=2016412177) · 演唱、词、曲、编曲均为小少焱。完整合成需要自行提供匹配的本地音频、LRC 与字体。仓库不分发这些文件或成片。

地形数组提取自 [Mapzen Terrain Tiles / AWS](https://registry.opendata.aws/terrain-tiles/)，包含源自 USGS 和 NOAA 等机构的数据，详见[数据来源与署名](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。历史河道和城镇位置为叙事示意。人物、神话和城市形象含艺术演绎。

本仓库的原创代码和配套文档采用 [MIT 许可证](LICENSE)。音乐、歌词、字体、地形数据、封面、画面素材及成片不在 MIT 授权范围内，使用时请遵循相应权利方或数据提供方的条款。
