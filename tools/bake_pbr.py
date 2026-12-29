"""
Forest Hills - bake procedural PBR textures in Blender (tested approach for Blender 3.6 / 4.x).

Run:  blender --background --python bake_pbr.py -- dirt
      blender --background --python bake_pbr.py -- grass
Output (in ./assets/textures/): <name>_albedo.png, <name>_roughness.png, <name>_normal.png

NOTE: procedural noise does NOT tile by itself. For a seamless ground texture either
  (a) use the baked PNGs on large, low-repeat areas, or
  (b) download CC0 tileable sets (ambientCG / Poly Haven) and skip this script.
"""
import bpy, sys, os

name = (sys.argv[sys.argv.index("--") + 1:] or ["dirt"])[0]
SIZE = 1024
out = os.path.join(os.getcwd(), "assets", "textures")
os.makedirs(out, exist_ok=True)

PRESETS = {
    "dirt":  dict(c1=(0.20, 0.12, 0.07, 1), c2=(0.42, 0.29, 0.17, 1), scale=6,  detail=14, rough=(0.80, 0.98), bump=0.6),
    "grass": dict(c1=(0.05, 0.16, 0.03, 1), c2=(0.18, 0.38, 0.08, 1), scale=18, detail=16, rough=(0.70, 0.90), bump=0.4),
}
p = PRESETS.get(name, PRESETS["dirt"])

# clean scene + a plane to bake on
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_plane_add(size=2)
obj = bpy.context.active_object
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 16
scene.cycles.device = "CPU"

mat = bpy.data.materials.new(name)
mat.use_nodes = True
nt = mat.node_tree
nt.nodes.clear()
N = nt.nodes.new
L = nt.links.new

coord = N("ShaderNodeTexCoord")
noise = N("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = p["scale"]
noise.inputs["Detail"].default_value = p["detail"]
noise.inputs["Roughness"].default_value = 0.65
L(coord.outputs["UV"], noise.inputs["Vector"])

ramp = N("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = p["c1"]
ramp.color_ramp.elements[1].color = p["c2"]
L(noise.outputs["Fac"], ramp.inputs["Fac"])

rmap = N("ShaderNodeMapRange")
rmap.inputs["To Min"].default_value = p["rough"][0]
rmap.inputs["To Max"].default_value = p["rough"][1]
L(noise.outputs["Fac"], rmap.inputs["Value"])

bump = N("ShaderNodeBump")
bump.inputs["Strength"].default_value = p["bump"]
L(noise.outputs["Fac"], bump.inputs["Height"])

bsdf = N("ShaderNodeBsdfPrincipled")
L(ramp.outputs["Color"], bsdf.inputs["Base Color"])
L(rmap.outputs["Result"], bsdf.inputs["Roughness"])
L(bump.outputs["Normal"], bsdf.inputs["Normal"])
outn = N("ShaderNodeOutputMaterial")
L(bsdf.outputs["BSDF"], outn.inputs["Surface"])
obj.data.materials.append(mat)

def bake(kind, fname, colorspace):
    img = bpy.data.images.new(fname, SIZE, SIZE)
    img.colorspace_settings.name = colorspace
    tex = N("ShaderNodeTexImage")
    tex.image = img
    nt.nodes.active = tex          # bake target
    if kind == "DIFFUSE":
        bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=4)
    else:
        bpy.ops.object.bake(type=kind, margin=4)
    img.filepath_raw = os.path.join(out, fname + ".png")
    img.file_format = "PNG"
    img.save()
    nt.nodes.remove(tex)

bake("DIFFUSE",   f"{name}_albedo",    "sRGB")
bake("ROUGHNESS", f"{name}_roughness", "Non-Color")
bake("NORMAL",    f"{name}_normal",    "Non-Color")
print("Baked to", out)

# ---------------------------------------------------------------
# For models (cars/trees): build with a Principled BSDF, then in Blender
# File > Export > glTF 2.0 (.glb), Format: glTF Binary, Include: Selected Objects,
# Apply Modifiers ON, +Y Up ON. Keep under ~100k tris for a car, ~2k for a tree.
# ---------------------------------------------------------------
