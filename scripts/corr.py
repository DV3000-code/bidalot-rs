import bpy, sys, os, tempfile, numpy as np
# dossier de travail (images, journal, secours) : <dossier temporaire>/bidalot_rs
S=os.path.join(tempfile.gettempdir(),'bidalot_rs').replace(os.sep,'/')+'/'
for _d in ('frames','sans','corr'): os.makedirs(S+_d,exist_ok=True)
a,b=int(sys.argv[-2]),int(sys.argv[-1])
ease=lambda t:0 if t<=0 else 1 if t>=1 else t*t*t*(t*(6*t-15)+10)
def lire(p):
    im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; im.alpha_mode='CHANNEL_PACKED'; x=np.empty(len(im.pixels),dtype=np.float32); im.pixels.foreach_get(x); s=im.size[:]; bpy.data.images.remove(im); return x,s
for f in range(a,b):
    x,s=lire(S+'frames/f%04d.png'%f); y,_=lire(S+'sans/f%04d.png'%f)
    t=f/24-14; op=1-.93*ease((t-.8)/.8)*(1-ease((t-17.6)/.8)); k=max(op,.2)
    x[3::4]*=y[3::4]+(1-y[3::4])*k
    o=bpy.data.images.new('o',s[0],s[1],alpha=True); o.colorspace_settings.name='Non-Color'; o.alpha_mode='CHANNEL_PACKED'; o.pixels.foreach_set(x); o.filepath_raw=S+'corr/f%04d.png'%f; o.file_format='PNG'; o.save(); bpy.data.images.remove(o)
print('CORR',a,b)
