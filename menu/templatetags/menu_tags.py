from django import template
from menu.models import Category, Tag

register = template.Library()


# Simple tag - возвращает список категорий
@register.simple_tag(name='get_categories')
def get_categories():
    """Возвращает все категории"""
    return Category.objects.all()


# Simple tag - возвращает список тегов
@register.simple_tag(name='get_tags')
def get_tags():
    """Возвращает все теги"""
    return Tag.objects.all()


# Inclusion tag - возвращает HTML с категориями
@register.inclusion_tag('menu/includes/categories_list.html')
def show_categories(cat_selected=None):
    """Показывает список категорий с подсветкой выбранной"""
    categories = Category.objects.all()
    return {'categories': categories, 'cat_selected': cat_selected}


# Inclusion tag - возвращает HTML с тегами
@register.inclusion_tag('menu/includes/tags_list.html')
def show_tags():
    """Показывает список тегов"""
    tags = Tag.objects.all()
    return {'tags': tags}