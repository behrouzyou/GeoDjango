from django.contrib.gis.db.models.functions import Distance
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from rest_framework import generics

from .models import *
from .serializers import *


# Create your views here.
class CategoryList(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    
    
class CategoryDetail(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class PlaceList(generics.ListAPIView):
    queryset = Place.objects.all()
    serializer_class = PlaceSerializer

class PlaceDetail(generics.RetrieveAPIView):
    queryset = Place.objects.all()
    serializer_class = PlaceSerializer

class CityList(generics.ListAPIView):
    serializer_class = CitySerializer
    
    def get_queryset(self):
        placeID=self.request.query_params.get('placeID')
        if placeID is None:
            raise Http404
        selectedPlaceGeom = get_object_or_404(Place, pk=placeID).point_geom
        nearestCities = City.objects.annotate(
            distance=Distance('point_geom', selectedPlaceGeom)).order_by('distance')[:3]

        return nearestCities