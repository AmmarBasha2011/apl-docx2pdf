"""مولّد تلقائياً — مكتبة docx2pdf لـ APL.

مكتبة docx2pdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docx2pdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCX2PDF_FUNCS = {
    "دوكس_2_بدف_ريسولف_باثس": "docx2pdf.resolve_paths",
    "دوكس_2_بدف_كلي": "docx2pdf.cli",
    "دوكس_2_بدف_كونفيرت": "docx2pdf.convert",
    "دوكس_2_بدف_ماكوس": "docx2pdf.macos",
    "دوكس_2_بدف_نوافذ": "docx2pdf.windows",
}

DOCX2PDF_CONSTS = {
}

IMPORT_MODULES = ['docx2pdf']
IMPORT_CHECK = r"(?<![\w.])(?:docx2pdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCX2PDF_HELP = [
    "# docx2pdf - مكتبة docx2pdf للغة APL",
]

_DOCX2PDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docx2pdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCX2PDF_CONSTS:
        return DOCX2PDF_CONSTS[word]
    if word in DOCX2PDF_FUNCS:
        return DOCX2PDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCX2PDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCX2PDF_TOKEN.sub(_docx2pdf_replace, text)
