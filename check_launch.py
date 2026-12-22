from pathlib import Path
import subprocess,concurrent.futures
domain='kiwiautomation.co.nz'
def check(f):
    route='/'+f.relative_to('production').as_posix().removesuffix('index.html')
    if route=='/404.html':route='/missing-page-launch-test/'
    url='https://'+domain+route
    data=subprocess.check_output(['curl','-sS','--max-time','12','-w','%{http_code}',url])
    assert data[-3:]==(b'404' if f.name=='404.html' else b'200') and data[:-3]==f.read_bytes(),route
files=[f for f in Path('production').rglob('*') if f.suffix in ['.html','.xml','.csv','.txt']]
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(check,files))
print('Verified',len(files),'responses on', 'public HTTPS')
