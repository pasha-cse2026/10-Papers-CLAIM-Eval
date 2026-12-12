import csv, os, subprocess, sys, time
from pypdf import PdfReader

os.chdir('/workspace')
rows = list(csv.DictReader(open('audit/papers.csv')))
methods = {
    'arxiv':   lambda i: f'https://arxiv.org/pdf/{i}',
    'export':  lambda i: f'https://export.arxiv.org/pdf/{i}',
}
report = []
for r in rows:
    pid, aid = r['paper_id'], r['arxiv_id']
    dest_txt = f'audit/pdf_text/{pid}_{aid}.txt'
    if os.path.exists(dest_txt):
        report.append((pid, aid, 'cached', '')); continue
    got = None
    for name, fn in methods.items():
        url = fn(aid)
        tmp = f'/tmp/{pid}.pdf'
        for attempt in range(2):
            rc = subprocess.run(['curl','-L','-sS','--connect-timeout','20','--max-time','90',
                                 '-o',tmp,url]).returncode
            ok = rc == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 50_000
            if ok:
                with open(tmp,'rb') as f: magic = f.read(5)
                ok = magic.startswith(b'%PDF-')
            if not ok and attempt == 0:
                time.sleep(3); continue
            break
        if ok:
            try:
                rd = PdfReader(tmp)
                pages = []
                for pi, pg in enumerate(rd.pages):
                    try: txt = pg.extract_text() or ''
                    except Exception as e: txt = f'[page {pi} extract error: {e}]'
                    pages.append(f'===PAGE {pi+1}===\n{txt}')
                with open(dest_txt,'w') as f: f.write('\n'.join(pages))
                got = name
                report.append((pid, aid, name, f'{len(rd.pages)} pages'))
            except Exception as e:
                report.append((pid, aid, 'parse_fail', str(e)[:80]))
        else:
            report.append((pid, aid, 'fail_'+name, f'rc={rc} size={os.path.getsize(tmp) if os.path.exists(tmp) else 0}'))
    if got is None:
        pass
    time.sleep(2)

with open('audit/fetch_report.txt','w') as f:
    for row in report:
        f.write(','.join(row)+'\n')
print(open('audit/fetch_report.txt').read())
