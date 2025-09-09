from datetime import datetime, date

def days_until_new_year():
    today = date.today()
    current_year = today.year
    
    # Определяем дату Нового года для текущего года
    new_year_current = date(current_year, 12, 31)
    
    # Определяем дату Нового года для следующего года
    new_year_next = date(current_year + 1, 12, 31)
    
    # Вычисляем разницу в днях
    if today <= new_year_current:
        days_left = (new_year_current - today).days
        year = current_year
    else:
        days_left = (new_year_next - today).days
        year = current_year + 1
    
    return days_left, year

def main():
    days_left, year = days_until_new_year()
    
    print(f"Сегодня: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print(f"До Нового {year} года осталось: {days_left} дней")
    
    # Дополнительная информация
    if days_left == 0:
        print("🎉 С Новым Годом! 🎉")
    elif days_left == 1:
        print("Остался всего 1 день!")
    elif days_left < 10:
        print("Совсем скоро наступит Новый год!")

if __name__ == "__main__":
    main()
