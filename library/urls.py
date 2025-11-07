from django.contrib import admin
from django.urls import path
from books import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # вьюшки 1 дз:
    path('about/', views.about, name='about'),
    path('time/', views.current_time),
    path('quote/', views.random_quote),

    # вьюшки 2 дз:
    path('books/', views.book_list, name='book_list'),
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),
]
