"""مولّد تلقائياً — مكتبة dotyaml لـ APL.

مكتبة dotyaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dotyaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOTYAML_FUNCS = {
    "دوتيامل_ترانسفورمير_سطّح_قاموس": "dotyaml.transformer.flatten_dict",
    "دوتيامل_ترانسفورمير_كونفيرت_قيمة_إلى_نص": "dotyaml.transformer.convert_value_to_string",
    "دوتيامل_ترانسفورمير_كونفيرت_نص_إلى_قيمة": "dotyaml.transformer.convert_string_to_value",
    "دوتيامل_ترانسفورمير_ونفلاتين_ينف_فارس": "dotyaml.transformer.unflatten_env_vars",
    "دوتيامل_لودير_إعداد_لودير": "dotyaml.loader.ConfigLoader",
    "دوتيامل_لودير_إعداد_لودير_حمّل_عرض": "dotyaml.loader.ConfigLoader.load_view",
    "دوتيامل_لودير_إعداد_لودير_حمّل_فروم_يامل": "dotyaml.loader.ConfigLoader.load_from_yaml",
    "دوتيامل_لودير_إعداد_لودير_حمّل_فروم_ينف": "dotyaml.loader.ConfigLoader.load_from_env",
    "دوتيامل_لودير_إعداد_لودير_ضبط_ينف_فارس": "dotyaml.loader.ConfigLoader.set_env_vars",
    "دوتيامل_لودير_حمّل_إعداد": "dotyaml.loader.load_config",
    "دوتيامل_لودير_حمّل_يامل": "dotyaml.loader.load_yaml",
    "دوتيامل_لودير_حمّل_يامل_عرض": "dotyaml.loader.load_yaml_view",
    "دوتيامل_لودير_ديب_ميرج_ديكتس": "dotyaml.loader.deep_merge_dicts",
    "دوتيامل_ينتيربولاتيون_ينتيربولات_ينف_فارس": "dotyaml.interpolation.interpolate_env_vars",
}

DOTYAML_CONSTS = {
    "دوتيامل_لودير_دوتينف_افيلابل": "dotyaml.loader.DOTENV_AVAILABLE",
}

IMPORT_MODULES = ['dotyaml', 'dotyaml.interpolation', 'dotyaml.loader', 'dotyaml.transformer']
IMPORT_CHECK = r"(?<![\w.])(?:dotyaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOTYAML_HELP = [
    "# dotyaml - مكتبة dotyaml للغة APL",
]

_DOTYAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dotyaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOTYAML_CONSTS:
        return DOTYAML_CONSTS[word]
    if word in DOTYAML_FUNCS:
        return DOTYAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOTYAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOTYAML_TOKEN.sub(_dotyaml_replace, text)
