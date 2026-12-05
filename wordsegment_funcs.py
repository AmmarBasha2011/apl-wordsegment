"""مولّد تلقائياً — مكتبة wordsegment لـ APL.

مكتبة wordsegment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wordsegment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WORDSEGMENT_FUNCS = {
    "وردسيجمينت_سيجمينتير": "wordsegment.Segmenter",
    "وردسيجمينت_سيجمينتير_بارس": "wordsegment.Segmenter.parse",
    "وردسيجمينت_سيجمينتير_حمّل": "wordsegment.Segmenter.load",
    "وردسيجمينت_سيجمينتير_ديفيد": "wordsegment.Segmenter.divide",
    "وردسيجمينت_سيجمينتير_سكور": "wordsegment.Segmenter.score",
    "وردسيجمينت_سيجمينتير_سيجمينت": "wordsegment.Segmenter.segment",
    "وردسيجمينت_سيجمينتير_كلين": "wordsegment.Segmenter.clean",
    "وردسيجمينت_سيجمينتير_يسيجمينت": "wordsegment.Segmenter.isegment",
    "وردسيجمينت_مين": "wordsegment.main",
}

WORDSEGMENT_CONSTS = {
    "وردسيجمينت_سيجمينتير_LIMIT": "wordsegment.Segmenter.LIMIT",
    "وردسيجمينت_سيجمينتير_TOTAL": "wordsegment.Segmenter.TOTAL",
    "وردسيجمينت_سيجمينتير_WORDS_فيلينام": "wordsegment.Segmenter.WORDS_FILENAME",
    "وردسيجمينت_سيجمينتير_بيجرامس_فيلينام": "wordsegment.Segmenter.BIGRAMS_FILENAME",
    "وردسيجمينت_سيجمينتير_ونيجرامس_فيلينام": "wordsegment.Segmenter.UNIGRAMS_FILENAME",
}

IMPORT_MODULES = ['wordsegment']
IMPORT_CHECK = r"(?<![\w.])(?:wordsegment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WORDSEGMENT_HELP = [
    "# wordsegment - مكتبة wordsegment للغة APL",
]

_WORDSEGMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wordsegment_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WORDSEGMENT_CONSTS:
        return WORDSEGMENT_CONSTS[word]
    if word in WORDSEGMENT_FUNCS:
        return WORDSEGMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WORDSEGMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WORDSEGMENT_TOKEN.sub(_wordsegment_replace, text)
