import json
from django.db import transaction
from django.contrib.gis.geos import Point
from chbackend.models import Category, Place

# خواندن و اصلاح فرمت لیست اگر کروشه نداشته باشد
with open('mock_data.json', 'r', encoding='utf-8') as f:
    text = f.read().strip()
    if not text.startswith('['):
        text = f"[{text}]"
    raw_data = json.loads(text)

with transaction.atomic():
    # ۱. ثبت دسته‌بندی‌ها
    cat_map = {}
    for item in raw_data:
        if item.get('model') == 'places.category':
            pk = item['pk']
            name = item['fields']['category_name']
            cat, _ = Category.objects.get_or_create(category_name=name)
            cat_map[pk] = cat

    # ۲. ثبت مکان‌ها
    
    for item in raw_data:
        if item.get('model') == 'places.place':
            fields = item['fields']
            coords = fields['point_geom']['coordinates']
            cat = cat_map.get(fields.get('category'))

            Place.objects.create(
                category=cat,
                place_name=fields['place_name'],
                description=fields.get('description', ''),
                active=fields.get('active', True),
                point_geom=Point(coords[0], coords[1], srid=4326)
            )
            


