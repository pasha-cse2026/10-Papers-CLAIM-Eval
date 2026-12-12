import os, subprocess, time
from pypdf import PdfReader
targets = [
  ('V_DLLM','2306.05540'),   # DetectLLM (OpenAlex-verified)
  ('V_M4','2305.14902'),     # M4 benchmark (OpenAlex-verified)
  ('V_FAST','2310.05130'),   # Fast-DetectGPT (OpenAlex-verified)
]
for pid, aid in targets:
    tmp=f'/tmp/w_{pid}.pdf'
    rc=subprocess.run(['curl','-L','-sS','--connect-timeout','20','--max-time','90','-o',tmp,f'https://arxiv.org/pdf/{aid}']).returncode
    ok = rc==0 and os.path.exists(tmp) and os.path.getsize(tmp)>50000 and open(tmp,'rb').read(5)==b'%PDF-'
    head=''
    if ok:
        rd=PdfReader(tmp)
        head=(rd.pages[0].extract_text() or '')[:120].replace('\n',' | ')
        pages=['===PAGE %d===\n%s'%(i+1,(p.extract_text() or '')) for i,p in enumerate(rd.pages)]
        open(f'/tmp/w_{pid}.txt','w').write('\n'.join(pages))
    print(pid, aid, 'OK' if ok else 'FAIL', '::', head, flush=True)
    time.sleep(4)
