import os, subprocess, time, json
from pypdf import PdfReader

os.makedirs('/workspace/audit/pdf_text', exist_ok=True)
# verified arxiv ids from OpenAlex title-match + fetch2 first-page confirmation
targets = [
  ('P12','2301.10226','A Watermark for Large Language Models'),
  ('P11','2301.07597','Watermarking LLMs with Weight Quantization'),  # verify title in PDF
  ('P16','2310.06356','SemStamp'),
  ('P13','2303.07255','Scalable Watermarking SWEET'),
  ('P18','2311.09665','RAID benchmark'),
  ('P14','2304.03477','AI-assisted methods case study'),
  ('P20','2404.13628','Performance trade-offs watermarking'),
  ('P17','2310.07710','DNA-GPT claimed id (verify)'),
  ('N_DNA','2305.17359','DNA-GPT (OpenAlex-verified)'),
  ('N_BIN','2401.12070','Binoculars (OpenAlex-verified)'),
  ('N_DGPT','2301.11305','DetectGPT (OpenAlex-verified)'),
  ('N_ACT','2212.07712','untested placeholder'),
]
for pid, aid, note in targets:
    tmp=f'/tmp/w_{pid}.pdf'
    rc=subprocess.run(['curl','-L','-sS','--connect-timeout','20','--max-time','90','-o',tmp,f'https://arxiv.org/pdf/{aid}']).returncode
    ok = rc==0 and os.path.exists(tmp) and os.path.getsize(tmp)>50000 and open(tmp,'rb').read(5)==b'%PDF-'
    head=''
    if ok:
        try:
            rd=PdfReader(tmp)
            head=(rd.pages[0].extract_text() or '')[:160].replace('\n',' | ')
            pages=['===PAGE %d===\n%s'%(i+1,(p.extract_text() or '')) for i,p in enumerate(rd.pages)]
            open(f'/tmp/w_{pid}.txt','w').write('\n'.join(pages))
        except Exception as e: head='PARSE_ERR '+str(e)[:60]
    print(pid, aid, 'OK' if ok else 'FAIL', '::', head[:150], flush=True)
    time.sleep(4)
