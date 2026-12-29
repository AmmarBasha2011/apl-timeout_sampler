Last updated: 2026-12-07

# مكتبة timeout_sampler للغة APL

مكتبة timeout_sampler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `timeout_sampler`.

## التثبيت

```
عمار مكتبة تحميل timeout_sampler
```

أو من داخل مشروعك:

```apl
استورد timeout_sampler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `timeout_sampler`، فلازم تكون متسطبة:

```
pip install timeout-sampler
```

## الكلمات اللي بتضيفها

**5 عنصراً عربياً** (الدوال: 5، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مهلة_سامبلير_إعادة_محاولة` | `timeout_sampler.retry` | دالة |
| `مهلة_سامبلير_مهلة_سامبلير` | `timeout_sampler.TimeoutSampler` | دالة |
| `مهلة_سامبلير_مهلة_منتهي_خطأ` | `timeout_sampler.TimeoutExpiredError` | دالة |
| `مهلة_سامبلير_مهلة_واتش` | `timeout_sampler.TimeoutWatch` | دالة |
| `مهلة_سامبلير_مهلة_واتش_ريمينينج_وقت` | `timeout_sampler.TimeoutWatch.remaining_time` | دالة |
