"""مولّد تلقائياً — مكتبة justext لـ APL.

مكتبة justext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية justext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUSTEXT_FUNCS = {
    "جوستيكست_باراجراف_باراجراف": "justext.paragraph.Paragraph",
    "جوستيكست_باراجراف_باراجراف_ألحق_نص": "justext.paragraph.Paragraph.append_text",
    "جوستيكست_باراجراف_باراجراف_ستوبوردس_دينسيتي": "justext.paragraph.Paragraph.stopwords_density",
    "جوستيكست_باراجراف_باراجراف_ستوبوردس_عدد": "justext.paragraph.Paragraph.stopwords_count",
    "جوستيكست_باراجراف_باراجراف_لينكس_دينسيتي": "justext.paragraph.Paragraph.links_density",
    "جوستيكست_باراجراف_باراجراف_يحتوي_نص": "justext.paragraph.Paragraph.contains_text",
    "جوستيكست_كور_باراجراف_ماكير": "justext.core.ParagraphMaker",
    "جوستيكست_كور_باراجراف_ماكير_بدء_يليمينت_NS": "justext.core.ParagraphMaker.startElementNS",
    "جوستيكست_كور_باراجراف_ماكير_تشاراكتيرس": "justext.core.ParagraphMaker.characters",
    "جوستيكست_كور_باراجراف_ماكير_ماك_باراجرافس": "justext.core.ParagraphMaker.make_paragraphs",
    "جوستيكست_كور_باراجراف_ماكير_نهاية_دوكومينت": "justext.core.ParagraphMaker.endDocument",
    "جوستيكست_كور_باراجراف_ماكير_نهاية_يليمينت_NS": "justext.core.ParagraphMaker.endElementNS",
    "جوستيكست_كور_بريبروسيسور": "justext.core.preprocessor",
    "جوستيكست_كور_جوستيكست": "justext.core.justext",
    "جوستيكست_كور_جوستيكست_خطأ": "justext.core.JustextError",
    "جوستيكست_كور_جوستيكست_ديكود_خطأ": "justext.core.JustextDecodeError",
    "جوستيكست_كور_جوستيكست_ينفاليد_خيارات": "justext.core.JustextInvalidOptions",
    "جوستيكست_كور_ديكود_هتمل": "justext.core.decode_html",
    "جوستيكست_كور_ريفيس_باراجراف_كلاسيفيكاتيون": "justext.core.revise_paragraph_classification",
    "جوستيكست_كور_كلاسيفي_باراجرافس": "justext.core.classify_paragraphs",
    "جوستيكست_كور_مسار_معلومات": "justext.core.PathInfo",
    "جوستيكست_كور_مسار_معلومات_ألحق": "justext.core.PathInfo.append",
    "جوستيكست_كور_مسار_معلومات_اسحب": "justext.core.PathInfo.pop",
    "جوستيكست_كور_هتمل_إلى_دوم": "justext.core.html_to_dom",
    "جوستيكست_وتيلس_جلب_ستوبليست": "justext.utils.get_stoplist",
    "جوستيكست_وتيلس_جلب_ستوبليستس": "justext.utils.get_stoplists",
    "جوستيكست_وتيلس_نورماليز_وهيتيسباك": "justext.utils.normalize_whitespace",
    "جوستيكست_وتيلس_هل_بلانك": "justext.utils.is_blank",
}

JUSTEXT_CONSTS = {
    "جوستيكست_كور_MAX_LINK_دينسيتي_افتراضي": "justext.core.MAX_LINK_DENSITY_DEFAULT",
    "جوستيكست_كور_MAX_هيدينج_ديستانك_افتراضي": "justext.core.MAX_HEADING_DISTANCE_DEFAULT",
    "جوستيكست_كور_NO_هيدينجس_افتراضي": "justext.core.NO_HEADINGS_DEFAULT",
    "جوستيكست_كور_افتراضي_ENC_يرورس": "justext.core.DEFAULT_ENC_ERRORS",
    "جوستيكست_كور_افتراضي_ينكودينج": "justext.core.DEFAULT_ENCODING",
    "جوستيكست_كور_ستوبوردس_HIGH_افتراضي": "justext.core.STOPWORDS_HIGH_DEFAULT",
    "جوستيكست_كور_ستوبوردس_LOW_افتراضي": "justext.core.STOPWORDS_LOW_DEFAULT",
    "جوستيكست_كور_طول_HIGH_افتراضي": "justext.core.LENGTH_HIGH_DEFAULT",
    "جوستيكست_كور_طول_LOW_افتراضي": "justext.core.LENGTH_LOW_DEFAULT",
}

IMPORT_MODULES = ['justext', 'justext.core', 'justext.paragraph', 'justext.utils']
IMPORT_CHECK = r"(?<![\w.])(?:justext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUSTEXT_HELP = [
    "# justext - مكتبة justext للغة APL",
]

_JUSTEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _justext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUSTEXT_CONSTS:
        return JUSTEXT_CONSTS[word]
    if word in JUSTEXT_FUNCS:
        return JUSTEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUSTEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUSTEXT_TOKEN.sub(_justext_replace, text)
