from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'),
    path('current_time/', views.time_view, name='time'),
    path('workdir/', views.workdir_view, name='workdir'),
]
