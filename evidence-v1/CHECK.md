# Rondo v1.0.0｜独立目录复验与动作检查勘误

2026-12-30，Debian GNU/Linux 13，Blender 4.3.2，FFmpeg 7.1.6。以下记录来自公开发行物重新解包后的独立进程，没有验证第二台物理机。检查副本不覆盖原始文件，日志仅去除绝对目录。

## 输入及结果

- 19 件发布附件逐个比对原始 SHA-256，合计 957,783,437 字节。Suite 的摘要为 `7124158baaef34ab0387855b1f504e532ad7d0b2192b268ba9e6aa359dafacd8`。完整解压后 427 条 SHA-256 全部相符。336 个 1280×720 RGB16 PNG 连续，已逐文件核对 ZIP CRC、PNG 文件头和哈希。
- 主工程 SHA-256 为 `5b2fdd7269d5d05528f788094d6a13cd38f45d6ae616fd9354aaeb76a20bc658`。三镜动画相机、可见网格材质、内嵌刚体缓存与路径检查通过，缓存分别为 96、120、120 帧。三张 Matrices.csv 与发行包逐字节匹配。每个 Baked.blend 是含全部场景的同一工程备份，并非三份额外的独立解算。
- 剪辑三条 IMAGE 序列实际范围为 [1,97)、[97,217)、[217,337)，均为相对路径。完整解包后 Blender 报告无缺失。视频解码为 H.264、1280×720、24 fps、336 帧、14.000 秒、无音轨。
- 旧版 MotionCheck.py 单次求值时曾在刚体切换帧 223 取得前一姿态，影响三行记录。旧代码的最大误差累积也会被后续非零值覆盖。补充的 [MotionCheckStable.py](MotionCheckStable.py) 每帧求值两次并累积最大值。两次独立运行的 Travel.csv 均与原包 576 条轨迹逐字节一致，SHA-256 为 `7f7bd28e6d431643e2fe3c41fe278ff3207635728f6b4499f6a4464c461fd830`。旋升误差最大值更新见 [Travel-stable.json](Travel-stable.json)，三镜最大为 3.156×10⁻⁷ 场景单位，仍低于 0.00001。原始 Travel.json 留作历史。
- 第 223 帧单帧重渲，解码 RGB48LE 摘要与原 PNG 均为 `2dd10e54c7f005b59869d111b4b9f38152955230162bee535b7ab3da024a5ce6`。本次仅针对该帧补渲，原有 12 帧数据另见原表。

[三镜小样](clips.json) 也逐个解码。分辨率均为 640×360，帧数分别为 96、120、120，共 14 秒。

## 复现

在解压根目录旁另建 evidence 目录，保存本页的 MotionCheckStable.py。以下命令从解压根目录分别执行，复验输出放在旁边的 evidence 中。使用新的空输出目录，保留原始工程和渲染结果。

```sh
sha256sum -c SHA256SUMS
blender --factory-startup -noaudio -b -Y 01_project/Rondo.blend --python-exit-code 1 -P 09_evidence/Inspect.py -- ../evidence/cache
for n in stable1 stable2; do
  blender --factory-startup -noaudio -b -Y 01_project/Rondo.blend --python-exit-code 1 -P ../evidence/MotionCheckStable.py -- ../evidence/$n
done
cmp ../evidence/stable1/Travel.csv ../evidence/stable2/Travel.csv
cmp 09_evidence/Travel.csv ../evidence/stable1/Travel.csv
blender --factory-startup -noaudio -b -Y 05_edit/Assembly.blend --python-exit-code 1 --python-expr 'import bpy; s=bpy.context.scene; print("EDIT",s.frame_start,s.frame_end,s.render.fps); print([(t.name,t.type,t.frame_final_start,t.frame_final_end,t.directory,len(t.elements)) for t in s.sequence_editor.sequences]); bpy.ops.file.report_missing_files()'
ffprobe -v error -count_frames -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate,nb_read_frames,duration,pix_fmt,start_time:format=duration -of json 07_output/Master.mp4
blender --factory-startup -noaudio -b -Y 01_project/Rondo.blend -S S03 -t 6 --python-exit-code 1 --python-expr 'import bpy; s=bpy.context.scene; s.frame_set(217);s.frame_set(223);s.frame_set(223)' -o //../../evidence/test223/F_ -f 223
for file in 04_render/S03/F_0223.png ../evidence/test223/F_0223.png; do
  ffmpeg -v error -i "$file" -f rawvideo -pix_fmt rgb48le - | sha256sum
done
```

核查两次 cmp 无差异、三镜 AUDIT PASS、Travel PASS 和视频参数。跨平台渲染可能因 CPU、版本和浮点计算出现差异。见 [本次实跑摘录](run.txt)。未扩展原有使用许可。
