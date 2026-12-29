import ast, sys, time, os, tempfile
# dossier des scripts : celui de ce fichier (a charger avec import runner)
S=os.path.dirname(os.path.abspath(__file__)).replace(os.sep,'/')+'/'
# dossier de travail (images, journal, secours) : <dossier temporaire>/bidalot_rs
W=os.path.join(tempfile.gettempdir(),'bidalot_rs').replace(os.sep,'/')+'/'
os.makedirs(W,exist_ok=True)
LOG=open(W+'trace.log','a',encoding='utf-8')
def log(*a):
    LOG.write(' '.join(map(str,a))+'\n'); LOG.flush()
def tracer(names):
    def t(fr,ev,arg):
        if fr.f_code.co_filename not in names: return None
        if ev=='line': log(fr.f_code.co_filename, fr.f_code.co_name, fr.f_lineno)
        return t
    return t
def go(files, src=None):
    log('=== ',files,time.ctime())
    g={}
    sys.settrace(tracer(set(files)|{'inline'}))
    try:
        for f in files: exec(compile(open(S+f,encoding='utf-8').read(),f,'exec'),g)
        if src: exec(compile(src,'inline','exec'),g)
    finally: sys.settrace(None)
    log('FIN')
    return g
