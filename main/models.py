from django.db import models
from django.contrib.auth.models import User



class Registration(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    payment_status = models.CharField(
        max_length=20,
        choices=[('paid', 'Paid'),('pending', 'Pending')],
        default='pending'
    )
    payment_option = models.CharField(
        max_length=20,
        choices=[('now', 'Pay now'), ('later', 'Pay later')],
        default='now'
    )

    registration_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} - {self.email}"
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


class Fotosession(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    
# Уведомление
class Notification(models.Model):
    registration = models.ForeignKey(Registration, on_delete=models.CASCADE)
    reason = models.CharField(
        max_length=20,
        choices=[
            ('welcome', 'Welcome message'),  # приветственное сообщение
            ('later', 'Pay later'),          # напоминание об оплате
            ('reminder', 'Event reminder')   # напоминание о событии
        ]
    )
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.registration.name} at {self.sent_at}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    telegram_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f'{self.user} - {self.phone_number}'


class PaymentDetails(models.Model):
    registration = models.ForeignKey(Registration, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.registration} - {self.amount} - {self.status}'
    
class Reminder(models.Model):
    title = models.CharField(max_length=255)
    message = models.TextField()
    remind_at = models.DateTimeField()
    is_sent = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} - {self.remind_at}"
    

class Client(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, unique=True)
    registered_at = models.DateTimeField(auto_now_add=True)
    
    STATUS_CHOICES = [
        ('new', 'Зарегистрирован'),
        ('paid', 'Оплатил'),
        ('consulted', 'Консультация'),
        ('photo', 'Фотосессия'),
        ('event', 'Евент'),
        ('full', 'Все мероприятия')
    ]
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    def __str__(self):
        return f"{self.name} - {self.status}"

class ClientEvent(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='events')
    event_name = models.CharField(max_length=100)
    event_date = models.DateField()
    attended = models.BooleanField(default=False)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.client.name} - {self.event_name}"
    




# class Notification(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     reason = models.CharField(
#         choices=[
#             ('welcome', 'welcome message'), # прописть оплату и что происходит
#             ('latere', 'Play later') # на ожидании
            
            
#             ])
#     sent_at = models.DateTimeField(auto_now_add=True)
    
#     event = models.ForeignKey(Event, on_delete=models.CASCADE)
#     # Нужно установить дату на следующий день 
#     User.objects.filter(event__date=tomorrow)
# # ------------------------------------------------
#     def __str__(self):
#         return f"Notification for {self.registration.name} at {self.sent_at}"



# # - (Event- назва)Cтворити модель для зберігання інформації про події (назва, дата, місце проведення)
# class Event(models.Model): 
#     """ Модель Event для сохраннения ифнормации о проведение события,
#     В нем заключаеться ( Название , дата и местоположение)
#     """
#     title = models.CharField(max_length=100)
#     description = models.TextField()
#     date = models.DateTimeField()
#     location = models.CharField(max_length=100)

#     def __str__(self):
#         return f'{self.id}: {self.title} - {self.date}'


# # - (Profile - назва)Додати модель юзера, яка буде зберігати інформацію про користувача (ім'я, email, телефон)
# class Profile(models.Model):
#     """ Модель Profile для сохраннения ифнормации о юзере,
#     В нем заключаеться (телефон)
#     """
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     phone_number = models.CharField(max_length=20)

#     def __str__(self):
#         return f'{self.user} - {self.phone_number}'




# # - (До Profile)Зберегти інформацію про оплату (статус, сума, дата) (На Event яка сумма була витрачена)
# class PaymentDetails(models.Model):
#     """ Модель PaymentDetails для сохраннения ифнормации о юзере,
#     В нем заключаеться (статус, сумма, дата)
#     """
#     registration = models.ForeignKey(Registration, on_delete=models.CASCADE)
#     amount = models.DecimalField(max_digits=10, decimal_places=2)
#     status = models.CharField(max_length=20)
#     date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f'{self.registration} - {self.amount} - {self.status}'
    
    

# - Створити функцію для філтрації користувачів по статусу (оплачено, не оплачено)
# - 