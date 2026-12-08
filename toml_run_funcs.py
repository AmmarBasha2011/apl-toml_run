"""مولّد تلقائياً — مكتبة toml_run لـ APL.

مكتبة tomlrun للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tomlrun، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOML_RUN_FUNCS = {
    "توملرون_كلي_برينت_رول": "tomlrun.cli.print_rule",
    "توملرون_كلي_جلب_إعداد": "tomlrun.cli.get_config",
    "توملرون_كلي_جلب_سكريبتس": "tomlrun.cli.get_scripts",
    "توملرون_كلي_دوكس_اكتيون": "tomlrun.cli.DocsAction",
    "توملرون_كلي_شغّل": "tomlrun.cli.run",
    "توملرون_كلي_شغّل_سكريبت": "tomlrun.cli.run_script",
    "توملرون_كلي_فبرينت": "tomlrun.cli.vprint",
    "توملرون_كلي_قائمة_سكريبتس": "tomlrun.cli.list_scripts",
    "توملرون_كلي_مين": "tomlrun.cli.main",
    "توملرون_كلي_ينف": "tomlrun.cli.env",
    "توملرون_وتيلس_نص_إلى_منطقي": "tomlrun.utils.str_to_bool",
}

TOML_RUN_CONSTS = {
}

IMPORT_MODULES = ['tomlrun', 'tomlrun.cli', 'tomlrun.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tomlrun)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOML_RUN_HELP = [
    "# toml_run - مكتبة tomlrun للغة APL",
]

_TOML_RUN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toml_run_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOML_RUN_CONSTS:
        return TOML_RUN_CONSTS[word]
    if word in TOML_RUN_FUNCS:
        return TOML_RUN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOML_RUN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOML_RUN_TOKEN.sub(_toml_run_replace, text)
