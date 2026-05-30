# 给没有相机/灯光的 turntable.blend 自动补一个相机和灯，框住所有网格物体后渲染一张图。
import bpy
import mathutils
from math import radians

scene = bpy.context.scene

# 计算所有网格物体的包围盒中心与尺寸
objs = [o for o in scene.objects if o.type == "MESH"]
coords = []
for o in objs:
    for corner in o.bound_box:
        coords.append(o.matrix_world @ mathutils.Vector(corner))
min_v = mathutils.Vector((min(c[i] for c in coords) for i in range(3)))
max_v = mathutils.Vector((max(c[i] for c in coords) for i in range(3)))
center = (min_v + max_v) / 2
size = (max_v - min_v).length

# 相机：从斜上方 45 度看向中心
cam_data = bpy.data.cameras.new("AutoCam")
cam = bpy.data.objects.new("AutoCam", cam_data)
scene.collection.objects.link(cam)
dist = size * 1.6
cam.location = center + mathutils.Vector((dist * 0.7, -dist * 0.7, dist * 0.6))
direction = center - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
scene.camera = cam

# 补一个区域光
light_data = bpy.data.lights.new("AutoLight", type="AREA")
light_data.energy = max(1000.0, size * 200)
light_data.size = size
light = bpy.data.objects.new("AutoLight", light_data)
scene.collection.objects.link(light)
light.location = center + mathutils.Vector((dist, -dist, dist * 1.5))

# 渲染设置
scene.render.resolution_x = 1000
scene.render.resolution_y = 1000
scene.render.film_transparent = False
if scene.world is None:
    scene.world = bpy.data.worlds.new("AutoWorld")
scene.world.use_nodes = True
bg = scene.world.node_tree.nodes.get("Background")
if bg:
    bg.inputs[0].default_value = (0.93, 0.93, 0.95, 1.0)  # 浅灰白底
    bg.inputs[1].default_value = 1.0

scene.render.image_settings.file_format = "PNG"
scene.render.filepath = bpy.path.abspath("//turntable_render.png")
bpy.ops.render.render(write_still=True)
print("[render] done ->", scene.render.filepath)
