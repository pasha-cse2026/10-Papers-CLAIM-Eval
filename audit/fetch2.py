import csv, os, subprocess, time, json
from pypdf import PdfReader

os.chdir('/workspace')
rows = list(csv.DictReader(open('audit/papers.csv')))
results = {}
for r in rows:
    pid, aid, title = r['paper_id'], r['arxiv_id'], r['title']
    url = f'https://arxiv.org/pdf/{aid}'
    tmp = f'/tmp/v_{pid}.pdf'
    rc = subprocess.run(['curl','-L','-sS','--connect-timeout','20','--max-time','90','-o',tmp,url]).returncode
    ok = rc==0 and os.path.exists(tmp) and os.path.getsize(tmp)>50000
    magic = open(tmp,'rb').read(5) if ok else b''
    info = {'arxiv_id':aid,'title_csv':title,'ok':bool(ok and magic.startswith(b'%PDF-'))}
    if info['ok']:
        try:
            rd = PdfReader(tmp)
            t0 = (rd.pages[0].extract_text() or '')[:300].replace('\n',' | ')
            info['first_page'] = t0
        except Exception as e:
            info['err']=str(e)[:100]
    results[pid]=info
    print(pid, info.get('ok'), info.get('first_page','')[:120], flush=True)
    time.sleep(4)
json.dump(results, open('/tmp/titlecheck.json','w'), indent=1)
