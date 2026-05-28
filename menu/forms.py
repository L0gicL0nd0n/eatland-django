from django import forms
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from .models import Category, Tag, MenuItem


@deconstructible
class RussianValidator:
    ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщьыъэюя0123456789- "
    code = 'russian'
    
    def __init__(self, message=None):
        self.message = message if message else "Должны быть только русские символы, цифры, дефис и пробел."
    
    def __call__(self, value):
        if not (set(value) <= set(self.ALLOWED_CHARS)):
            raise ValidationError(self.message, code=self.code)


class AddMenuItemForm(forms.Form):
    name = forms.CharField(
        max_length=100, 
        label="Название блюда",
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: Classic Burger'}),
        validators=[RussianValidator()],
        error_messages={
            'required': 'Пожалуйста, введите название блюда',
            'max_length': 'Название слишком длинное (максимум 100 символов)',
        }
    )
    slug = forms.SlugField(
        max_length=255, 
        label="URL (slug)",
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'classic-burger (оставьте пустым для автоматической генерации)'})
    )
    description = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 4, 'class': 'form-textarea', 'placeholder': 'Описание блюда...'}), 
        required=False, 
        label="Описание"
    )
    price = forms.DecimalField(
        max_digits=6, 
        decimal_places=2, 
        label="Цена",
        widget=forms.NumberInput(attrs={'class': 'form-input', 'step': '0.01'})
    )
    category = forms.ChoiceField(
        choices=[], 
        label="Категория",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    image_emoji = forms.CharField(
        max_length=10, 
        required=False, 
        label="Эмодзи", 
        initial='🍔',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': '🍔'})
    )
    photo = forms.ImageField(
        required=False, 
        label="Фото блюда", 
        widget=forms.FileInput(attrs={'class': 'form-file'})
    )
    is_published = forms.BooleanField(
        required=False, 
        initial=True, 
        label="Опубликовано",
        widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'})
    )
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(), 
        required=False, 
        label="Категория (FK)",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(), 
        required=False, 
        label="Теги",
        widget=forms.SelectMultiple(attrs={'class': 'form-select', 'size': 5})
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].choices = MenuItem.CATEGORY_CHOICES


class MenuItemModelForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name', 'slug', 'description', 'price', 'category', 'image_emoji', 'cat', 'tags']
        labels = {
            'name': 'Название блюда',
            'slug': 'URL (slug)',
            'description': 'Описание',
            'price': 'Цена',
            'category': 'Категория',
            'image_emoji': 'Эмодзи',
            'cat': 'Категория (FK)',
            'tags': 'Теги',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'slug': forms.TextInput(attrs={'class': 'form-input'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-textarea'}),
            'price': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.01'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'image_emoji': forms.TextInput(attrs={'class': 'form-input'}),
            'cat': forms.Select(attrs={'class': 'form-select'}),
            'tags': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 5}),
        }