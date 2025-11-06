from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)                # Название книги
    author = models.CharField(max_length=100)               # Автор
    description = models.TextField(blank=True, null=True)   # Описание
    genre = models.CharField(max_length=50)                 # Жанр
    year_published = models.IntegerField()                  # Год издания
    pages = models.IntegerField()                           # Кол-во страниц
    price = models.DecimalField(max_digits=6, decimal_places=2)  # Цена
    isbn = models.CharField(max_length=20, unique=True)     # ISBN код
    created_at = models.DateTimeField(auto_now_add=True)    # Когда добавлена
    updated_at = models.DateTimeField(auto_now=True)        # Когда изменена
    available = models.BooleanField(default=True)           # Есть ли в наличии

    def __str__(self):
        return f"{self.title} ({self.author})"
