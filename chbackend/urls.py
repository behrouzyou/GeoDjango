from django.urls import path
from . import views

app_name = 'chbackend'
urlpatterns = [
    path('categories/', views.CategoryList.as_view(),name='category-list'),
    path('categories/<int:pk>/', views.CategoryDetail.as_view(),name='category-detail'),
    path('places/', views.PlaceList.as_view(),name = 'place-list'),
    path('places/<int:pk>/', views.PlaceDetail.as_view(),name = 'place-detail'),
    path('cities/', views.CityList.as_view(),name = 'city-list'),
    

]
    
