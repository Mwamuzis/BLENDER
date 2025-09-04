import bpy

# Create a new mesh for the character
verts = [(0, 0, 0), (0, 2, 0), (2, 2, 0), (2, 0, 0)]
faces = [(0, 1, 2, 3)]
mesh = bpy.data.meshes.new("CharacterMesh")
mesh.from_pydata(verts, [], faces)

# Create a new object for the character and link it to the scene
obj = bpy.data.objects.new("Character", mesh)
bpy.context.scene.collection.objects.link(obj)

# Add a material to the character
mat = bpy.data.materials.new(name="CharacterMaterial")
mat.diffuse_color = (1, 0.5, 0)
obj.data.materials.append(mat)

# Create eyes for the character
eye_mesh = bpy.data.meshes.new("EyeMesh")
eye_verts = [(0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)]
eye_faces = [(0, 1, 2), (0, 2, 3)]
eye_mesh.from_pydata(eye_verts, [], eye_faces)
left_eye_obj = bpy.data.objects.new("LeftEye", eye_mesh)
right_eye_obj = bpy.data.objects.new("RightEye", eye_mesh)
bpy.context.scene.collection.objects.link(left_eye_obj)
bpy.context.scene.collection.objects.link(right_eye_obj)

# Position the eyes and scale them down
left_eye_obj.location = (-0.5, 1, 0.5)
right_eye_obj.location = (2.5, 1, 0.5)
left_eye_obj.scale = (0.25, 0.25, 0.25)
right_eye_obj.scale = (0.25, 0.25, 0.25)

# Parent the eyes to the character
obj.select_set(True)
left_eye_obj.select_set(True)
bpy.ops.object.parent_set(type="OBJECT")
obj.select_set(True)
right_eye_obj.select_set(True)
bpy.ops.object.parent_set(type="OBJECT")

# Create a mouth for the character
mouth_mesh = bpy.data.meshes.new("MouthMesh")
mouth_verts = [(0, 0, 0), (0, 0.5, 0), (1, 0.5, 0), (1, 0, 0)]
mouth_faces = [(0, 1, 2), (0, 2, 3)]
mouth_mesh.from_pydata(mouth_verts, [], mouth_faces)
mouth_obj = bpy.data.objects.new("Mouth", mouth_mesh)
bpy.context.scene.collection.objects.link(mouth_obj)

# Position the mouth and scale it down
mouth_obj.location = (1, -0.5, 0.5)
mouth_obj.scale = (0.5, 0.5, 0.5)

# Parent the mouth to the character
obj.select_set(True)
mouth_obj.select_set(True)
bpy.ops.object.parent_set(type="OBJECT")

# Center the character's origin point
bpy.ops.object.origin_set(type='ORIGIN_CENTER_OF_VOLUME')

# Rotate the character 90 degrees around the X axis
obj.rotation_euler = (1.5708, 0, 0)

# Set the 3D cursor location to the origin
bpy.context.scene.cursor.location = (0, 0, 0)

# Deselect all objects
bpy.ops.object.select_all(action='DESELECT')

# Select the character object


# Select the character object
obj.select_set(True)

# Set the 3D cursor as the pivot point
bpy.context.scene.tool_settings.transform_pivot_point = 'CURSOR'

# Rotate the character 45 degrees around the Z axis
bpy.ops.transform.rotate(value=0.785398, orient_axis='Z')

# Set the pivot point back to the median point
bpy.context.scene.tool_settings.transform_pivot_point = 'MEDIAN_POINT'

# Set the 3D cursor location to the median point of the character
bpy.context.scene.cursor.location = obj.location

# Scale the character uniformly by a factor of 1.5
bpy.ops.transform.resize(value=(1.5, 1.5, 1.5))

# Move the character up by 2 units along the Z axis
bpy.ops.transform.translate(value=(0, 0, 2))

# Set the 3D cursor location to the origin
bpy.context.scene.cursor.location = (0, 0, 0)

# Deselect all objects
bpy.ops.object.select_all(action='DESELECT')

# Select all objects in the scene
for obj in bpy.context.scene.objects:
    obj.select_set(True)

# Set the origin point for all objects to the 3D cursor location
bpy.ops.object.origin_set(type='ORIGIN_CURSOR')

# Deselect all objects
bpy.ops.object.select_all(action='DESELECT')

# Select the character object
obj.select_set(True)

# Set the 3D cursor location to the median point of the character
bpy.context.scene.cursor.location = obj.location

# Create a camera and link it to the scene
cam_data = bpy.data.cameras.new("Camera")
cam_obj = bpy.data.objects.new("Camera", cam_data)
bpy.context.scene.collection.objects.link(cam_obj)

# Position the camera
cam_obj.location = (0, -5, 2)
cam_obj.rotation_euler = (1.22173, 0, 0)

# Set the camera as the active view
bpy.context.scene.camera = cam_obj

# Render the scene
bpy.ops.render.render(write_still=True)

print("Script complete!")

