from django.contrib import admin
from django.utils.html import mark_safe
from .models import MenuItem, Category, Tag, NutritionInfo


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    list_display_links = ('id', 'name')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    list_display_links = ('id', 'name')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(NutritionInfo)
class NutritionInfoAdmin(admin.ModelAdmin):
    list_display = ('id', 'calories', 'protein', 'fat', 'carbs')
    list_editable = ('calories', 'protein', 'fat', 'carbs')


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'image_emoji', 'admin_photo', 'name', 'price', 'category', 'status', 'created_at')
    list_display_links = ('id', 'name')
    list_editable = ('price', 'status')
    list_filter = ('category', 'status', 'tags', 'created_at', 'cat')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    list_per_page = 10
    filter_horizontal = ('tags',)
    readonly_fields = ('created_at', 'updated_at')
    prepopulated_fields = {'slug': ('name',)}

    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'slug', 'description', 'price', 'category', 'image_emoji', 'photo')
        }),
        ('Категория (FK)', {
            'fields': ('cat',),
        }),
        ('Пищевая ценность (One-to-One)', {
            'fields': ('nutrition',),
        }),
        ('Статус и даты', {
            'fields': ('status', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
        ('Связи', {
            'fields': ('tags',),
        }),
    )

    actions = ['make_published', 'make_unpublished']

    @admin.display(description="Эмодзи")
    def admin_emoji(self, obj):
        return obj.image_emoji

    @admin.display(description="Фото")
    def admin_photo(self, obj):
        if obj.photo:
            return mark_safe(f'<img src="{obj.photo.url}" width="50" height="50" style="border-radius: 8px; object-fit: cover;">')
        return obj.image_emoji or "—"

    @admin.display(description="Краткое описание")
    def brief_info(self, obj):
        if obj.description and len(obj.description) > 50:
            return obj.description[:50] + "..."
        return obj.description or "—"

    @admin.action(description="Опубликовать выбранные блюда")
    def make_published(self, request, queryset):
        count = queryset.update(status=MenuItem.Status.PUBLISHED)
        self.message_user(request, f"✅ Опубликовано {count} блюд(а).")

    @admin.action(description="Снять с публикации выбранные блюда")
    def make_unpublished(self, request, queryset):
        count = queryset.update(status=MenuItem.Status.DRAFT)
        self.message_user(request, f"⚠️ Снято с публикации {count} блюд(а).")