from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu_list, name='menu'),
    path('menu/<int:item_id>/', views.menu_item_detail, name='menu_item'),
    path('category/<slug:cat_slug>/', views.show_category, name='category'),
    path('tag/<slug:tag_slug>/', views.show_tag, name='tag'),
    path('add/', views.add_menu_item, name='add_menu_item'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('ai-chat/', views.ai_chat, name='ai_chat'),
]