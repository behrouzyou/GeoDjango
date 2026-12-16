# GeoDjango

پروژه‌ای برای نمایش مکان‌ها روی نقشه و پیدا کردن نزدیک‌ترین شهرها به یک مکان، با استفاده از Django، GeoDjango، Django REST Framework و Leaflet.

## قابلیت‌ها

- ثبت دسته‌بندی‌ها، مکان‌ها و شهرها
- نگهداری موقعیت مکانی مکان‌ها با `PointField`
- ارائهٔ فهرست و جزئیات دسته‌بندی‌ها و مکان‌ها از طریق API
- پیدا کردن سه شهر نزدیک به یک مکان بر اساس فاصلهٔ مکانی
- نمایش نقشه در رابط کاربری با Leaflet
- پشتیبانی از تصویر برای مکان‌ها

## فناوری‌ها

- Python و Django
- GeoDjango و PostgreSQL/PostGIS
- Django REST Framework و `djangorestframework-gis`
- Leaflet برای نمایش نقشه

فهرست کامل وابستگی‌ها در فایل [`requirements.txt`](requirements.txt) قرار دارد.

## ساختار پروژه
```text
GeoDjango/
├── A/                # تنظیمات و پیکربندی اصلی Django
├── chbackend/        # مدل‌ها و APIهای مرتبط با مکان‌ها
├── chfrontend/       # بخش رابط کاربری پروژه
├── templates/        # قالب‌ها
├── static/           # فایل‌های ایستا
├── media/            # تصاویر آپلودشده
├── env.example       # نمونهٔ متغیرهای محیطی
├── requirements.txt
└── manage.py
راه‌اندازی محلی
پیش‌نیازها
Python سازگار با وابستگی‌های requirements.txt
PostgreSQL به‌همراه افزونهٔ PostGIS
کتابخانه‌های سیستمی موردنیاز GeoDjango، از جمله GDAL، GEOS و PROJ
وابستگی‌های مکانی، به‌ویژه GDAL، ممکن است بسته به سیستم‌عامل به نصب و تنظیم جداگانه نیاز داشته باشند.

نصب
bash
git clone https://github.com/behrouzyou/GeoDjango.git
cd GeoDjango
python -m venv .venv
محیط مجازی را فعال کنید:

bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
سپس وابستگی‌ها را نصب کنید:

bash
pip install -r requirements.txt
پایگاه داده و تنظیمات
یک پایگاه دادهٔ PostgreSQL بسازید و افزونهٔ PostGIS را روی آن فعال کنید:

sql
CREATE DATABASE gdal;
\c gdal
CREATE EXTENSION postgis;
فایل env.example را به .env کپی کنید و مقادیر آن را متناسب با محیط خود تنظیم کنید. همچنین تنظیمات پایگاه داده در A/settings.py را بررسی کنید تا به PostgreSQL/PostGIS محلی شما متصل شود.

سپس migrationها را اجرا و سرور را راه‌اندازی کنید:

bash
python manage.py migrate
python manage.py runserver
برنامه به‌صورت پیش‌فرض در http://127.0.0.1:8000/ در دسترس خواهد بود.

مدل‌های اصلی

مدل	کاربرد
Category	دسته‌بندی مکان‌ها
Place	اطلاعات مکان، تصویر، وضعیت فعال بودن و مختصات جغرافیایی
City	اطلاعات شهرها
API و جست‌وجوی مکانی
بخش backend، endpointهایی برای دریافت فهرست و جزئیات دسته‌بندی‌ها و مکان‌ها دارد. برای جست‌وجوی مکانی نیز با دریافت شناسهٔ مکان از پارامتر placeID، سه شهر نزدیک به مختصات آن مکان برگردانده می‌شود.

برای مسیر دقیق endpointها، فایل‌های urls.py پروژه را ببینید.

وضعیت پروژه
این مخزن یک پروژهٔ اولیه برای کار با GeoDjango و نمایش داده‌های مکانی با Leaflet است. `

