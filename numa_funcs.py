"""مولّد تلقائياً — مكتبة numa لـ APL.

مكتبة numa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMA_FUNCS = {
    "نوما_بيتماسك_ت": "numa.bitmask_t",
    "نوما_راوندوب": "numa.roundup",
    "نوما_ستشيدول_بيند": "numa.schedule.bind",
    "نوما_ستشيدول_جلب_افينيتيف_كبوس": "numa.schedule.get_affinitive_cpus",
    "نوما_ستشيدول_جلب_افينيتيف_نوديس": "numa.schedule.get_affinitive_nodes",
    "نوما_ستشيدول_جلب_الويد_كبوس_نوم": "numa.schedule.get_allowed_cpus_num",
    "نوما_ستشيدول_جلب_الويد_نوديس_نوم": "numa.schedule.get_allowed_nodes_num",
    "نوما_ستشيدول_جلب_بريفيريد_نود": "numa.schedule.get_preferred_node",
    "نوما_ستشيدول_شغّل_عند_كبوس": "numa.schedule.run_on_cpus",
    "نوما_ستشيدول_شغّل_عند_كل_كبوس": "numa.schedule.run_on_all_cpus",
    "نوما_ستشيدول_شغّل_عند_كل_نوديس": "numa.schedule.run_on_all_nodes",
    "نوما_ستشيدول_شغّل_عند_نوديس": "numa.schedule.run_on_nodes",
    "نوما_ستشيدول_ضبط_بريفيريد_نود": "numa.schedule.set_preferred_node",
    "نوما_كبو_ضبط_ت": "numa.cpu_set_t",
    "نوما_معلومات_جلب_أقصى_بوسيبل_نود": "numa.info.get_max_possible_node",
    "نوما_معلومات_جلب_أقصى_نود": "numa.info.get_max_node",
    "نوما_معلومات_جلب_نوم_كونفيجوريد_كبوس": "numa.info.get_num_configured_cpus",
    "نوما_معلومات_جلب_نوم_كونفيجوريد_نوديس": "numa.info.get_num_configured_nodes",
    "نوما_معلومات_كبو_إلى_نود": "numa.info.cpu_to_node",
    "نوما_معلومات_نود_إلى_كبوس": "numa.info.node_to_cpus",
    "نوما_معلومات_نوما_افيلابل": "numa.info.numa_available",
    "نوما_معلومات_نوما_ديستانك": "numa.info.numa_distance",
    "نوما_معلومات_نوما_هاردوار_معلومات": "numa.info.numa_hardware_info",
    "نوما_ميموري_جلب_الوكاتيون_الويد_نوديس": "numa.memory.get_allocation_allowed_nodes",
    "نوما_ميموري_جلب_تشابك_نوديس": "numa.memory.get_interleave_nodes",
    "نوما_ميموري_جلب_ميمبيند_نوديس": "numa.memory.get_membind_nodes",
    "نوما_ميموري_ضبط_تشابك_نوديس": "numa.memory.set_interleave_nodes",
    "نوما_ميموري_ضبط_لوكال_الوك": "numa.memory.set_local_alloc",
    "نوما_ميموري_ضبط_ميمبيند_نوديس": "numa.memory.set_membind_nodes",
    "نوما_ميموري_نود_ميموري_معلومات": "numa.memory.node_memory_info",
    "نوما_نوديماسك_ت": "numa.nodemask_t",
    "نوما_وتيلس_جلب_بيتسيت_قائمة": "numa.utils.get_bitset_list",
}

NUMA_CONSTS = {
    "نوما_MAX_نومانوديس": "numa.MAX_NUMANODES",
    "نوما_NR_CPUS": "numa.NR_CPUS",
    "نوما_RTLD_LOCAL": "numa.RTLD_LOCAL",
    "نوما_RTLD_جلوبال": "numa.RTLD_GLOBAL",
    "نوما_افتراضي_MODE": "numa.DEFAULT_MODE",
}

IMPORT_MODULES = ['numa', 'numa.info', 'numa.memory', 'numa.schedule', 'numa.utils']
IMPORT_CHECK = r"(?<![\w.])(?:numa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMA_HELP = [
    "# numa - مكتبة numa للغة APL",
]

_NUMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMA_CONSTS:
        return NUMA_CONSTS[word]
    if word in NUMA_FUNCS:
        return NUMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMA_TOKEN.sub(_numa_replace, text)
