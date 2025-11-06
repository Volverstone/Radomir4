from django.contrib import admin
from django.urls import path
from books import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', views.about),         # о себе
    path('time/', views.current_time()),      # текущее время
    path('quote/', views.random_quote),  # фразы писателей
]

