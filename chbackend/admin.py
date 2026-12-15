from django.contrib.gis import admin

from .models import Category, City, Place

# Register your models here.
admin.site.register(Category)
class CustomGeoAdmin(admin.GISModelAdmin):
    gis_widget_kwargs ={  # noqa: RUF012
        'attrs':{
            'default_zoom':10,
            'default_lat':40.7128,  
            'default_lon':-74.006,
            'zoom_control':True,
            
        }
    }
    
@admin.register(City)
class CityAdmin(CustomGeoAdmin):
    pass

@admin.register(Place)
class PlaceAdmin(CustomGeoAdmin):
    pass