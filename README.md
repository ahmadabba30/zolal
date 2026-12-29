<div dir="rtl">

# زلال

یه Skill برای Claude Code و بقیهٔ ایجنت‌های کدنویس که نمی‌ذاره UIت شبیه کار AI بشه. فارسی و RTL هم حالیشه.

[English](#english)

![صفحه‌ای که قدم‌به‌قدم تمیز می‌شه](assets/demo.gif)

## نصب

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

**دستی:** پوشهٔ <code dir="ltr">skills/zolal</code> رو بنداز تو <code dir="ltr">.claude/skills/</code> پروژه‌ت.

## چی بهش بگم؟

- «این صفحه رو زلال کن»
- «فقط چکش کن، به چیزی دست نزن»
- «این داشبورد رو بساز، آخرش هم با زلال چک کن»
- «فقط متنا رو درست کن»

اگه پلاگینش رو نصب کردی، با <code dir="ltr">/zolal:zolal</code> هم مستقیم صداش می‌زنی.

## قبل و بعد

![یک صفحه، بعد و قبل از زلال](assets/before-after.png)

## توش چیه؟

۷۱ قاعده تو شش گروه:

| کد | گروه | نمونه |
|---|---|---|
| C | شلوغی | گرادیان، ایموجی، Badge روی همه‌چی، خط رنگی کنار کارت |
| W | متن | شعار، «اوپس»، دکمهٔ «تأیید»، آمار الکی |
| L | چیدمان | کادر تو کادر، لبه‌های کج، اسکرول تو اسکرول |
| I | هویت | رنگ و فونتی که کسی انتخابش نکرده |
| B | رفتار | Loading، فرم، فیلتری که با Refresh می‌پره |
| P | فارسی و RTL | جهت، رقم، تومان و ریال، تاریخ شمسی، نیم‌فاصله، هکسره |

هر قاعده می‌گه مشکل چیه، چطور درستش کنی و بیشترشون می‌گن چطور چکش کنی و کجا دست نزنی. مثلاً:

> قاعدهٔ **C5**: همهٔ ردیف‌ها Badge دارن. فقط استثنا رو علامت بزن. اگه بیشتر از یک‌سوم ردیف‌ها دارنش، دیگه استثنا نیست.

- [همهٔ قاعده‌ها](skills/zolal/references/rules.md)
- [قاعده‌های فارسی و RTL](skills/zolal/references/rtl-fa.md)

## چطور کار می‌کنه؟

1. صفحه رو تو موبایل و دسکتاپ نگاه می‌کنه، با حالت خالی و خطا
2. ایرادها رو با کد قاعده فهرست می‌کنه
3. اول حذف می‌کنه، بعد متن، سلسله‌مراتب، چیدمان، رنگ و رفتار
4. دوباره چک می‌کنه و گزارش می‌ده: چی عوض شد، چی عمداً موند، چی رو تو باید تصمیم بگیری

## به چی دست نمی‌زنه؟

- چیزی که خودت یا برندت انتخاب کرده
- قابلیت‌ها، لینک‌ها و فیلدها
- برچسب فرم، متن `alt` و حلقهٔ Focus
- آماری که منبعش معلوم نیست. حذفش نمی‌کنه، ازت می‌پرسه

## اسکنر

جاهای مشکوک کد رو نشون می‌ده. فقط می‌خونه، چیزی رو عوض نمی‌کنه و جز Python 3 چیزی لازم نداره:

</div>

```bash
python3 skills/zolal/scripts/scan.py src/
```

<div dir="rtl">

هر نتیجه یه سرنخه، نه حکم. خودت هم صفحه رو ببین.

## محدودیت‌ها

- نسخهٔ اوله و هنوز مجموعهٔ تست خودکار نداره
- اسکیل برای ایجنت حکم توصیه رو داره، تضمین نیست. خروجی رو خودت هم نگاه کن
- اسکنر فقط الگوهای متنی رو می‌بینه و ایرادهای چیدمان رو نمی‌فهمه

## مشارکت و لایسنس

[راهنمای مشارکت](CONTRIBUTING.md)، [تغییرات](CHANGELOG.md)، لایسنس [MIT](LICENSE)

</div>

---

## English

Zolal ("clear" in Persian) is a skill for coding agents that removes the AI-generated look from interfaces and keeps it out. It has 71 rules in six groups, 15 of them for Persian and RTL.

**Install in Claude Code**

```
/plugin marketplace add ahmadabba30/zolal
/plugin install zolal@zolal-marketplace
```

**Other agents**

```bash
npx skills add ahmadabba30/zolal
```

**Use it**

- "Clean this screen with zolal"
- "Audit only, do not edit"
- "Fix only the copy"

It looks at the screen, lists problems by rule code, deletes before it restyles, then checks again and reports. It leaves alone brand choices, features, links, form labels, alt text and focus styles. Claims with no known source are listed for you, not deleted.

`scan.py` finds likely spots in code. It only reads files and needs nothing but Python 3.

**Limits:** this is a first release with no automated evals yet. A skill advises the agent and guarantees nothing, so review the result.

MIT licensed. See [CONTRIBUTING.md](CONTRIBUTING.md).
