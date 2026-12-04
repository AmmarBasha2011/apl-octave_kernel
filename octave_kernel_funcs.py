"""مولّد تلقائياً — مكتبة octave_kernel لـ APL.

مكتبة octave_kernel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية octave_kernel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OCTAVE_KERNEL_FUNCS = {
    "وكتاف_كيرنيل_كيرنيل_PDF": "octave_kernel.kernel.PDF",
    "وكتاف_كيرنيل_كيرنيل_جلب_كيرنيل_جسون": "octave_kernel.kernel.get_kernel_json",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل": "octave_kernel.kernel.OctaveKernel",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_برينت": "octave_kernel.kernel.OctaveKernel.Print",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_جلب_كومبليتيونس": "octave_kernel.kernel.OctaveKernel.get_completions",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_جلب_كيرنيل_هيلب_عند": "octave_kernel.kernel.OctaveKernel.get_kernel_help_on",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_دو_هل_كومبليت": "octave_kernel.kernel.OctaveKernel.do_is_complete",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_دو_يكسيكوت_ديريكت": "octave_kernel.kernel.OctaveKernel.do_execute_direct",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_راو_ينبوت": "octave_kernel.kernel.OctaveKernel.raw_input",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_ماك_غلاف": "octave_kernel.kernel.OctaveKernel.makeWrapper",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_كيرنيل_هاندل_بلوت_سيتينجس": "octave_kernel.kernel.OctaveKernel.handle_plot_settings",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_ينجين": "octave_kernel.kernel.OctaveEngine",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_ينجين_ماك_فيجوريس": "octave_kernel.kernel.OctaveEngine.make_figures",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_ينجين_يفال": "octave_kernel.kernel.OctaveEngine.eval",
    "وكتاف_كيرنيل_كيرنيل_وكتاف_ينجين_يكستراكت_فيجوريس": "octave_kernel.kernel.OctaveEngine.extract_figures",
}

OCTAVE_KERNEL_CONSTS = {
    "وكتاف_كيرنيل_كيرنيل_STDIN_برومبت": "octave_kernel.kernel.STDIN_PROMPT",
}

IMPORT_MODULES = ['octave_kernel', 'octave_kernel.kernel']
IMPORT_CHECK = r"(?<![\w.])(?:octave_kernel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OCTAVE_KERNEL_HELP = [
    "# octave_kernel - مكتبة octave_kernel للغة APL",
]

_OCTAVE_KERNEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _octave_kernel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OCTAVE_KERNEL_CONSTS:
        return OCTAVE_KERNEL_CONSTS[word]
    if word in OCTAVE_KERNEL_FUNCS:
        return OCTAVE_KERNEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OCTAVE_KERNEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OCTAVE_KERNEL_TOKEN.sub(_octave_kernel_replace, text)
