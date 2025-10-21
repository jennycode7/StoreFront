from django.urls import path
from . import views


urlpatterns = [
    path('', views.user_location_view, name='index'),
    path('all_products/', views.user_and_sellers_view, name='sellers'),
    path('nearby_products', views.sellers_within_distance, name='product'),
    path('products/<slug:slug>', views.specific_product, name='specs'),
]