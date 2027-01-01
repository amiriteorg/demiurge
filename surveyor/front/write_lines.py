"""Writes the lines as a surveyor delivers them: DXF in millimetres, one file in 3D and one drawn flat, with the same layer names. Also IFC4, and a check that reads them back.

write_lines.py WORK 0 flat    windows from the first try, shape of the wall from the second. That is the sample"""
import sys, json, subprocess, numpy as np, ezdxf
from pathlib import Path
S=Path(sys.argv[1]); M=sys.argv[2]; out=S/'delivery'; out.mkdir(exist_ok=True); W=json.load(open(S/f'windows-{sys.argv[3] if len(sys.argv)>3 else M}.json')); w=np.load(S/f'wall-{M}.npz'); x0,z0,z1,MM=[float(w[k]) for k in ('x0','z0','z1','MM')]; shape=w['shape']
def bulge(x,z): i=int(np.clip((z1-z)*1000/MM,0,shape.shape[0]-1)); j=int(np.clip((x-x0)*1000/MM,0,shape.shape[1]-1)); return float(shape[i,j])
P=lambda x,z:(1000*(x-x0),-1000*bulge(x,z),1000*(z-z0))      # mm: x to the right along the front, y into the house, z up, from the lower left corner of the picture
LAYERS={'K21-H--z':(1,'openings: two sides and a top'),'K21-H--z-tjek':(2,'openings that a person must look at'),'K21-M--0':(5,'front from above, by storey'),'K21-M--1':(5,''),'K21-M--2':(5,''),'K29----z':(3,'cuts from top to bottom')}
L=[]                                                          # (layer, points)
for o in W:
    for s,i in (('left',0),('right',-1)): x=o[s]['x']; zs=np.linspace(o['low'],o['top'][i][1],2); L.append(('K21-H--z',[P(x,z) for z in zs]))
    L.append(('K21-H--z' if o['top_clear'] else 'K21-H--z-tjek',[P(*q) for q in o['top']]))
x1=float(w['x1']); rows=sorted({round((o['low']+min(q[1] for q in o['top']))/2,1) for o in W}); lev=[]
for r in rows:
    if not lev or r-lev[-1]>1.5: lev.append(r)
for i,z in enumerate(lev[:3]): L.append((f'K21-M--{i}',[P(x,z) for x in np.arange(x0+.25,x1-.2,.25)]))
mids=sorted((o['left']['x']+o['right']['x'])/2 for o in W if o['low']>12)
for a,b in zip(mids,mids[1:]): L.append(('K29----z',[P((a+b)/2,z) for z in np.arange(z0+5.5,z1,.25)]))
def dxf(name,flat):
    d=ezdxf.new('R2018'); d.units=ezdxf.units.MM; m=d.modelspace()
    for n,(c,t) in LAYERS.items(): l=d.layers.add(n,color=c); l.description=t
    for n,p in L:
        if flat:
            if n.startswith('K21-M'): q=[(a,-b-3000-1500*int(n[-1])) for a,b,c in p]            # seen from above, below the front
            elif n.startswith('K29'): q=[(19000+b+3000*[k for k,(nn,_) in enumerate(L) if nn=='K29----z'].index([k for k,(nn,pp) in enumerate(L) if pp is p][0]),c) for a,b,c in p]
            else: q=[(a,c) for a,b,c in p]
            m.add_lwpolyline(q,dxfattribs=dict(layer=n))
        else: m.add_polyline3d(p,dxfattribs=dict(layer=n))
    d.saveas(out/f'{name}.dxf'); return d
dxf('front-3d',False); dxf('front-flat',True)
import os; LIB=Path(os.environ['LIBREDWG'])   # the folder with dxf2dwg and dwg2dxf from GNU LibreDWG 0.15
tool=LIB/'dxf2dwg'
for n in ('front-3d','front-flat'):
    d=ezdxf.readfile(out/f'{n}.dxf'); d.dxfversion='R2000'; d.saveas(out/f'{n}-2000.dxf'); r=subprocess.run([tool,'-y','-o',out/f'{n}.dwg',out/f'{n}-2000.dxf'],capture_output=True,text=True); print(n,'dwg',r.returncode,(out/f'{n}.dwg').stat().st_size); (out/f'{n}-2000.dxf').unlink()
