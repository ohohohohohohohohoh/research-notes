"""Rebuild results from adjacency masks and optional local router labels.
Run Python 3.12 without -O. No web access. Each symbolic module gets a new
Wolfram kernel. Pass --python-only when a Wolfram license is unavailable.
"""
import argparse,sys,subprocess,os,re,json,shutil,hashlib,platform,time
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
out=root/'data'
python_tasks=['project_trace','music','seams','labels','optics','prices','schedule','robust','independent','tomography','fourier','fusion']
wl_tasks=dict(fabric=16,seams=49,cycles=31,optics=25,inversion=17,cuts=27,metrics=16,fourier=24,fusion=19,music=12)
def splitargs():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--python-only',action='store_true',help="Skip all Wolfram checks.")
    p.add_argument('--wolfram-only',action='store_true',help="Use the existing JSON results.")
    p.add_argument('--verbose',action='store_true',help='Show stdout from each module.')
    args=p.parse_args()
    if args.python_only and args.wolfram_only:p.error('Select one mode only.')
    return args
def which_wolfram():
    cand=[os.environ.get('WOLFRAMSCRIPT'),shutil.which('wolframscript'),
          'C:/Program Files/Wolfram Research/WolframScript/wolframscript.exe']
    for path in cand:
        if path and Path(path).is_file():return str(path)
    raise RuntimeError('Set WOLFRAMSCRIPT or run python rerun.py --python-only.')
def launch(command,verbose):
    env=os.environ.copy()
    env.update(PYTHONIOENCODING='utf-8',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
    log=subprocess.run(command,cwd=root,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=900)
    raw=log.stdout.decode('utf8',errors='replace').replace('\r\n','\n')
    if verbose or log.returncode:print(raw,flush=True)
    log.check_returncode()
    return raw
def at(f):return json.loads((out/(f+'.json')).read_text(encoding='utf8'))
def inspect(with_routes):
    seals=at('seams_proof')
    assert [seals[t]['Q'][:3] for t in ['2','4']]==[[10,100,1000],[18,336,6396]]
    assert seals['4']['blocks']==[[2,4],[2,3],[12,12],[4,2]]
    assert seals['4']['states']['ABC']==[24,23] and seals['4']['states']['ACB']==[24,47]
    assert [len(at('labels')[k]['one_copy']) for k in ['2','4']]==[6,8]
    assert [len(at('labels')[k]['two_copies']) for k in ['2','4']]==[40,80]
    assert [v['recovered'] for v in at('music')['phrases'].values()]==[[0,1,2,4,3,2,1,0],[3,1,0,2,1,3,2,4]]
    assert abs(at('optics')['optimal'][0]['success']-.6443375672974064)<1.e-11
    if with_routes: assert at('tomography')['full']['distinct']==669 and at('tomography')['full']['total']==22067
    if with_routes: assert at('tomography')['six']['three_prices']==[4,5]
    if with_routes: assert at('independent')['unique_placements']==2627625
    if with_routes: assert at('independent')['recovered_frontier']['8']=='2352/2069'
    assert at('fourier_trees')[-1]['minimum']==96 and at('fourier_trees')[-1]['optimal_trees']==243
    assert at('prices')['tables']['8']['4']['R']=='33/28'
    assert at('fusion')['triple_tests']==648000
    assert (root/'output/sound/three_voices.wav').stat().st_size==1996844
def main():
    if not __debug__:raise RuntimeError('Keep assertions enabled.')
    import numpy,scipy
    a=splitargs()
    print('Python',sys.version.split()[0],'NumPy',numpy.__version__,'SciPy',scipy.__version__,flush=True)
    if not a.wolfram_only:
        with_routes=(out/'routes.npz').is_file()
        for tag in python_tasks:
            if not with_routes and tag in {'project_trace','schedule','robust','independent','tomography'}:
                print('SKIP Python',tag,'(local data/routes.npz required)',flush=True)
                continue
            launch([sys.executable,'-B','code/'+tag+'.py'],a.verbose)
            print('OK Python',tag,flush=True)
        inspect(with_routes)
        print('OK headline results.' if with_routes else 'OK public subset. Five routing modules skipped.',flush=True)
    if not a.python_only:
        exe=which_wolfram()
        for tag,n in wl_tasks.items():
            log=launch([exe,'-file','code/verify_'+tag+'.wl'],a.verbose)
            if ('FAIL' in log or '::' in log or not re.search('^DONE '+str(n)+' ',log,flags=re.M) or
                len(re.findall('^PASS ',log,flags=re.M))!=n):
                print(log)
                raise RuntimeError('Incomplete run '+tag)
            (out/(tag+'_wolfram.txt')).write_text(log,encoding='utf-8',newline='\n')
            print('OK Wolfram',tag,n,flush=True)
        assert sum(wl_tasks.values())==236
        print('Wolfram PASS',sum(wl_tasks.values()),flush=True)
if __name__=='__main__':main()
