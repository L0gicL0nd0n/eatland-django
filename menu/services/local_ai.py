class LocalAI:
    """Локальный AI помощник (без внешнего API)"""
    
    def ask(self, message):
        msg = message.lower()
        
        # Приветствия
        if any(word in msg for word in ['привет', 'здравствуй', 'hi', 'hello']):
            return "Привет! 👋 Я AI помощник ресторана Eatland. Чем могу помочь? Спросите о меню, адресе или часах работы!"
        
        # Меню
        if any(word in msg for word in ['меню', 'блюда', 'еда', 'поесть']):
            return "🍔 Наше меню:\n- Бургеры: Classic Burger ($12.99), Spicy Burger ($13.99)\n- Пицца: Margherita Pizza ($15.99)\n- Салаты: Caesar Salad ($10.99)\n- Десерты: Glazed Donut ($3.99), Chocolate Cake ($7.99)\n- Напитки: Fresh Lemonade ($4.99), Iced Tea ($3.99)"
        
        # Бургеры
        if any(word in msg for word in ['бургер', 'burger']):
            return "🍔 У нас есть Classic Burger ($12.99) и Spicy Burger ($13.99). Оба с картофелем фри!"
        
        # Пицца
        if any(word in msg for word in ['пицц', 'pizza']):
            return "🍕 Наша Маргарита ($15.99) из свежей моцареллы, томатного соуса и базилика!"
        
        # Адрес
        if any(word in msg for word in ['адрес', 'где', 'находит']):
            return "📍 Мы находимся по адресу: Москва, ул. Примерная, 1. Ближайшее метро - 'Примерная', 5 минут пешком."
        
        # Часы работы
        if any(word in msg for word in ['час', 'работ', 'когда']):
            return "🕒 Мы работаем ежедневно с 10:00 до 22:00. Ждем вас!"
        
        # Телефон
        if any(word in msg for word in ['телефон', 'позвонить', 'контакт']):
            return "📞 Наш телефон: +7 (999) 123-45-67. Email: info@eatland.ru"
        
        # Доставка
        if any(word in msg for word in ['доставка', 'доставите', 'привезете']):
            return "🚚 Да, мы доставляем еду! Бесплатная доставка при заказе от $20."
        
        # Оплата
        if any(word in msg for word in ['оплата', 'карта', 'наличные']):
            return "💳 Мы принимаем наличные, банковские карты и безналичный расчет."
        
        # Бронирование
        if any(word in msg for word in ['забронировать', 'столик', 'бронь']):
            return "📞 Да, можно забронировать столик по телефону +7 (999) 123-45-67"
        
        # Акции
        if any(word in msg for word in ['акция', 'скидка', 'спецпредложение']):
            return "🎉 Сегодня скидка 10% на все бургеры! Акция действует до 20:00."
        
        # Спасибо
        if any(word in msg for word in ['спасиб', 'thanks']):
            return "Пожалуйста! 😊 Рады помочь. Приходите в Eatland!"
        
        # Ответ по умолчанию
        return "🤔 Я AI помощник ресторана Eatland. Спросите меня о:\n- Меню и блюдах\n- Адресе и как добраться\n- Часах работы\n- Контактах\n- Доставке\n- Акциях"