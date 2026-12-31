from lib import *
def weiss():
    m=bpy.data.materials.new('schnee');m.use_nodes=True;N=m.node_tree.nodes;K=m.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');K.new(g.outputs['Normal'],s.inputs[0]);a=N.new('ShaderNodeMath');a.operation='ABSOLUTE';K.new(s.outputs[2],a.inputs[0])
    t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;c=N.new('ShaderNodeTexCoord');K.new(c.outputs['Object'],t.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';K.new(t.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.35;K.new(a.outputs[0],ad.inputs[2])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.62;r.color_ramp.elements[1].position=.80;K.new(ad.outputs[0],r.inputs[0]);d=N.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.86,.89,.95,1);k=N.new('ShaderNodeEmission');k.inputs[0].default_value=(0,0,0,1);x=N.new('ShaderNodeMixShader');K.new(r.outputs[0],x.inputs[0]);K.new(k.outputs[0],x.inputs[1]);K.new(d.outputs[0],x.inputs[2]);K.new(x.outputs[0],o.inputs[0]);return m
def schwarz():
    m=bpy.data.materials.new('schwarz');m.use_nodes=True;N=m.node_tree.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');k=N.new('ShaderNodeEmission');k.inputs[0].default_value=(0,0,0,1);m.node_tree.links.new(k.outputs[0],o.inputs[0]);return m
nie={'water','glow','lit','cyan','skin'}
def weiss_alles():
    W,S_=weiss(),schwarz()
    for o in bpy.context.scene.collection.objects:
        if o.type=='MESH':
            for s in o.material_slots:s.material=S_ if s.material and s.material.name.split('.')[0] in nie else W