import ifcopenshell, ifcopenshell.api.root as root, ifcopenshell.api.unit as unit, ifcopenshell.api.context as ctx, ifcopenshell.api.aggregate as agg, ifcopenshell.api.spatial as sp, ifcopenshell.api.geometry as geo, ifcopenshell.validate
f=ifcopenshell.file(schema='IFC4'); pr=root.create_entity(f,ifc_class='IfcProject',name='Front'); unit.assign_unit(f,length={'is_metric':True,'raw':'MILLIMETRES'}); c=ctx.add_context(f,context_type='Model'); b=ctx.add_context(f,context_type='Model',context_identifier='Annotation',target_view='MODEL_VIEW',parent=c)
site=root.create_entity(f,ifc_class='IfcSite',name='Site'); bl=root.create_entity(f,ifc_class='IfcBuilding',name='Building'); agg.assign_object(f,products=[site],relating_object=pr); agg.assign_object(f,products=[bl],relating_object=site)
for n in LAYERS:
    cur=[f.createIfcPolyline([f.createIfcCartesianPoint([float(v) for v in q]) for q in p]) for k,p in L if k==n]
    if not cur: continue
    rep=f.createIfcShapeRepresentation(b,'Annotation','GeometricCurveSet',[f.createIfcGeometricCurveSet(cur)]); e=root.create_entity(f,ifc_class='IfcAnnotation',name=n); e.Description=LAYERS[n][1] or None; geo.edit_object_placement(f,product=e); geo.assign_representation(f,product=e,representation=rep); sp.assign_container(f,products=[e],relating_structure=bl); f.createIfcPresentationLayerAssignment(n,None,[rep],None)
f.write(str(out/'front.ifc'))
log=ifcopenshell.validate.json_logger(); ifcopenshell.validate.validate(str(out/'front.ifc'),log); print('ifc problems',len(log.statements),log.statements[:2])
back=ifcopenshell.open(str(out/'front.ifc')); n=sum(len(r.Items[0].Elements) for r in back.by_type('IfcShapeRepresentation')); print('lines written',len(L),'| read back from ifc',n)
bin_=LIB/'dwg2dxf'
for nme in ('front-3d','front-flat'):
    subprocess.run([bin_,'-y','-o',S/'back.dxf',out/f'{nme}.dwg'],capture_output=True); r=ezdxf.readfile(S/'back.dxf'); g=[[tuple(v.dxf.location) for v in e.vertices] if e.dxftype()=='POLYLINE' else [tuple(q)[:2] for q in e.get_points()] for e in r.modelspace()]
    src=ezdxf.readfile(out/f'{nme}.dxf'); h=[[tuple(v.dxf.location) for v in e.vertices] if e.dxftype()=='POLYLINE' else [tuple(q)[:2] for q in e.get_points()] for e in src.modelspace()]
    print(nme,'through dwg and back: lines',len(g),'of',len(h),'largest shift %.6f mm'%max(np.abs(np.array(a)-np.array(b)).max() for a,b in zip(g,h)),'layers',sorted({e.dxf.layer for e in r.modelspace()}))
# our wall against the laser's, every half metre
q=np.load(S/'scan.npy'); a,e_,nn=w['a'],w['e'],w['n']; d=(q-a)@nn.astype('f4'); k=(d>-.12)&(d<.12); q=q[k]; d=d[k]; u=(q-a)@e_.astype('f4'); E=[];B=[]
for x in np.arange(x0+.5,x1-.3,.5):
    for z in np.arange(z0+5.5,z1-.3,.5):
        m=(abs(u-x)<.08)&(abs(q[:,2]-z)<.08); o=bulge(x,z)
        if m.sum()<30 or any(x>r['left']['x']-.15 and x<r['right']['x']+.15 and z>r['low']-.3 and z<max(t[1] for t in r['top'])+.1 for r in W): continue
        v=np.median(d[m]); E.append(1000*(o-v)); B.append(1000*v)
E=np.array(E); print(f'shape of the wall: {len(E)} spots, laser from {min(B):.0f} to {max(B):.0f} mm; ours off, half within {np.median(abs(E)):.1f}, nine of ten within {np.quantile(abs(E),.9):.1f} mm; a flat wall would be off half {np.median(np.abs(B)):.1f}, nine of ten {np.quantile(np.abs(B),.9):.1f}')
