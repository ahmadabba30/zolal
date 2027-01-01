# Zolal: Persian (Farsi) and RTL UI skill

A UI cleanup skill built for Persian and right-to-left products. It removes the AI-generated look from an interface, then fixes the Persian side: layout direction, digits, toman and rial, Jalali dates, inputs that reject Persian digits, search that misses Arabic letters, half-spaces and ezafe spelling.

It works on left-to-right interfaces too, in Claude Code and other coding agents. *Zolal* (زلال) is Persian for "clear", the way water is clear.

[توضیحات فارسی](#persian)

![A Persian stationery shop screen losing its gradients, emoji and badges, then switching to RTL with Persian digits, prices and dates](assets/demo.gif)

## Install

**Claude Code, as a plugin**

```
/plugin marketplace add ahmadabba30/zolal
/plugin install zolal@zolal-marketplace
```

**Other agents**

```bash
npx skills add ahmadabba30/zolal
```

**By hand:** copy `skills/zolal-persian-rtl` into your project's `.claude/skills/` folder.

## Use

Ask in your own words, in English or Persian:

- "Clean this screen with zolal"
- "Audit only, do not edit"
- "Build this dashboard, then check it with zolal"
- "Fix only the copy"

With the plugin installed, you can also call it directly with `/zolal:zolal-persian-rtl`.

## Before and after

The original is on the right, the cleaned screen on the left.

![The same screen after and before cleanup](assets/before-after.png)

## What it covers

80 rules in six groups, 18 of them for Persian and RTL:

| Code | Group | Examples |
|---|---|---|
| C | Clutter | Gradients, emoji as icons, a badge on every row, colored edge stripes |
| W | Words | Slogans, "Oops!", vague buttons, invented numbers |
| L | Layout | Boxes in boxes, edges a few pixels off, nested scrolling |
| I | Identity | Colors, fonts and icons nobody chose |
| B | Behavior | Loading states, form validation, filters lost on refresh |
| P | Persian and RTL | Direction, digits, toman and rial, Jalali dates, half-spaces, search, dropdown arrows |

Every rule names the problem and the fix. Most also say how to check it and when to leave it alone. For example:

> **C5** Badge on every row. Mark the exception only. If more than a third of rows have it, it is not an exception.

- [All general rules](skills/zolal-persian-rtl/references/rules.md)
- [Persian and RTL rules](skills/zolal-persian-rtl/references/rtl-fa.md)

## How it works

1. Looks at the screen on desktop and mobile, including empty and error states
2. Lists problems by rule code
3. Deletes first, then fixes words, hierarchy, layout, color and behavior
4. Checks again and reports what changed, what stayed on purpose and what needs your decision

## What it leaves alone

- Choices made by you or your brand
- Features, links and fields
- Form labels, `alt` text and focus rings
- Claims with no known source. It lists them for you instead of deleting them

## Scanner

`scan.py` points to likely spots in code. It only reads files and needs nothing but Python 3.

```bash
python3 skills/zolal-persian-rtl/scripts/scan.py src/
```

Each result is a lead, not a verdict. Check it on the screen.

## Limits

- There are no automated evals yet
- A skill advises the agent and guarantees nothing, so review the result
- The scanner reads text patterns and cannot see layout problems

## Credits

Many of the rule topics come from [gokhan](https://x.com/gkurttech)'s video series "How to unslop your UI", parts [1](https://x.com/gkurttech/status/2136014514784989589), [2](https://x.com/gkurttech/status/2136422260567314558), [3](https://x.com/gkurttech/status/2137095387035128179), [4](https://x.com/gkurttech/status/2137453999968153607) and [5](https://x.com/gkurttech/status/2137800281685471526). [una/unslop-ui](https://github.com/una/unslop-ui) and [heydamir/unslop](https://github.com/heydamir/unslop) also gave ideas. Version 1.2.0 took more from heydamir/unslop (icons, table cells), [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (letter variants in search), [gwevans/skills](https://github.com/gwevans/skills) (delete links, table wrapping) and [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything) (report evidence). The wording, the checks and the scanner were written for Zolal.

## Contributing and license

[Contributing](CONTRIBUTING.md), [changelog](CHANGELOG.md), [MIT license](LICENSE)

---

<a id="persian"></a>

<div dir="rtl">

## زلال، Skill فارسی و راست‌چین (RTL)

یه Skill برای UIهای فارسی و RTL. ظاهر «کار AI» رو پاک می‌کنه، بعد فارسیش رو درست می‌کنه: جهت صفحه، رقم، تومان و ریال، تاریخ شمسی، فیلدی که رقم فارسی قبول نمی‌کنه، جست‌وجویی که «ي» و «ی» رو یکی نمی‌بینه، نیم‌فاصله و هکسره.

برای UI انگلیسی هم کار می‌کنه، تو Claude Code و بقیهٔ ایجنت‌های کدنویس.

### نصب

**به‌صورت پلاگین تو Claude Code:**

</div>

```
/plugin marketplace add ahmadabba30/zolal
/plugin install zolal@zolal-marketplace
```

<div dir="rtl">

**بقیهٔ ایجنت‌ها:**

</div>

```bash
npx skills add ahmadabba30/zolal
```

<div dir="rtl">

**دستی:** پوشهٔ <code dir="ltr">skills/zolal-persian-rtl</code> رو بنداز تو <code dir="ltr">.claude/skills/</code> پروژه‌ت.

### چی بهش بگم؟

- «این صفحه رو زلال کن»
- «فقط چکش کن، به چیزی دست نزن»
- «این داشبورد رو بساز، آخرش هم با زلال چک کن»
- «فقط متنا رو درست کن»

اگه پلاگینش رو نصب کردی، با <code dir="ltr">/zolal:zolal-persian-rtl</code> هم مستقیم صداش می‌زنی.

### توش چیه؟

۸۰ قاعده تو شش گروه که ۱۸ تاش مخصوص فارسی و RTLه:

| کد | گروه | نمونه |
|---|---|---|
| C | شلوغی | گرادیان، ایموجی، Badge روی همه‌چی، خط رنگی کنار کارت |
| W | متن | شعار، «اوپس»، دکمهٔ «تأیید»، آمار الکی |
| L | چیدمان | کادر تو کادر، لبه‌های کج، اسکرول تو اسکرول |
| I | هویت | رنگ و فونتی که کسی انتخابش نکرده |
| B | رفتار | Loading، فرم، فیلتری که با Refresh می‌پره |
| P | فارسی و RTL | جهت، رقم، تومان و ریال، تاریخ شمسی، نیم‌فاصله، هکسره، جست‌وجو، فلش دراپ‌داون |

هر قاعده می‌گه مشکل چیه، چطور درستش کنی و بیشترشون می‌گن چطور چکش کنی و کجا دست نزنی. مثلاً:

> قاعدهٔ **C5**: همهٔ ردیف‌ها Badge دارن. فقط استثنا رو علامت بزن. اگه بیشتر از یک‌سوم ردیف‌ها دارنش، دیگه استثنا نیست.

- [همهٔ قاعده‌ها](skills/zolal-persian-rtl/references/rules.md)
- [قاعده‌های فارسی و RTL](skills/zolal-persian-rtl/references/rtl-fa.md)

### چطور کار می‌کنه؟

1. صفحه رو تو موبایل و دسکتاپ نگاه می‌کنه، با حالت خالی و خطا
2. ایرادها رو با کد قاعده فهرست می‌کنه
3. اول حذف می‌کنه، بعد متن، سلسله‌مراتب، چیدمان، رنگ و رفتار
4. دوباره چک می‌کنه و گزارش می‌ده: چی عوض شد، چی عمداً موند، چی رو تو باید تصمیم بگیری

### به چی دست نمی‌زنه؟

- چیزی که خودت یا برندت انتخاب کرده
- قابلیت‌ها، لینک‌ها و فیلدها
- برچسب فرم، متن `alt` و حلقهٔ Focus
- آماری که منبعش معلوم نیست. حذفش نمی‌کنه، ازت می‌پرسه

### اسکنر

جاهای مشکوک کد رو نشون می‌ده. فقط می‌خونه، چیزی رو عوض نمی‌کنه و جز Python 3 چیزی لازم نداره:

</div>

```bash
python3 skills/zolal-persian-rtl/scripts/scan.py src/
```

<div dir="rtl">

هر نتیجه یه سرنخه، نه حکم. خودت هم صفحه رو ببین.

### محدودیت‌ها

- هنوز مجموعهٔ تست خودکار نداره
- اسکیل برای ایجنت حکم توصیه رو داره، تضمین نیست. خروجی رو خودت هم نگاه کن
- اسکنر فقط الگوهای متنی رو می‌بینه و ایرادهای چیدمان رو نمی‌فهمه

### منبع

خیلی از موضوع قاعده‌ها از سری ویدیویی «How to unslop your UI» کار [gokhan](https://x.com/gkurttech) میاد. از [una/unslop-ui](https://github.com/una/unslop-ui) و [heydamir/unslop](https://github.com/heydamir/unslop) هم ایده گرفتم. تو نسخهٔ ۱٫۲ از چند جای دیگه هم ایده اومد: آیکون و سلول جدول از heydamir/unslop، حروف عربی تو جست‌وجو از [pbakaus/impeccable](https://github.com/pbakaus/impeccable)، لینک حذف و شکستن متن جدول از [gwevans/skills](https://github.com/gwevans/skills) و مدرک گزارش از [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything). متن‌ها، روش‌های چک و اسکنر برای زلال نوشته شدن.

### مشارکت و لایسنس

[راهنمای مشارکت](CONTRIBUTING.md)، [تغییرات](CHANGELOG.md)، لایسنس [MIT](LICENSE)

</div>
