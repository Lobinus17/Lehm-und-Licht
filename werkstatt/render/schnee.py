# Schneebilder: alles schwarz, nur nach oben zeigende Flächen weiß. Das Spiel blendet sie im Winter ein
from lib import *
import lib,models,models2,models3,models4,models5
os.makedirs(OUT+'/schnee',exist_ok=True);lib.SAMPLES=32;O=lib.OUT
L={k:(v[0],v[1],v[2],v[3]) for k,v in models.NAMES.items() if v[0]};L.update(models2.LISTE);L.update({k:(1,48,f,(a,)) for k,(f,a) in models3.D.items()});L.update(models4.D);L.update(models5.D)
def weiss():
    m=bpy.data.materials.new('schnee');m.use_nodes=True;N=m.node_tree.nodes;K=m.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');K.new(g.outputs['Normal'],s.inputs[0]);a=N.new('ShaderNodeMath');a.operation='ABSOLUTE';K.new(s.outputs[2],a.inputs[0])
    t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;c=N.new('ShaderNodeTexCoord');K.new(c.outputs['Object'],t.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';K.new(t.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.35;K.new(a.outputs[0],ad.inputs[2])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.62;r.color_ramp.elements[1].position=.80;K.new(ad.outputs[0],r.inputs[0]);d=N.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.86,.89,.95,1);k=N.new('ShaderNodeEmission');k.inputs[0].default_value=(0,0,0,1);x=N.new('ShaderNodeMixShader');K.new(r.outputs[0],x.inputs[0]);K.new(k.outputs[0],x.inputs[1]);K.new(d.outputs[0],x.inputs[2]);K.new(x.outputs[0],o.inputs[0]);return m
def schwarz():
    m=bpy.data.materials.new('schwarz');m.use_nodes=True;N=m.node_tree.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');k=N.new('ShaderNodeEmission');k.inputs[0].default_value=(0,0,0,1);m.node_tree.links.new(k.outputs[0],o.inputs[0]);return m
nie={'water','glow','lit','cyan','skin'}
for n,(sz,H,f,a) in L.items():
    if n.startswith(('dgras','dblum','dschilf','steg')) or n[:4]=='wald' and 0 or os.path.exists(f'{O}/schnee/{n}.png'):continue
    R.seed(n);reset()
    try:
        f(*a);W,S_=weiss(),schwarz()
        for o in bpy.context.scene.collection.objects:
            if o.type!='MESH':continue
            for s in o.material_slots:s.material=S_ if s.material and s.material.name.split('.')[0] in nie else W
        # kein Schattenfänger: shoot legt ihn an, hier ausblenden
        lib.OUT=O+'/schnee';old=set(bpy.data.objects);r=bpy.ops.render.render
        shoot(n,sz,H,right=70+(sz>4)*70,below=24,sc=1);lib.OUT=O;print('OK',n,flush=True)
    except Exception:
        import traceback;print('FEHLER',n,traceback.format_exc()[-500:],flush=True)
