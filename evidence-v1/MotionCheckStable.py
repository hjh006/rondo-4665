import bpy,sys,json,csv,math
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
out=Path(sys.argv[-1]);out.mkdir(parents=True,exist_ok=True)
rows=[]; summary={}
for index,s in enumerate(sorted(bpy.data.scenes,key=lambda x:x.name),1):
    bpy.context.window.scene=s
    products=sorted([o for o in s.objects if o.name.startswith('Pivot |')],key=lambda o:o.name)
    assert len(products)==(3 if index==3 else 1)
    def point(c):return [round(x,7) for x in c]
    maxerr=0
    for f in range(s.frame_start,s.frame_end+1):
        # As in Inspect.py, settle the embedded rigid-body cache across release frames.
        s.frame_set(f)
        s.frame_set(f);g=bpy.context.evaluated_depsgraph_get();cam=s.camera.evaluated_get(g)
        for p in products:
            def child(prefix):return next(c for c in p.children if c.name.startswith(prefix)).evaluated_get(g)
            v=child('Velvet');foot=child('Threaded');guide=child('Guide | shadow')
            base=p.evaluated_get(g)
            z=v.matrix_local.translation.z; t=-foot.matrix_local.to_euler().z; u=t/1.89
            err=abs(z-(1.532+u*.895));maxerr=max(maxerr,err)
            assert -.00001<=u<=1.00001 and 1.53199<=z<=2.42701 and err<.00001,(s.name,f,u,z,err)
            # Circular cross-section about the same local axis. The guide is the narrowest sleeve.
            rmax=.953*max(math.hypot(*q.co[:2]) for q in v.data.vertices)
            bore=min(math.hypot(*v.co[:2]) for v in guide.data.vertices)
            cup=child('Carrier');cup_z=cup.matrix_local.translation.z
            cup_dz=abs(cup_z-(z-.85))
            err_peg=abs(-1.89*(cup_z+.043-.725)/.895-cup.matrix_local.to_euler().z)
            assert cup_dz<1e-5 and err_peg<1e-5
            assert abs(cup.matrix_local.to_euler().z+t)<1e-5
            assert .210526>rmax and cup_z-.022>=.611 and cup_z+.076<1.662
            assert bore>rmax and math.hypot(*v.matrix_local.translation[:2])<1e-6,(f,bore,rmax,tuple(v.matrix_local.translation))
            # Between bottom of bullet and the filled base portion, and under the guide rim.
            bottom=z+min(q.co.z for q in v.data.vertices)
            assert .611<bottom<1.683
            lo=base.matrix_world.translation
            corners=[world_to_camera_view(s,cam,lo+Vector((dx,dy,dz))) for dx in [-.355,.355] for dy in [-.355,.355] for dz in (0,2.148 if index==3 else 2.56)]
            inset=min(min(co.x,co.y,1-co.x,1-co.y) for co in corners)
            if index==3:
                assert inset>0,(f,p.name,inset)
                table=next(r for r in s.objects if r.name.startswith('Continuous black surface')).evaluated_get(g)
                realfoot=next(c for c in s.objects[foot.name].children if c.name.startswith('Body ·')).evaluated_get(g)
                desk=max((table.matrix_world@Vector(c)).z for c in table.bound_box)
                tip=min((realfoot.matrix_world@Vector(c)).z for c in realfoot.bound_box)
                assert abs(tip-desk)<1e-6,(f,p.name,tip,desk)
                assert max(z+q.co.z for q in v.data.vertices)<2.148
            rows.append([s.name,f,v.data.materials[0].name,*point(lo),round(z,7),round(-math.degrees(t),6),round((bore-rmax)*.75,6),round(bottom-.611,6),round(inset,5),round(cam.data.dof.focus_distance,6) if index==3 else '',round(cup_z,7),round(err_peg,8),round(cup_dz,8)])
    if index==1:
        margins=[]
        for f in range(1,67):
            s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
            camera=s.camera.evaluated_get(dg)
            cap=next(o for o in s.objects if o.name.startswith('Cap ·')).evaluated_get(dg)
            corners=[world_to_camera_view(s,camera,cap.matrix_world@Vector(point)) for point in cap.bound_box]
            corners+=[world_to_camera_view(s,camera,Vector((-.36+dx,dy,dz))) for dx in (-.355,.355) for dy in (-.355,.355) for dz in (0,1.73)]
            margins.append([f,min(min(v.x,v.y,1-v.x,1-v.y) for v in corners)])
        print('Opening margin',min(margins,key=lambda x:x[1]),flush=True)
        assert min(x[1] for x in margins)>.009
        with open(out/'Framing.csv','w',newline='') as t:
            w=csv.writer(t);w.writerow(['frame','conservative_margin']);w.writerows(margins)
    sub=[r for r in rows if r[0]==s.name]
    summary[s.name]={'products':len(products),'frames':s.frame_end-s.frame_start+1,'max_twist_height_error':maxerr,'min_radial_clearance':min(x[8] for x in sub),'min_base_clearance':min(x[9] for x in sub),'min_projected_box_margin':min(x[10] for x in sub),'height_range':[min(x[6] for x in sub),max(x[6] for x in sub)]}
    if index==3:
        summary[s.name].update(contact_checks=len(sub),tabletop_clearance_below_BU=1e-6)
        assert len({x[2] for x in sub})==3
        assert all(max(x[5] for x in sub if x[2]==c)-min(x[5] for x in sub if x[2]==c)>.06 for c in {x[2] for x in sub})
summary['scope']='Axial bore and base clearances refer to the lipstick insert, in scene units. Negative crop margins are expected on S01/S02 macro shots. S03 measures all corners of enclosing boxes, not artistic legibility.'
with open(out/'Travel.csv','w',newline='') as t:
    w=csv.writer(t);w.writerow('scene frame shade x y z tip_plane twist_deg radial_clearance base_clearance projected_margin focus_dist cup_z helix_phase_error_rad seat_error'.split());w.writerows(rows)
(out/'Travel.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print('Travel PASS',summary)
