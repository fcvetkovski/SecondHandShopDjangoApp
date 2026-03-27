from django.urls import path
from . import views

app_name = 'products'
urlpatterns = [
    path('products/', views.products_list, name='list'),
    path('new-product/', views.product_new, name='new-product'),
    path('<slug:slug>', views.product_page, name='page'),
    path('women-products/', views.women_products, name='women-products'),
    path('men-products/', views.men_products, name='men-products'),
    path('children-products/', views.children_products, name='children-products'),
    path('women-clothing/', views.women_clothing, name='women-clothing'),
    path('women-shoes/', views.women_shoes, name='women-shoes'),
    path('women-accessories/', views.women_accessories, name='women-accessories'),
    path('men-clothing/', views.men_clothing, name='men-clothing'),
    path('men-shoes/', views.men_shoes, name='men-shoes'),
    path('men-accessories/', views.men_accessories, name='men-accessories'),
    path('children-clothing/', views.children_clothing, name='children-clothing'),
    path('children-shoes/', views.children_shoes, name='children-shoes'),
    path('children-accessories/', views.children_accessories, name='children-accessories'),

]
