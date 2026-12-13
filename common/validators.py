from datetime import date
from rest_framework.exceptions import ValidationError

def validate_age(request):
    today = date.today()
    birthdate = request.auth.get('birthdate')

    if not birthdate:
        raise ValidationError('Укажите дату рождения, чтобы создать продукт.')

    birthdate = date.fromisoformat(birthdate)
    age = today.year - birthdate.year

    if (today.month < birthdate.month) or (today.month == birthdate.month and today.day < birthdate.day):
        age -=1
    
    if age < 18:
        raise ValidationError('Вам должно быть 18 лет, чтобы создать продукт.')

    
    
    
    

    
