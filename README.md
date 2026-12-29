Last updated: 2026-12-10

# مكتبة justext للغة APL

مكتبة justext للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `justext`.

## التثبيت

```
عمار مكتبة تحميل justext
```

أو من داخل مشروعك:

```apl
استورد justext
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `justext`، فلازم تكون متسطبة:

```
pip install jusText
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 28، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوستيكست_باراجراف_باراجراف` | `justext.paragraph.Paragraph` | دالة |
| `جوستيكست_باراجراف_باراجراف_ألحق_نص` | `justext.paragraph.Paragraph.append_text` | دالة |
| `جوستيكست_باراجراف_باراجراف_ستوبوردس_دينسيتي` | `justext.paragraph.Paragraph.stopwords_density` | دالة |
| `جوستيكست_باراجراف_باراجراف_ستوبوردس_عدد` | `justext.paragraph.Paragraph.stopwords_count` | دالة |
| `جوستيكست_باراجراف_باراجراف_لينكس_دينسيتي` | `justext.paragraph.Paragraph.links_density` | دالة |
| `جوستيكست_باراجراف_باراجراف_يحتوي_نص` | `justext.paragraph.Paragraph.contains_text` | دالة |
| `جوستيكست_كور_باراجراف_ماكير` | `justext.core.ParagraphMaker` | دالة |
| `جوستيكست_كور_باراجراف_ماكير_بدء_يليمينت_NS` | `justext.core.ParagraphMaker.startElementNS` | دالة |
| `جوستيكست_كور_باراجراف_ماكير_تشاراكتيرس` | `justext.core.ParagraphMaker.characters` | دالة |
| `جوستيكست_كور_باراجراف_ماكير_ماك_باراجرافس` | `justext.core.ParagraphMaker.make_paragraphs` | دالة |
| `جوستيكست_كور_باراجراف_ماكير_نهاية_دوكومينت` | `justext.core.ParagraphMaker.endDocument` | دالة |
| `جوستيكست_كور_باراجراف_ماكير_نهاية_يليمينت_NS` | `justext.core.ParagraphMaker.endElementNS` | دالة |
| `جوستيكست_كور_بريبروسيسور` | `justext.core.preprocessor` | دالة |
| `جوستيكست_كور_جوستيكست` | `justext.core.justext` | دالة |
| `جوستيكست_كور_جوستيكست_خطأ` | `justext.core.JustextError` | دالة |
| `جوستيكست_كور_جوستيكست_ديكود_خطأ` | `justext.core.JustextDecodeError` | دالة |
| `جوستيكست_كور_جوستيكست_ينفاليد_خيارات` | `justext.core.JustextInvalidOptions` | دالة |
| `جوستيكست_كور_ديكود_هتمل` | `justext.core.decode_html` | دالة |
| `جوستيكست_كور_ريفيس_باراجراف_كلاسيفيكاتيون` | `justext.core.revise_paragraph_classification` | دالة |
| `جوستيكست_كور_كلاسيفي_باراجرافس` | `justext.core.classify_paragraphs` | دالة |
| `جوستيكست_كور_مسار_معلومات` | `justext.core.PathInfo` | دالة |
| `جوستيكست_كور_مسار_معلومات_ألحق` | `justext.core.PathInfo.append` | دالة |
| `جوستيكست_كور_مسار_معلومات_اسحب` | `justext.core.PathInfo.pop` | دالة |
| `جوستيكست_كور_هتمل_إلى_دوم` | `justext.core.html_to_dom` | دالة |
| `جوستيكست_وتيلس_جلب_ستوبليست` | `justext.utils.get_stoplist` | دالة |
| `جوستيكست_وتيلس_جلب_ستوبليستس` | `justext.utils.get_stoplists` | دالة |
| `جوستيكست_وتيلس_نورماليز_وهيتيسباك` | `justext.utils.normalize_whitespace` | دالة |
| `جوستيكست_وتيلس_هل_بلانك` | `justext.utils.is_blank` | دالة |
| `جوستيكست_كور_MAX_LINK_دينسيتي_افتراضي` | `justext.core.MAX_LINK_DENSITY_DEFAULT` | ثابت |
| `جوستيكست_كور_MAX_هيدينج_ديستانك_افتراضي` | `justext.core.MAX_HEADING_DISTANCE_DEFAULT` | ثابت |
| `جوستيكست_كور_NO_هيدينجس_افتراضي` | `justext.core.NO_HEADINGS_DEFAULT` | ثابت |
| `جوستيكست_كور_افتراضي_ENC_يرورس` | `justext.core.DEFAULT_ENC_ERRORS` | ثابت |
| `جوستيكست_كور_افتراضي_ينكودينج` | `justext.core.DEFAULT_ENCODING` | ثابت |
| `جوستيكست_كور_ستوبوردس_HIGH_افتراضي` | `justext.core.STOPWORDS_HIGH_DEFAULT` | ثابت |
| `جوستيكست_كور_ستوبوردس_LOW_افتراضي` | `justext.core.STOPWORDS_LOW_DEFAULT` | ثابت |
| `جوستيكست_كور_طول_HIGH_افتراضي` | `justext.core.LENGTH_HIGH_DEFAULT` | ثابت |
| `جوستيكست_كور_طول_LOW_افتراضي` | `justext.core.LENGTH_LOW_DEFAULT` | ثابت |
