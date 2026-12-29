import bpy, sys, os, tempfile, array
# dossier de travail (images, journal, secours) : <dossier temporaire>/bidalot_rs
S=os.path.join(tempfile.gettempdir(),'bidalot_rs').replace(os.sep,'/')+'/'
for _d in ('frames','sans','corr'): os.makedirs(S+_d,exist_ok=True)
out=sys.argv[-1]
sc=bpy.context.scene; W,H=1920,1080
im=bpy.data.images.new('bg',W,H); px=array.array('f')
for y in range(H):
    t=y/H; c=[.16+.30*(1-t),.20+.31*(1-t),.27+.32*(1-t),1.0]; px.extend(c*W)
im.pixels.foreach_set(px); im.filepath_raw=S+'bg.png'; im.file_format='PNG'; im.save()
sc.view_settings.view_transform='Standard'
ed=sc.sequence_editor_create(); st=ed.strips if hasattr(ed,'strips') else ed.sequences
fr=sorted(os.listdir(S+'frames'))
b=st.new_image('bg',S+'bg.png',1,1); b.frame_final_duration=len(fr)
a=st.new_image('moto',S+'frames/'+fr[0],2,1)
for f in fr[1:]: a.elements.append(f)
a.frame_final_duration=len(fr); a.blend_type='ALPHA_OVER'
r=sc.render; r.resolution_x,r.resolution_y,r.resolution_percentage,r.fps=W,H,100,24
sc.frame_start,sc.frame_end=1,len(fr)
if hasattr(r.image_settings,'media_type'): r.image_settings.media_type='VIDEO'
r.image_settings.file_format='FFMPEG'; r.ffmpeg.format='MPEG4'; r.ffmpeg.codec='H264'; r.ffmpeg.constant_rate_factor='HIGH'
r.filepath=out; r.use_file_extension=False
bpy.ops.render.render(animation=True)
# controle : relire la video
c=bpy.data.movieclips.load(out); print('CLIP',c.size[:],c.frame_duration,c.fps)
if hasattr(r.image_settings,'media_type'): r.image_settings.media_type='IMAGE'
r.image_settings.file_format='PNG'
for s in list(st): st.remove(s)
m=st.new_movie('v',out,1,1); r.resolution_percentage=50
for f in (205,440,628,648,700,862): sc.frame_set(f); r.filepath=S+'chk%d.png'%f; bpy.ops.render.render(write_still=True)
