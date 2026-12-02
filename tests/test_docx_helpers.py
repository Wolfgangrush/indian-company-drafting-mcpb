"""Tests for fix_docx_tables.py and build_reference_docx.py."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

SRC_ROOT = Path(__file__).resolve().parent.parent
BASE_DIR = SRC_ROOT / "skills" / "_company_drafting_base"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_fix_docx_tables_applies_profiles_and_header_formatting(tmp_path):
    mod = _load_module("fix_docx_tables", BASE_DIR / "fix_docx_tables.py")
    doc_path = tmp_path / "tables.docx"

    doc = Document()
    for n_cols in (5, 4, 3, 2, 1):
        tbl = doc.add_table(rows=2, cols=n_cols)
        for idx in range(n_cols):
            tbl.cell(0, idx).text = f"Col {idx + 1}"
            tbl.cell(1, idx).text = f"Val {idx + 1}"
    doc.save(str(doc_path))

    count = mod.fix_docx_file(doc_path)
    assert count == 5

    fixed = Document(str(doc_path))
    for tbl in fixed.tables:
        n_cols = len(tbl.columns)
        layouts = tbl._tbl.tblPr.findall(qn("w:tblLayout"))
        assert len(layouts) == 1
        assert layouts[0].get(qn("w:type")) == "fixed"

        grid_cols = tbl._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
        expected = [str(int((mod.USABLE_WIDTH_CM * pct / 100) * 567)) for pct in mod.PROFILES[n_cols]]
        assert [g.get(qn("w:w")) for g in grid_cols] == expected

        for cell in tbl.rows[0].cells:
            assert cell.paragraphs[0].alignment == WD_ALIGN_PARAGRAPH.CENTER
            assert all(run.bold for run in cell.paragraphs[0].runs)


def test_build_reference_docx_creates_nclt_template(tmp_path, monkeypatch):
    mod = _load_module("build_reference_docx", BASE_DIR / "build_reference_docx.py")
    out_docx = tmp_path / "reference.docx"
    monkeypatch.setattr(mod, "OUT_PATH", out_docx)
    mod.main()

    assert out_docx.exists()
    doc = Document(str(out_docx))
    assert doc.styles["Normal"].font.name == "Times New Roman"
    assert doc.styles["Normal"].font.size.pt == 14
    all_text = "\n".join(p.text for p in doc.paragraphs)
    assert "NATIONAL COMPANY LAW TRIBUNAL" in all_text
    assert "HIGH COURT OF JUDICATURE AT BOMBAY" not in all_text
    assert "WRIT PETITION" not in all_text
    assert "Indian Evidence Act 1872" not in all_text
    assert "Bharatiya Sakshya Adhiniyam 2023" in all_text

    # Top-center page number in header; empty footer
    header_para = doc.sections[0].header.paragraphs[0]
    assert header_para.alignment == WD_ALIGN_PARAGRAPH.CENTER
    assert any("PAGE" in (el.text or "") for el in header_para._p.iter())
    assert all(not p.text.strip() for p in doc.sections[0].footer.paragraphs)
