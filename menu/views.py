from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import MenuItem, Category, Tag
from .forms import AddMenuItemForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .services.ai_service import AIService

main_menu = [
    {'title': 'Главная', 'url_name': 'index'},
    {'title': 'Меню', 'url_name': 'menu'},
    {'title': 'О нас', 'url_name': 'about'},
    {'title': 'Контакты', 'url_name': 'contact'},
]

def index(request):
    items = MenuItem.objects.filter(status=MenuItem.Status.PUBLISHED).order_by('-created_at')[:4]
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': 'Eatland',
        'menu': main_menu,
        'items': items,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/index.html', data)

def menu_list(request):
    items = MenuItem.objects.filter(status=MenuItem.Status.PUBLISHED)
    
    # Поиск
    query = request.GET.get('q')
    if query:
        items = items.filter(name__icontains=query)
    
    # Пагинация
    paginator = Paginator(items, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': 'Наше меню',
        'menu': main_menu,
        'items': page_obj,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/menu.html', data)

def menu_item_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id, status=MenuItem.Status.PUBLISHED)
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': item.name,
        'menu': main_menu,
        'item': item,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/item_detail.html', data)

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    items = MenuItem.objects.filter(status=MenuItem.Status.PUBLISHED, cat=category)
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': f'Категория: {category.name}',
        'menu': main_menu,
        'items': items,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/menu.html', data)

def show_tag(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    items = tag.menuitem_set.filter(status=MenuItem.Status.PUBLISHED)
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': f'Тег: {tag.name}',
        'menu': main_menu,
        'items': items,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/menu.html', data)

def add_menu_item(request):
    """Страница добавления нового блюда"""
    
    if request.method == 'POST':
        form = AddMenuItemForm(request.POST, request.FILES)
        if form.is_valid():
            cd = form.cleaned_data
            
            # Create slug from name if not provided
            from django.utils.text import slugify
            slug = cd['slug']
            if not slug:
                slug = slugify(cd['name'])
            
            # Ensure unique slug
            original_slug = slug
            counter = 1
            while MenuItem.objects.filter(slug=slug).exists():
                slug = f"{original_slug}-{counter}"
                counter += 1
            
            item = MenuItem.objects.create(
                name=cd['name'],
                slug=slug,
                description=cd['description'],
                price=cd['price'],
                category=cd['category'],
                image_emoji=cd['image_emoji'] or '🍔',
                status=MenuItem.Status.PUBLISHED if cd.get('is_published') else MenuItem.Status.DRAFT,
                cat=cd['cat'],
                photo=cd.get('photo'),
            )
            
            if cd['tags']:
                item.tags.set(cd['tags'])
            
            return redirect('menu_item', item_id=item.id)
    else:
        form = AddMenuItemForm()
    
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': 'Добавление блюда',
        'menu': main_menu,
        'form': form,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/add_menu_item.html', data)

def about(request):
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': 'О нас',
        'menu': main_menu,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/about.html', data)

def contact(request):
    categories = Category.objects.all()
    tags = Tag.objects.all()
    
    data = {
        'title': 'Контакты',
        'menu': main_menu,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'menu/contact.html', data)

@csrf_exempt
def ai_chat(request):
    """API endpoint для чата с AI ассистентом"""
    if request.method != 'POST':
        return JsonResponse({'error': 'Метод не поддерживается'}, status=405)
    
    try:
        import json
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({'error': 'Сообщение не может быть пустым'}, status=400)
        
        # Локальный AI (без API)
        from menu.services.local_ai import LocalAI
        ai = LocalAI()
        answer = ai.ask(user_message)
        
        return JsonResponse({'answer': answer})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)