"""
URL configuration for SR project.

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
from SRapp import views 
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.landingpage),
    path('about', views.next),
    path('hello', views.about),
    path('forth', views.forth),
    path('index', views.landingpage),
    path('register', views.user_registration),
    path('User_login', views.user_login),
    path('home', views.home),
    path('logout', views.user_logout),
    path('registration', views.register),
    path('file_upload', views.file_upload),
    path('show_data', views.show_data),
    path('search_data', views.search_data),
    path('update/<int:id>', views.edit_data),
    path('delete/<int:id>', views.delete_data),
    path('header', views.header),
    path('footer', views.footer),
    path('slider', views.slider),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
    



