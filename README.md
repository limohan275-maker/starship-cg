# 星舰 · STARSHIP

一部用 Python、ModernGL 和 GLSL 制作的三维航天短片。从喷管内壁的反光到高空再入的热流，飞行器、环境、镜头和合成都可以在代码里调整。

[下载音效版影片](https://github.com/limohan275-maker/starship-cg/releases/download/v1.0.0/Starship-SFX.mp4) · [3D 模型](https://github.com/limohan275-maker/starship-cg/releases/download/v1.0.0/Starship.glb) · [4K 海报](outputs/Starship-Poster.jpg) · [许可与署名](ASSETS.md)

![Starship reentry above Earth](outputs/Starship-Poster.jpg)

**94.625 秒 · 2271 帧 · 24 fps**  
A procedural 3D short film about Starship. The public edition includes launch, mechanical and ocean effects, with no music. The source renders at 3072 × 1296. A 1920 × 810 viewing copy and a static GLB model are available in [Releases](https://github.com/limohan275-maker/starship-cg/releases).

## 先试渲一个镜头 / Quick start

在 Windows、Python 3.10、Intel UHD Graphics 上测试。需要可用的 OpenGL 4.3 上下文。以下命令从仓库根目录开始，进入 work 后运行。使用其他平台时请调整 Python 路径。环境贴图和片名均已包含，运行时无需联网获取素材。

```powershell
Set-Location work
python -m venv env
.\env\Scripts\python.exe -m pip install -r requirements.txt
.\env\Scripts\python.exe render.py 12.4 41.5 68 79.3
```

Open `work/test.jpg` to see the launch tower, ascent, coast and reentry. Times are in seconds. To change a shot, edit `shots.py` and run the same preview command again.

## 生成完整影片 / Full render

```powershell
.\env\Scripts\python.exe encode.py 0 1 2 3 4 5 6 7
.\env\Scripts\python.exe mix.py
.\env\Scripts\python.exe finish.py main small
.\env\Scripts\python.exe check.py master compact
```

影片分八卷渲染。只改某一卷时，可以单独运行相应卷号，再重新合成。公开版只使用仓库里的三个音效文件。完整渲染会生成大文件，请预留数 GB 可用空间。发布页的观看版从分卷直接转码，重建时的压缩结果可能略有差异。

To export the GLB or render the poster without encoding the film, run either command below from `work/`. Outputs are written to `outputs/`. The poster command replaces the local poster.

```powershell
.\env\Scripts\python.exe export_glb.py
.\env\Scripts\python.exe poster.py
```

## 镜头索引

| 秒 | 段落 | 入口 |
| --- | --- | --- |
| 0–10.38 | 隔热瓦、栅格舵、猛禽发动机 | [飞行器建模](work/model.py) |
| 10.38–28.85 | 发射塔与放空蒸汽 | [塔架与捕获臂](work/sets.py) |
| 28.85–47.31 | 点火、穿云、加速 | [体积特效](work/fx.frag) |
| 47.31–65.77 | 热分离、助推器翻转与捕获 | [镜头和时间轴](work/shots.py) |
| 65.77–76.15 | 飞船滑行与地球晨昏线 | [地球与海面](work/world.frag) |
| 76.15–88.85 | 再入、翻身与溅落 | [材质与热辐射](work/mesh.frag) |
| 88.85–94.625 | 片名与海浪 | [后期合成](work/finish.frag) |

时间轴采用 104 BPM 网格。GLB 提供两级箭体、发动机阵列、栅格舵及襟翼，共 11 个节点。模型使用简化 PBR 材质，隔热瓦纹理、体积光和运动保留在渲染代码中。片名贴图可直接使用，只有重新排字时才需要 Windows 字体。

## 项目说明 / Credits

飞行构型和任务顺序参考 [SpaceX 星舰](https://new.spacex.com/vehicles/starship) 及 [第五次试飞](https://www.spacex.com/launches/starship-flight-5/)。本片为独立创作，飞行轨迹和物理效果经过艺术化处理，与 SpaceX 无委托关系。

Code and shaders use the [MIT License](LICENSE). Original media use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Third-party assets retain their own terms. See [asset credits](ASSETS.md) for attribution and scope.

Contains modified EUMETSAT data.
