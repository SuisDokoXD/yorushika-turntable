# Yorushika Turntable

ヨルシカ 周边「**Rubato 手提式黑胶唱机**」的 3D 模型与贴图，用 Blender 制作。这是一份**美术资产**（不是可运行的程序），可用于渲染、动画、MV 素材、游戏引擎导入或 3D 打印参考。

> 3D model and texture for Yorushika's Rubato turntable. Made in Blender.

![Yorushika Turntable](.github/render.jpg)

## 文件说明

| 文件 | 说明 |
|------|------|
| `turntable.blend` | Blender 工程文件（模型 + 贴图） |
| `turntable.jpg` | 贴图纹理 |
| `.github/render.jpg` | 原作者的成品渲染图 |
| `render_turntable.py` | 渲染脚本（见下） |
| `turntable_render.png` | 用本脚本渲染出的示例图 |

## 如何使用

直接用 Blender 打开 `turntable.blend` 即可查看/编辑模型。

### 命令行渲染

`.blend` 本身未包含相机和灯光，所以仓库附带了 `render_turntable.py`：它会自动计算模型包围盒、补一个斜上方相机和区域光、设置浅灰白背景，然后渲染一张 1000×1000 的图。

```bash
blender -b turntable.blend -P render_turntable.py
# 输出 turntable_render.png
```

## 许可证 / 署名

本作品采用 **[CC BY-SA 4.0](LICENSE.md)** 授权，原作者为 [marvil6](https://github.com/marvil6/yorushika-turntable)。

按协议要求：**使用或二次创作时必须署名原作者，并以相同协议（CC BY-SA 4.0）共享。** 模型所还原的 Rubato 唱机及 ヨルシカ 相关元素版权归原权利方所有。
