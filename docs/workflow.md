# 从分镜到掠城版

[回到首页](../README.md) · [镜头位置表](../work/长卷掠城/制作与复现.md) · [一键入口](../workflow.py)

## 1　把唱词变成时间轴

先用 LRC 提供的句首确定大致位置。将音频分成低频和高频两路，找出能量突然上升的位置，再在句首附近挑选重音。程序把这些结果写成三条随帧变化的数列，分别控制节拍、句首强调和响度。仓库包含原制作使用的 `pulses.npy` 和只含时间的 `cue-times.json`。

字在句子中间时，仍需要人来决定画面的落点。长安的金菊就由 `KAI = 4833 / 30` 控制。调整这行会改变花瓣、花心和推镜的相对时序，原唱保持原速。

## 2　按段画，再检查镜头接缝

我们先做运河样片确定木刻风格，再把全片拆成六组。各组按绝对时间绘制，围绕角色、场景和相邻镜头的衔接分别迭代。分片的首帧包含在本片，结束帧归下一片。改动跨过边界时，两边一起重算。

| 组名 | 分片数 | 可读的镜头入口 |
| --- | ---: | --- |
| origin | 5 | [片头龙首](../work/长卷掠城/firstlight.py)、[追随精卫翼尖到石子](../work/长卷掠城/jingwei.py) |
| empires | 6 | [秦印与宫阶](../work/长卷掠城/qin_sky.py)、[楚汉棋盘到乌江](../work/长卷掠城/empires_jiang.py) |
| canal | 1 | [高天穿云到渡河](../work/长卷掠城/film.py)、[河洛地图](../work/长卷掠城/atlas.py) |
| capital | 6 | [长安街坊](../work/长卷掠城/capital_city.py)、[骑将掠城](../work/长卷掠城/rush.py) |
| steppe | 8 | [燕山与京畿](../work/长卷掠城/passes.py)、[煤山灯火](../work/长卷掠城/last_lamp.py) |
| tomorrow | 6 | [车窗](../work/长卷掠城/rail.py)、[结尾的孩子与河](../work/长卷掠城/lastlight.py) |

每帧先用 Cairo 绘制图形，地形按镜头投影。着色器叠加纸纤维、金边反光和运动模糊。渲染进程将像素直接送给 FFmpeg，各段先编码画面，整条原唱在拼接后统一加入。歌词、人物题记、典籍题签各有单独的 ASS 轨。

## 3　准备完整合成

先按首页安装依赖。完整输出沿用制作机的 Windows 环境，需要 FFmpeg 与 FFprobe，构建应支持 libx264、AAC 和 libass。字形路径见 [writing.py](../work/长卷掠城/writing.py)，原版使用华文行楷、楷体、华文楷体、Times New Roman 和方正小标宋。替换字体后应复查排版和参考帧差异。

使用与制作版相同起点的音频和含 166 句的匹配 LRC。原音频约 288.109 秒，48 kHz 双声道。成片取前 282.2 秒，合成时做音量调整与尾部淡出。建议把私有素材放在仓库外。

```powershell
$python = '.\.venv\Scripts\python.exe'
$env:MEDIA_BIN = 'D:/Media/bin'
$env:MV_SONG = 'D:/Media/song.mp3'
$env:MV_LRC = 'D:/Media/song.lrc'
& $python -B workflow.py full --jobs 2
```

首次运行用全新的输出目录，后续运行会替换同名的导出文件。生成的分片和临时文件默认在 `render/`，成片和试映页在 `outputs/上下五千年·掠城版/`。可用 `WOOD_TEMP` 和 `MV_OUTPUT` 指向别的绝对路径。主渲染器与封面生成器都在本机运行。不同显卡及字体环境可能产生像素差异。

## 4　改一个镜头

```powershell
# 首次仅生成全部画面分片，不需要原曲和歌词
& $python -B workflow.py render --jobs 2

# 已有全部分片时，重算开花和骑将两段，然后再合成
& $python -B workflow.py render --parts capital2 capital3 --jobs 2
& $python -B workflow.py finish

# 仅生成封面，需要配置 MEDIA_BIN
& $python -B workflow.py posters
```

`finish` 需要完整的 32 个分片及对应 JSON、原曲和歌词。它会生成索引、SVG、无歌词版、字幕版、试看、选段和检查报告。低级命令和具体文件名见[制作与复现](../work/长卷掠城/制作与复现.md)。

## 5　验收

- `python -B tools/check.py` 在本地检查源码语法、历史索引、地形与节拍数据摘要、时间轴和参考帧编号。它不渲染视频。[Actions 配置模板](../tools/check.yml) 可用于 GitHub 的同一组检查。
- `workflow.py verify` 使用本机分片和输出文件。它从新进程重画每个分片的首、中、尾帧，共 96 帧，核对本次渲染记录，检查时间戳、音轨、字幕和人物题记。制作版另存有穿云镜头的 28 帧严格比对数据，硬件差异可能触发该项。
- [发布版检查记录](reference.json) 与[原始像素参考摘要](frame-hashes.json) 来自制作环境。画面经过视频编码后，直接抽取 MP4 帧计算的摘要与编码前的像素摘要不同。
