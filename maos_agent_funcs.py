"""مولّد تلقائياً — مكتبة maos_agent لـ APL.

مكتبة maos_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maos_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAOS_AGENT_FUNCS = {
    "ماوس_اجينت_ديكوراتورس_تاسك_كونتيكست": "maos_agent.decorators.TaskContext",
    "ماوس_اجينت_ديكوراتورس_تاسك_كونتيكست_ستيب": "maos_agent.decorators.TaskContext.step",
    "ماوس_اجينت_ديكوراتورس_ينسترومينت_تول": "maos_agent.decorators.instrument_tool",
    "ماوس_اجينت_كور_ماوس_اجينت": "maos_agent.core.MaosAgent",
    "ماوس_اجينت_كور_ماوس_اجينت_تاسك": "maos_agent.core.MaosAgent.task",
    "ماوس_اجينت_كور_ماوس_اجينت_تشيك_هيلث": "maos_agent.core.MaosAgent.check_health",
    "ماوس_اجينت_كور_ماوس_اجينت_تول": "maos_agent.core.MaosAgent.tool",
    "ماوس_اجينت_ليفيسيكل_سبوت_ينتيروبتيون_خطأ": "maos_agent.lifecycle.SpotInterruptionError",
    "ماوس_اجينت_ليفيسيكل_ليفيسيكل_ماناجير": "maos_agent.lifecycle.LifecycleManager",
    "ماوس_اجينت_ليفيسيكل_ليفيسيكل_ماناجير_تشيك_هيلث": "maos_agent.lifecycle.LifecycleManager.check_health",
    "ماوس_اجينت_ميتريكس_ميتريكس_ماناجير": "maos_agent.metrics.MetricsManager",
    "ماوس_اجينت_ميتريكس_ميتريكس_ماناجير_ريكورد_تاسك_سوكسيس": "maos_agent.metrics.MetricsManager.record_task_success",
    "ماوس_اجينت_ميتريكس_ميتريكس_ماناجير_ريكورد_توكينس": "maos_agent.metrics.MetricsManager.record_tokens",
    "ماوس_اجينت_ميتريكس_ميتريكس_ماناجير_ريكورد_تول": "maos_agent.metrics.MetricsManager.record_tool",
    "ماوس_اجينت_ميتريكس_ميتريكس_ماناجير_ريكورد_دوراتيون": "maos_agent.metrics.MetricsManager.record_duration",
    "ماوس_اجينت_ميتريكس_ميتريكس_ماناجير_ريكورد_ستيبس": "maos_agent.metrics.MetricsManager.record_steps",
}

MAOS_AGENT_CONSTS = {
}

IMPORT_MODULES = ['maos_agent', 'maos_agent.core', 'maos_agent.decorators', 'maos_agent.lifecycle', 'maos_agent.metrics']
IMPORT_CHECK = r"(?<![\w.])(?:maos_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAOS_AGENT_HELP = [
    "# maos_agent - مكتبة maos_agent للغة APL",
]

_MAOS_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maos_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAOS_AGENT_CONSTS:
        return MAOS_AGENT_CONSTS[word]
    if word in MAOS_AGENT_FUNCS:
        return MAOS_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAOS_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAOS_AGENT_TOKEN.sub(_maos_agent_replace, text)
