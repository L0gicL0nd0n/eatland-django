from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class PublishedManager(models.Manager):
    """Кастомный менеджер для получения только опубликованных блюд"""
    def get_queryset(self):
        return super().get_queryset().filter(status=MenuItem.Status.PUBLISHED)


class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name="Название")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('category', kwargs={'cat_slug': self.slug})
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Tag(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name="Название")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('tag', kwargs={'tag_slug': self.slug})
    
    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"


class NutritionInfo(models.Model):
    calories = models.IntegerField(default=0, verbose_name="Калории (ккал)")
    protein = models.DecimalField(max_digits=5, decimal_places=1, default=0, verbose_name="Белки (г)")
    fat = models.DecimalField(max_digits=5, decimal_places=1, default=0, verbose_name="Жиры (г)")
    carbs = models.DecimalField(max_digits=5, decimal_places=1, default=0, verbose_name="Углеводы (г)")
    
    def __str__(self):
        return f"{self.calories} ккал"
    
    class Meta:
        verbose_name = "Пищевая ценность"
        verbose_name_plural = "Пищевая ценность"


class MenuItem(models.Model):
    
    class Status(models.IntegerChoices):
        DRAFT = 0, 'Черновик'
        PUBLISHED = 1, 'Опубликовано'
    
    CATEGORY_CHOICES = [
        ('burgers', 'Бургеры'),
        ('pizza', 'Пицца'),
        ('donuts', 'Пончики'),
        ('salads', 'Салаты'),
        ('drinks', 'Напитки'),
        ('desserts', 'Десерты'),
        ('breakfast', '🍳 Завтраки'),
    ]
    
    name = models.CharField(max_length=100, verbose_name="Название")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL", blank=True)
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Цена")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name="Категория")
    image_emoji = models.CharField(max_length=10, default='🍔', verbose_name="Эмодзи")
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True, verbose_name="Фото блюда")
    status = models.IntegerField(choices=Status.choices, default=Status.PUBLISHED, verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создано")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлено")
    
    cat = models.ForeignKey(Category, on_delete=models.PROTECT, null=True, blank=True, verbose_name="Категория (FK)")
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="Теги")
    nutrition = models.OneToOneField(NutritionInfo, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Пищевая ценность")
    
    objects = models.Manager()
    published = PublishedManager()
    
    class Meta:
        verbose_name = "Блюдо"
        verbose_name_plural = "Блюда"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('menu_item_detail', kwargs={'item_id': self.id})
    
    def save(self, *args, **kwargs):
        if not self.slug or self.slug == '':
            self.slug = slugify(self.name)
            counter = 1
            while MenuItem.objects.filter(slug=self.slug).exists():
                self.slug = f"{slugify(self.name)}-{counter}"
                counter += 1
        super().save(*args, **kwargs)