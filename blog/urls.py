"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Product import views
from django.conf import settings
from users.views import register_view, login_view, logout_view

user_patterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'), 
]

urlpatterns = (
    user_patterns +
 [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('Products/', views.product_list, name='product_list'),
    path('Products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('Product_create/', views.product_create, name='product_create'),
    path('Products/<int:product_id>/update/', views.product_update, name='product_update'),
    path('Products/<int:product_id>/delete/', views.product_delete, name='product_delete'),
]
)