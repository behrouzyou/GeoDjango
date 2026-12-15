from rest_framework import serializers
from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import Category, Place, City

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['pk','category_name','created_at','updated_at']

class PlaceSerializer(GeoFeatureModelSerializer):
    # FIX: model field is `category` (singular), not `categories`
    category = serializers.SlugRelatedField(read_only=True, slug_field='category_name')
    class Meta:
        model = Place
        geo_field = 'point_geom'
        id_field = 'pk'
        fields = ['pk','category','place_name','description','created_at','updated_at','image','active','point_geom']

class CitySerializer(GeoFeatureModelSerializer):
    proximity = serializers.SerializerMethodField('get_proximity')

    def get_proximity(self, obj):
        if obj.distance:
            return obj.distance.km
        return False

    class Meta:
        model = City
        geo_field = 'point_geom'
        id_field = 'pk'
        fields = ['pk','city_name','point_geom','proximity' ]
