from django.contrib.gis import admin

from .models import Category, City, Place

# Register your models here.
admin.site.register(Category)
class CustomGeoAdmin(admin.GISModelAdmin):
    gis_widget_kwargs ={  # noqa: RUF012
        'attrs':{
            'default_zoom':4,
            'default_lat':34.2022718,  
            'default_lon':51.623985,
            'zoom_control':True,
            
        }
    }
    
@admin.register(City)
class CityAdmin(CustomGeoAdmin):
    pass

@admin.register(Place)
class PlaceAdmin(CustomGeoAdmin):
    pass