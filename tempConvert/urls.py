
from django.contrib import admin
from django.urls import path

from tempConvert import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('converter/', views.convert_temp, name='convert_temp')
]
