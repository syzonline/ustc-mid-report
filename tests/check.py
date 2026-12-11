"""Regression tests for blank, short-filled, overflow, 25-30p long report, and draft mode."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
import re
import shutil
import subprocess

root = Path(__file__).resolve().parents[1]
short_title = '面向城市公共交通网络的多尺度客流预测方法与不确定性分析'
long_title = '面向超大规模城市轨道交通网络的多尺度时空客流预测与分布无关不确定性量化研究'


def extract_pages(pdf_path: Path, cwd: Path):
    raw = subprocess.check_output(['pdftotext', '-layout', str(pdf_path), '-'], cwd=cwd, text=True)
    return [''.join(p.split()) for p in raw.split('\f')[:-1]]


def assert_margins(pdf_path: Path, cwd: Path):
    raw_xml = subprocess.check_output(['pdftotext', '-bbox', str(pdf_path), '-'], cwd=cwd).decode('utf-8', errors='replace')
    # Legacy TeX math fonts (e.g. CMEX/CMSY) can emit raw control bytes (< 0x20) in pdftotext -bbox
    clean_xml = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', raw_xml)
    bbox = ET.fromstring(clean_xml)
    words = bbox.findall('.//{*}word')
    bad = [
        (w.text, float(w.get('xMin')), float(w.get('xMax')))
        for w in words
        if float(w.get('xMin')) < 52 or float(w.get('xMax')) > 544
    ]
    assert not bad, f'text outside form margins: {bad[:5]}'


with TemporaryDirectory() as tmp:
    wd = Path(tmp)
    for item in ('report.tex', 'midreport.sty', 'refs.bib'):
        shutil.copy(root / item, wd)
    for sub in ('chapters', 'examples'):
        shutil.copytree(root / sub, wd / sub)
    # Symlink fonts directory to avoid copying ~55MB on every test run
    if (root / 'fonts').exists():
        (wd / 'fonts').symlink_to(root / 'fonts')

    base_main = (root / 'main.tex').read_text()
    short_fields = (root / 'examples/fields.tex').read_text()

    def build_xelatex(name, pkg_opts, extra='', expect_error=False):
        tex = re.sub(r'\\usepackage\[[^\]]*\]\{midreport\}', f'\\\\usepackage[{pkg_opts}]{{midreport}}', base_main)
        tex = tex.replace(r'\begin{document}', extra + '\n' + r'\begin{document}')
        (wd / f'{name}.tex').write_text(tex)
        r = subprocess.run(
            ['xelatex', '-halt-on-error', '-interaction=nonstopmode', f'{name}.tex'],
            cwd=wd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        if expect_error:
            assert r.returncode and "Field 'outputs' exceeds its printable height" in r.stdout, r.stdout[-1200:]
            return None
        assert r.returncode == 0, r.stdout[-1500:]
        assert 'Overfull \\' not in r.stdout and 'Missing character:' not in r.stdout, r.stdout[-1500:]
        pdf = wd / f'{name}.pdf'
        pages = extract_pages(pdf, wd)
        assert_margins(pdf, wd)
        return pdf, pages

    # 1. Strict blank 6-page form (original fonts)
    pdf, pages = build_xelatex('blank', 'strict,original,showprompts')
    assert len(pages) == 6, len(pages)
    for page, label in zip(
        pages,
        ['填表日期', '说明', '一、简况', '二、论文工作进展', '四、下一步研究工作安排', '中期考核评审组成员名单'],
    ):
        assert label in page, f'missing {label}'
    for i in range(2, 5):
        assert pages[i].endswith(str(i - 1)), f'page {i+1} expected footer {i-1}'
    assert not pages[0].endswith('1') and not pages[1].endswith('2')
    assert not pages[5].endswith('4') and not pages[5].endswith('6')
    for token in ('通过', '不通过', '优秀', '良好', '一般'):
        assert token in pages[5], f'missing verdict {token}'
    print('blank (6p, strict, original) OK')

    # 2. Strict short filled 6-page form (original fonts)
    pdf, pages = build_xelatex('filled', 'strict,original,showprompts', short_fields)
    assert len(pages) == 6, len(pages)
    for i in (0, 2, 5):
        assert '陈明' in pages[i] and 'BA000001' in pages[i]
        assert short_title[:8] in pages[i] and short_title[-7:] in pages[i]
    assert '（选填）' in pages[0] and 'uncertainty' in pages[2] and '吴清' in pages[5]
    assert '建议补充分层比较' in pages[5]
    print('filled (6p, strict, original) OK')

    # 3. Strict mode overflow protection
    overflow_tex = r'\renewcommand{\ResearchOutputs}{' + (r'已完成对照实验。\par ' * 20) + '}'
    build_xelatex('overflow', 'strict,original,showprompts', overflow_tex, expect_error=True)
    print('strict overflow rejected OK')

    # 4. Open-source enhanced & draft fallback modes
    pdf, pages = build_xelatex('enhanced_blank', 'strict,enhanced,showprompts')
    assert len(pages) == 6
    fonts_enh = subprocess.check_output(['pdffonts', str(pdf)], cwd=wd, text=True)
    assert 'MaShanZheng' in fonts_enh and 'LXGWWenKai' in fonts_enh
    print('enhanced open-source fallback (6p) OK')

    pdf, pages = build_xelatex('draft_blank', 'strict,draft,showprompts')
    assert len(pages) == 6
    fonts_draft = subprocess.check_output(['pdffonts', str(pdf)], cwd=wd, text=True)
    assert 'TeXGyreTermesX' in fonts_draft and 'FandolSong' in fonts_draft
    print('draft fallback (6p) OK')

    # 5. Long 25-30 page PhD report (long, enhanced + bibtex via latexmk)
    long_tex = base_main.replace(
        r'\begin{document}',
        r'\input{examples/long_demo/meta}' + '\n' + r'\begin{document}',
    )
    (wd / 'long_case.tex').write_text(long_tex)
    r = subprocess.run(
        ['latexmk', '-xelatex', '-halt-on-error', '-interaction=nonstopmode', 'long_case.tex'],
        cwd=wd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    assert r.returncode == 0, r.stdout[-2000:]
    log = (wd / 'long_case.log').read_text(errors='ignore')
    assert 'Overfull \\' not in log, '\n'.join(l for l in log.splitlines() if 'Overfull' in l)
    assert 'Missing character:' not in log, '\n'.join(l for l in log.splitlines() if 'Missing character' in l)
    assert 'There were undefined references' not in log
    assert 'Citation `' not in log

    long_pdf = wd / 'long_case.pdf'
    long_pages = extract_pages(long_pdf, wd)
    n = len(long_pages)
    assert 25 <= n <= 30, f'Expected 25-30 pages for long report stress test, got {n}'
    assert '填表日期' in long_pages[0] and '（选填）' in long_pages[0]
    assert '说明' in long_pages[1]
    assert '一、简况' in long_pages[2] and long_pages[2].endswith('1')
    # Every numbered body page from physical page 3 to N-1 must carry strictly sequential Arabic page numbers 1..(N-3)
    for idx in range(2, n - 1):
        expected_num = str(idx - 1)
        assert long_pages[idx].endswith(expected_num), f'Physical page {idx+1} did not end with {expected_num}'
    # Last page is standalone unnumbered review sheet
    assert '中期考核评审组成员名单' in long_pages[-1]
    assert not long_pages[-1].endswith(str(n - 2)) and not long_pages[-1].endswith(str(n))
    for i in (0, 2, n - 1):
        assert '陈明' in long_pages[i] and 'BA230001' in long_pages[i]
        # Wrapped multi-line titles may interleave adjacent table column labels in pdftotext -layout
        assert long_title[:12] in long_pages[i] and '研究' in long_pages[i]
    full_text = '\n'.join(long_pages)
    for fig_no in ('图1', '图2', '图3', '图4', '图5'):
        assert fig_no in full_text, f'Missing consecutive figure {fig_no}'
    assert '参考文献' in full_text and '[1]' in full_text and '[6]' in full_text
    assert '钱宁' in long_pages[-1] and '通过' in long_pages[-1] and '优秀' in long_pages[-1]
    assert_margins(long_pdf, wd)

    fonts_long = subprocess.check_output(['pdffonts', str(long_pdf)], cwd=wd, text=True)
    for fkey in ('STXingkai', 'STKaiti', 'SimSun', 'SimHei', 'KaiTi_GB2312', 'DengXian', 'TimesNewRoman'):
        assert fkey in fonts_long, f'Expected original font {fkey} in pdffonts:\n{fonts_long}'
    print(f'long_demo ({n}p, long, original, bibtex) OK')
