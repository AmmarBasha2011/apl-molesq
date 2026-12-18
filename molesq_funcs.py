"""مولّد تلقائياً — مكتبة molesq لـ APL.

مكتبة molesq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molesq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLESQ_FUNCS = {
    "موليسك_ترانسفورم_ترانسفورمير": "molesq.transform.Transformer",
    "موليسك_ترانسفورم_ترانسفورمير_ترانسفورم": "molesq.transform.Transformer.transform",
    "موليسك_ترانسفورم_ريشاب_بوينتس": "molesq.transform.reshape_points",
    "موليسك_وتيلس_جريد_فيلد": "molesq.utils.grid_field",
    "موليسك_وتيلس_هل_يتيرابل": "molesq.utils.is_iterable",
    "موليسك_يماج_يماج_ترانسفورمير": "molesq.image.ImageTransformer",
    "موليسك_يماج_يماج_ترانسفورمير_ديفورم_اربيتراري": "molesq.image.ImageTransformer.deform_arbitrary",
    "موليسك_يماج_يماج_ترانسفورمير_ديفورم_فيوبورت": "molesq.image.ImageTransformer.deform_viewport",
    "موليسك_يماج_يماج_ترانسفورمير_ديفورم_كامل": "molesq.image.ImageTransformer.deform_whole",
}

MOLESQ_CONSTS = {
    "موليسك_ترانسفورم_ORDER": "molesq.transform.ORDER",
}

IMPORT_MODULES = ['molesq', 'molesq.image', 'molesq.transform', 'molesq.utils']
IMPORT_CHECK = r"(?<![\w.])(?:molesq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLESQ_HELP = [
    "# molesq - مكتبة molesq للغة APL",
]

_MOLESQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molesq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLESQ_CONSTS:
        return MOLESQ_CONSTS[word]
    if word in MOLESQ_FUNCS:
        return MOLESQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLESQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLESQ_TOKEN.sub(_molesq_replace, text)
