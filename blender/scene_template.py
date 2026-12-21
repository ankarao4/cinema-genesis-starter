"""Minimal Blender scene scaffold. Run with Blender's bundled Python."""
import bpy
from mathutils import Vector

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

bpy.ops.mesh.primitive_plane_add(size=20, location=(0,0,0))
floor=bpy.context.object
floor.name="CG_Floor"
mat=bpy.data.materials.new("CG_MatteFloor")
mat.diffuse_color=(0.025,0.035,0.055,1)
floor.data.materials.append(mat)

bpy.ops.object.camera_add(location=(7,-10,6))
camera=bpy.context.object
camera.name="CG_Camera"
camera.rotation_euler=(Vector((0,0,1.2))-camera.location).to_track_quat("-Z","Y").to_euler()
bpy.context.scene.camera=camera
camera.data.lens=50

bpy.ops.object.light_add(type="AREA", location=(2,-4,7))
key=bpy.context.object
key.name="CG_KeyLight"
key.data.energy=1800
key.data.shape="DISK"
key.data.size=5
key.rotation_euler=(Vector((0,0,0))-key.location).to_track_quat("-Z","Y").to_euler()

scene=bpy.context.scene
scene.render.engine="BLENDER_EEVEE_NEXT"
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.render.fps=30
scene.render.image_settings.file_format="PNG"
scene.render.filepath="//renders/frame_"
scene.frame_end=90
scene.world.color=(0.015,0.02,0.035)
print("CINEMA GENESIS Blender scaffold created. Save the .blend file before rendering.")
