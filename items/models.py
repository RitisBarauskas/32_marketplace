from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Tag(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    color = models.CharField(max_length=200, verbose_name='Цвет')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    description = models.CharField(max_length=200, verbose_name='Описание')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Manufacture(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')

    class Meta:
        verbose_name = 'Предприятие'
        verbose_name_plural = 'Предприятия'

    def __str__(self):
        return self.name


class Item(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    description = models.CharField(max_length=200, verbose_name='Описание')
    tags = models.ManyToManyField(Tag, related_name='items', verbose_name='Теги')
    category = models.ForeignKey(
        Category,
        related_name='items',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name='Категория',
    )
    price = models.PositiveIntegerField(verbose_name='Цена')
    details = models.TextField(verbose_name='Детали')
    manufacture = models.ForeignKey(
        Manufacture,
        related_name='items',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name='Производитель',
    )
    creator = models.ForeignKey(
        User,
        related_name='items',
        on_delete=models.CASCADE,
        verbose_name='Продавец',
    )

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return f'{self.name} - {self.price}'
