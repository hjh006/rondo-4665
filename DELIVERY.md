# Rondo commercial — order #4665 official v1.0.0

**Full fixed release, including every Blender project and all 336 rendered frames:** https://github.com/hjh006/rondo-4665/releases/tag/v1.0.0

The files at this repository root mirror the acceptance manifest, rights files and verification evidence in the released package. The full source and complete render sequence are in the downloadable assets, not the automatic Source code ZIP. The release tag and released asset SHA256 digests are unchanged. Restore by downloading the Suite.zip and all 14 frame volumes, extracting them to the same directory and executing `sha256sum -c SHA256SUMS`. The original README in Suite.zip contains the complete reproducibility commands; selected documentation is reproduced below. All paths in this document refer to the restored package.

# Rondo　口红 · 旋出与三色换焦

一条原创静音产品广告。14.000 秒，24 fps，1280 × 720，336 帧。成片从第 1 帧开始，第 336 帧的呈现时刻为 13.958333 秒。按 14 × 25 元计算为 350 元，平台成交报价 US$48.53。最终验收及结算以客户实际回复与订单记录为准。

## 播放与编辑

1. 解压全部文件到同一空目录，保留相对路径。在根目录用 sha256sum -c SHA256SUMS 逐文件检查。先看 07_output/Master.mp4，低码率预览及逐镜对照图在 08_preview。
2. 用 Blender 4.3.2 打开 01_project/Rondo.blend。右上角选择 S01、S02 或 S03。每镜从时间范围首帧开始播放，可在相机视图和时间轴调整镜头。三个区间分别为 1–96、97–216、217–336。原生缓存和备份说明见 03_cache/README.md。
3. 在产品材质的 Surface tint 节点调整底色与反射色。Ribbon | moving 控制移动条光，Key | soft silk 等六张灯卡控制反射梯度。可修改卡片的位置、颜色渐变、发光强度及反射节点粗糙度。采用简化漫反射、遮蔽和 Cycles 光泽反射，未连接的配方节点不直接着色。1 场景单位对应 38 毫米。
4. 每镜输出至相对路径 //../04_render/S0x/F_，16 位 RGB PNG，Cycles CPU，每像素 14 个采样，AgX / AgX - Medium High Contrast。镜头和缓存保持独立，全部帧为原生渲染。05_edit/Assembly.blend 是使用相对路径的三段原生图像序列剪辑。主版无附加调色或插帧，以同顺序 PNG 直接编码。可在副本中用 sh 05_edit/encode.sh 重做 H.264 主版与四个代理，需要 FFmpeg 含 libx264。
5. 复验从完整副本的根目录执行下列命令。Blender 输出另存，不改交付帧。请选择尚不存在的检查目录。

```sh
blender -b 01_project/Rondo.blend --python-exit-code 1 -P 09_evidence/Inspect.py -- review/cache
blender -b 01_project/Rondo.blend --python-exit-code 1 -P 09_evidence/MotionCheck.py -- review/motion
blender -b 01_project/Rondo.blend --python-exit-code 1 -P 09_evidence/InspectionViews.py -- review/views
blender -b 01_project/Rondo.blend -S S01 -o //../review/S01/F_ -f 1,48,96
blender -b 01_project/Rondo.blend -S S02 -o //../review/S02/F_ -f 97,156,216
blender -b 01_project/Rondo.blend -S S03 -o //../review/S03/F_ -f 217,276,336
ffprobe -v error -count_frames -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate,nb_read_frames,duration,pix_fmt,start_time:format=duration -of json 07_output/Master.mp4
```

## 动作与证据

实物参考、尺寸与设计说明见 reference-to-model.md。09_evidence/Views 中有正视、侧视、顶视与分解图，对照图使用同一工程的部件。

S01 盖体脱开、落台。S02 筒体和膏芯导向沉降，旋出采用同步关键帧与局部限位。S03 三支贴合统一台面，承托机构整体释放落座。三件共 360 次逐帧台面贴合检查。碰撞代理仅用于对应支承面。

底座转角 θ（弧度，旋出取负）与膏芯局部参考高 z 满足 z=1.532−0.895θ/1.89。止点为 1.532 与 2.427，实际最高参考位 2.0153。逐帧测膏芯对内导向筒径向净空和底部净空。三色同框按三支产品的外包盒角点的相机投影核对。S01、S02 为特写，可出现负的全盒边距。S03 另有可编辑相机焦点动画，依次对准莓红、珊瑚、裸粉，再合焦。 三色全段同框。止挡与旋角误差低于 0.00001，最小径向净空 0.0062，最小底部净空 0.0710。 数据见 09_evidence 下的 Travel.csv / Travel.json。逐镜数值参见 03_cache。日志摘录保留实际输出，省略机器路径与滚动进度。build.log 是首次烘焙时的场景统计。随后将每镜的五盏初始光源换成六张可编辑反射灯卡，最终每镜比构建日志多一个物体，刚体缓存未变。装配剖面见 09_evidence/Section.png。 最终工程的物体计数与设置以各镜 simulate_bake_report.json 为准。ImageIntegrity.csv 记录从渲染器输出中移除本机文件路径元数据前后的文件摘要。已检查表内原片及视图 PNG 的 CRC，确认像素数据块逐字节不变。Render.csv 记录逐帧渲染与写出墙钟，包含同机负载差异，不作人工时或其他设备速率保证。

同一云端环境的新进程、独立路径下移入主工程，检查原生缓存、矩阵和网格，重渲首中尾及中点相邻帧共 12 张，解码 RGB48LE 摘要见 09_evidence/Rerender.csv。未实测另一台物理设备。主版为有损 H.264，336 帧 SSIM 平均 0.997319，最低 0.996110。计时与对照方法见 08_preview/Checks.json。协议、权属边界与客户核验见 RIGHTS.md 和 acceptance_matrix.csv。
