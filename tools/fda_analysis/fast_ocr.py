"""Parallel OCR (same text format as tools/pyq_ocr.py, no page images).
Usage: python -I fast_ocr.py <pdf_dir> <out_dir> stem1 stem2 ..."""
import os, sys
os.environ["OMP_NUM_THREADS"] = "2"
from multiprocessing import Pool
from pathlib import Path
DPI = int(os.environ.get("OCR_DPI", "150"))


def rows(result):
    def vertical(b):  # KEA prints 'Karnataka Examinations Authority' sideways in both margins: tall, narrow boxes
        xs, ys = [p[0] for p in b], [p[1] for p in b]
        return (max(ys) - min(ys)) > 2 * (max(xs) - min(xs)) and (max(ys) - min(ys)) > 80
    items = sorted(((b[0][1], b[0][0], t) for b, t, _ in result or [] if not vertical(b)), key=lambda x: (x[0], x[1]))
    out, cur, y0 = [], [], None
    for y, x, t in items:
        if y0 is not None and y - y0 > 14:
            out.append("   ".join(s for _, s in sorted(cur)))
            cur = []
        if not cur:
            y0 = y
        cur.append((x, t))
    if cur:
        out.append("   ".join(s for _, s in sorted(cur)))
    return out


def work(args):
    pdf_dir, out_dir, stem = args
    import pymupdf
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR(intra_op_num_threads=2, inter_op_num_threads=1)
    doc = pymupdf.open(Path(pdf_dir) / f"{stem}.pdf")
    lines = []
    for i, page in enumerate(doc, 1):
        pix = page.get_pixmap(dpi=DPI)
        import numpy as np
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)[:, :, :3].copy()
        r, g, b = (a[..., i].astype(int) for i in range(3))
        a[(r - g > 40) & (r - b > 40)] = 255          # drop KEA's red watermark; question text is black
        png = pymupdf.Pixmap(pymupdf.csRGB, a.shape[1], a.shape[0], a.tobytes(), False).tobytes("png")
        res, _ = ocr(png)
        lines.append(f"=== page {i} ===")
        lines.extend(rows(res))
    (Path(out_dir) / f"{stem}.txt").write_text("\n".join(lines), encoding="utf-8")
    return f"{stem}: {doc.page_count} pages"


if __name__ == "__main__":
    pdf_dir, out_dir, stems = sys.argv[1], sys.argv[2], sys.argv[3:]
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with Pool(8) as p:
        for r in p.imap_unordered(work, [(pdf_dir, out_dir, s) for s in stems]):
            print(r, flush=True)
