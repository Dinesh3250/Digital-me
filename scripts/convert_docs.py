from pathlib import Path
import pymupdf4llm



def convert_pdf_to_md(pdf_path: Path, out_dir: Path):
    out = out_dir / pdf_path.with_suffix(".md").name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(pymupdf4llm.to_markdown(pdf_path), encoding="utf-8")
    print(f"Converted {pdf_path} to {out}")


#convert_pdf_to_md(Path("resume.pdf"), Path("knowledge"))
#convert_pdf_to_md(Path("Social_Distance_Monitoring_paper.pdf"), Path("knowledge/published_paper"))
convert_pdf_to_md(Path("llm_based_bug_debug.pdf"), Path("knowledge/published_paper"))