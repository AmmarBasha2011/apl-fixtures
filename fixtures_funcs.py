"""مولّد تلقائياً — مكتبة fixtures لـ APL.

مكتبة fixtures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fixtures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FIXTURES_FUNCS = {
    "فيكستوريس_تيستكاس_تيست_ويث_فيكستوريس": "fixtures.testcase.TestWithFixtures",
    "فيكستوريس_تيستكاس_تيست_ويث_فيكستوريس_وس_فيكستور": "fixtures.testcase.TestWithFixtures.useFixture",
    "فيكستوريس_فيكستور_سيتوب_خطأ": "fixtures.fixture.SetupError",
    "فيكستوريس_فيكستور_فونكتيون_فيكستور": "fixtures.fixture.FunctionFixture",
    "فيكستوريس_فيكستور_فونكتيون_فيكستور_ريسيت": "fixtures.fixture.FunctionFixture.reset",
    "فيكستوريس_فيكستور_فيكستور": "fixtures.fixture.Fixture",
    "فيكستوريس_فيكستور_فيكستور_أضف_ديتيل": "fixtures.fixture.Fixture.addDetail",
    "فيكستوريس_فيكستور_فيكستور_أضف_كلينوب": "fixtures.fixture.Fixture.addCleanup",
    "فيكستوريس_فيكستور_فيكستور_جلب_ديتيلس": "fixtures.fixture.Fixture.getDetails",
    "فيكستوريس_فيكستور_فيكستور_ريسيت": "fixtures.fixture.Fixture.reset",
    "فيكستوريس_فيكستور_فيكستور_ضبط_وب": "fixtures.fixture.Fixture.setUp",
    "فيكستوريس_فيكستور_فيكستور_كلين_وب": "fixtures.fixture.Fixture.cleanUp",
    "فيكستوريس_فيكستور_فيكستور_وس_فيكستور": "fixtures.fixture.Fixture.useFixture",
    "فيكستوريس_فيكستور_كومباوند_فيكستور": "fixtures.fixture.CompoundFixture",
    "فيكستوريس_فيكستور_كومبين_ديتيلس": "fixtures.fixture.combine_details",
    "فيكستوريس_فيكستور_ميثود_فيكستور": "fixtures.fixture.MethodFixture",
    "فيكستوريس_فيكستور_ميثود_فيكستور_ريسيت": "fixtures.fixture.MethodFixture.reset",
    "فيكستوريس_فيكستور_ميثود_فيكستور_كلين_وب": "fixtures.fixture.MethodFixture.cleanUp",
    "فيكستوريس_كالماني_استدعاء_كثير": "fixtures.callmany.CallMany",
    "فيكستوريس_كالماني_استدعاء_كثير_بوش": "fixtures.callmany.CallMany.push",
    "فيكستوريس_كالماني_مولتيبل_يكسيبتيونس": "fixtures.callmany.MultipleExceptions",
}

FIXTURES_CONSTS = {
    "فيكستوريس_فيكستور_TYPE_تشيكينج": "fixtures.fixture.TYPE_CHECKING",
    "فيكستوريس_كالماني_TYPE_تشيكينج": "fixtures.callmany.TYPE_CHECKING",
}

IMPORT_MODULES = ['fixtures', 'fixtures.callmany', 'fixtures.fixture', 'fixtures.testcase']
IMPORT_CHECK = r"(?<![\w.])(?:fixtures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FIXTURES_HELP = [
    "# fixtures - مكتبة fixtures للغة APL",
]

_FIXTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fixtures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FIXTURES_CONSTS:
        return FIXTURES_CONSTS[word]
    if word in FIXTURES_FUNCS:
        return FIXTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FIXTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FIXTURES_TOKEN.sub(_fixtures_replace, text)
