Last updated: 2026-12-05

# مكتبة fixtures للغة APL

مكتبة fixtures للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fixtures`.

## التثبيت

```
عمار مكتبة تحميل fixtures
```

أو من داخل مشروعك:

```apl
استورد fixtures
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fixtures`، فلازم تكون متسطبة:

```
pip install fixtures
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 21، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيكستوريس_تيستكاس_تيست_ويث_فيكستوريس` | `fixtures.testcase.TestWithFixtures` | دالة |
| `فيكستوريس_تيستكاس_تيست_ويث_فيكستوريس_وس_فيكستور` | `fixtures.testcase.TestWithFixtures.useFixture` | دالة |
| `فيكستوريس_فيكستور_سيتوب_خطأ` | `fixtures.fixture.SetupError` | دالة |
| `فيكستوريس_فيكستور_فونكتيون_فيكستور` | `fixtures.fixture.FunctionFixture` | دالة |
| `فيكستوريس_فيكستور_فونكتيون_فيكستور_ريسيت` | `fixtures.fixture.FunctionFixture.reset` | دالة |
| `فيكستوريس_فيكستور_فيكستور` | `fixtures.fixture.Fixture` | دالة |
| `فيكستوريس_فيكستور_فيكستور_أضف_ديتيل` | `fixtures.fixture.Fixture.addDetail` | دالة |
| `فيكستوريس_فيكستور_فيكستور_أضف_كلينوب` | `fixtures.fixture.Fixture.addCleanup` | دالة |
| `فيكستوريس_فيكستور_فيكستور_جلب_ديتيلس` | `fixtures.fixture.Fixture.getDetails` | دالة |
| `فيكستوريس_فيكستور_فيكستور_ريسيت` | `fixtures.fixture.Fixture.reset` | دالة |
| `فيكستوريس_فيكستور_فيكستور_ضبط_وب` | `fixtures.fixture.Fixture.setUp` | دالة |
| `فيكستوريس_فيكستور_فيكستور_كلين_وب` | `fixtures.fixture.Fixture.cleanUp` | دالة |
| `فيكستوريس_فيكستور_فيكستور_وس_فيكستور` | `fixtures.fixture.Fixture.useFixture` | دالة |
| `فيكستوريس_فيكستور_كومباوند_فيكستور` | `fixtures.fixture.CompoundFixture` | دالة |
| `فيكستوريس_فيكستور_كومبين_ديتيلس` | `fixtures.fixture.combine_details` | دالة |
| `فيكستوريس_فيكستور_ميثود_فيكستور` | `fixtures.fixture.MethodFixture` | دالة |
| `فيكستوريس_فيكستور_ميثود_فيكستور_ريسيت` | `fixtures.fixture.MethodFixture.reset` | دالة |
| `فيكستوريس_فيكستور_ميثود_فيكستور_كلين_وب` | `fixtures.fixture.MethodFixture.cleanUp` | دالة |
| `فيكستوريس_كالماني_استدعاء_كثير` | `fixtures.callmany.CallMany` | دالة |
| `فيكستوريس_كالماني_استدعاء_كثير_بوش` | `fixtures.callmany.CallMany.push` | دالة |
| `فيكستوريس_كالماني_مولتيبل_يكسيبتيونس` | `fixtures.callmany.MultipleExceptions` | دالة |
| `فيكستوريس_فيكستور_TYPE_تشيكينج` | `fixtures.fixture.TYPE_CHECKING` | ثابت |
| `فيكستوريس_كالماني_TYPE_تشيكينج` | `fixtures.callmany.TYPE_CHECKING` | ثابت |
