from django.urls import path
from .import views

app_name = 'goods'

urlpatterns = [
    path('',views.index,name='index'),
    path('cart/',views.cart,name='cart'),
    path('catalog/',views.catalog,name='catalog'),
    path('category/<int:pk>/',views.category_filter,name='category_filter'),
    
    
    
]