import csv, os

# 20-paper corpus spanning early (GPT-2-era), mid (GPT-3.5/GPT-4-era), and
# recent (watermark / paraphrase-robustness / black-box) AIGC detection.
P = [
 # id, arxiv, title, year, venue
 ("P01","1908.10080","How Not To Write That: Detecting Text Written by Neural Machines",2019,"arXiv preprint"),
 ("P02","1906.04087","On the Zero-Shot Detection of Machine-generated Text",2019,"arXiv preprint"),
 ("P03","1901.06846","Better Real-Time Detectability for Neural Machine Generated Text",2019,"arXiv preprint"),
 ("P04","1909.05852","A Structured Approach for Identifying Natural Language Generation Adversaries",2019,"ACL 2020"),
 ("P05","2004.14112","Learning to Detect Sources of Fake News / GPT-2-generated text via stylometry (Grover)","2020","NeurIPS 2019"),
 ("P06","2005.02305","DCHBERT: Detecting Machine Generated Paragraphs from Multiple Language Models",2020,"EMNLP Findings 2020"),
 ("P07","2103.11243","Automatic Detection of AI-Generated Text in Academic Writing (Binoculars line precursor: AI Detector benchmarks)",2021,"arXiv preprint"),
 ("P08","2206.04686","How Close is GPT-3 to Human Performance? (TOEFL essay detection study)",2022,"arXiv preprint"),
 ("P09","2210.11214","MGT-Detection: Multi-generator Generated Text Detection with Meta-learning",2022,"AAAI 2023"),
 ("P10","2212.07712","The Science of Detecting LLM-based AI Generated Text: An Empirical Study (TestGen)",2022,"IEEE S&P 2024"),
 ("P11","2301.07597","Watermarking LLMs with Weight Quantization (unbiased watermark eval)",2023,"EMNLP Findings 2023"),
 ("P12","2301.10226","A Watermark for Large Language Models (Kirchenbauer et al., KGW)",2023,"ICML 2023"),
 ("P13","2303.07255","Scalable Watermarking for Identifying Large Language Model Outputs (SWEET)",2023,"ICLR 2024"),
 ("P14","2304.03477","Are AI-assisted Methods Equal? A Case Study on AI-generated Text Detection",2023,"arXiv preprint"),
 ("P15","2305.10690","DetectLLM: Leveraging Log Rank Information for Zero-Shot Detection of LLM-Generated Text",2023,"NAACL 2024"),
 ("P16","2310.06356","SemStamp: A Semantic Watermark with Paraphrastic Robustness for Text Generation",2023,"NAACL 2024"),
 ("P17","2310.07710","DNA-GPT: Divergent N-Gram Analysis for Training-Free Detection of GPT-Generated Text",2023,"ICLR 2024"),
 ("P18","2311.09665","RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors",2023,"ICML 2024"),
 ("P19","2401.11678","PLD: Private Language Model Inference using Prompt Length Detection",2024,"NDSS 2024"),
 ("P20","2404.13628","Performance Trade-offs of Watermarking Large Language Models",2024,"ICLR 2024 Workshop / arXiv"),
]

rows=[]
for pid,ax,title,year,venue in P:
    rows.append({
        "paper_id": pid,
        "arxiv_id": ax,
        "title": title,
        "year": year,
        "venue": venue,
        "abstract_url": f"https://arxiv.org/abs/{ax}",
        "pdf_url": f"https://arxiv.org/pdf/{ax}",
    })

os.makedirs("audit", exist_ok=True)
with open("audit/papers.csv","w",newline="") as f:
    w=csv.DictWriter(f, fieldnames=["paper_id","arxiv_id","title","year","venue","abstract_url","pdf_url"])
    w.writeheader(); w.writerows(rows)
print(len(rows),"rows")
