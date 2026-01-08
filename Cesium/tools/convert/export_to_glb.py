import bpy
import sys
import os

def print_usage():
    print("Usage: blender --background --python export_to_glb.py -- <input_file> <output_file>")

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def import_input(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.obj':
        bpy.ops.import_scene.obj(filepath=path)
    elif ext == '.dae' or ext == '.collada':
        bpy.ops.wm.collada_import(filepath=path)
    elif ext == '.fbx':
        bpy.ops.import_scene.fbx(filepath=path)
    else:
        print(f"Unsupported input extension: {ext}")
        return False
    return True

def apply_transforms():
    # Select all objects and apply transforms
    for ob in bpy.context.scene.objects:
        ob.select_set(True)
    try:
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    except Exception:
        pass

def export_glb(path):
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', export_apply=True)

def main():
    argv = sys.argv
    if '--' in argv:
        args = argv[argv.index('--') + 1:]
    else:
        args = []
    if len(args) < 2:
        print_usage()
        return
    input_path = os.path.abspath(args[0])
    output_path = os.path.abspath(args[1])

    if not os.path.exists(input_path):
        print(f"Input file not found: {input_path}")
        return

    clear_scene()
    ok = import_input(input_path)
    if not ok:
        return
    apply_transforms()
    # Ensure output dir exists
    out_dir = os.path.dirname(output_path)
    if out_dir and not os.path.exists(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    export_glb(output_path)
    print(f"Exported GLB: {output_path}")

if __name__ == '__main__':
    main()
