from . import views
from django.urls import path

urlpatterns = [
    path("products/", views.productList, name="products"),
    path("products/info", views.product_info, name="products"),
    path('products/<int:pk>/', views.productDetail),
    path("orders/", views.orderList, name="orders"),
    
]
