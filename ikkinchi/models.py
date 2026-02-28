from django.db import models

# Create your models here.





class LibraryMember(models.Model):
    member_id = models.CharField(max_length=50, unique=True)
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Kutubxona a'zosi"
        verbose_name_plural = "Kutubxona a'zolari"
        ordering = ['-start_date']



class Event(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(blank=True, null=True)
    ticket_price = models.PositiveBigIntegerField(default=0)
    limit = models.PositiveIntegerField(default=100)
    image = models.ImageField(upload_to='event-images/', blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Tadbir"
        verbose_name_plural = "Tadbirlar"
        ordering = ['start_time']



class Payment(models.Model):
    transaction_id = models.CharField(max_length=100, unique=True)
    payer_name = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    currency = models.CharField(max_length=10, default='UZS')
    type = models.CharField(max_length=50, blank=True, null=True)
    status = models.CharField(max_length=50, default='pending')
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.transaction_id} - {self.amount}"

    class Meta:
        verbose_name = "To'lov"
        verbose_name_plural = "To'lovlar"



class Movie(models.Model):
    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=100, blank=True, null=True)
    duration = models.PositiveSmallIntegerField(default=120)
    year = models.PositiveSmallIntegerField(default=2024)
    director = models.CharField(max_length=255, blank=True, null=True)
    rating = models.FloatField(default=0.0)
    age_limit = models.CharField(max_length=10, blank=True, null=True)
    poster = models.ImageField(upload_to='movie-posters/', blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Film"
        verbose_name_plural = "Filmlar"



class RestaurantMenuItem(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.PositiveBigIntegerField(default=0)
    category = models.CharField(max_length=100, blank=True, null=True)
    calories = models.PositiveIntegerField(default=0)
    spiciness = models.PositiveSmallIntegerField(default=0)
    image = models.ImageField(upload_to='menu-items/', blank=True, null=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Taom"
        verbose_name_plural = "Taomlar"



class Delivery(models.Model):
    delivery_number = models.CharField(max_length=50, unique=True)
    customer_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True, null=True)
    delivery_type = models.CharField(max_length=50, default='standart')
    status = models.CharField(max_length=50, default='yangi')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.delivery_number

    class Meta:
        verbose_name = "Yetkazib berish"
        verbose_name_plural = "Yetkazib berishlar"



class Complaint(models.Model):
    number = models.CharField(max_length=50, unique=True)
    full_name = models.CharField(max_length=255)
    subject = models.CharField(max_length=255, blank=True, null=True)
    text = models.TextField()
    priority = models.CharField(max_length=20, default='o‘rta')
    status = models.CharField(max_length=20, default='ochiq')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = "Shikoyat"
        verbose_name_plural = "Shikoyatlar"



class InventoryItem(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=0)
    min_limit = models.PositiveIntegerField(default=5)
    received_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ombor mahsuloti"
        verbose_name_plural = "Ombor mahsulotlari"



class FitnessProgress(models.Model):
    name = models.CharField(max_length=255)
    date = models.DateField(auto_now_add=True)
    weight = models.FloatField(default=0.0)
    height = models.FloatField(default=0.0)
    steps = models.PositiveIntegerField(default=0)
    water_liters = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.name} - {self.date}"

    class Meta:
        verbose_name = "Mashg'ulot progressi"
        verbose_name_plural = "Mashg'ulot progresslari"



class SupportTicket(models.Model):
    ticket_number = models.CharField(max_length=50, unique=True)
    user_name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255, blank=True, null=True)
    message = models.TextField()
    status = models.CharField(max_length=20, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.ticket_number

    class Meta:
        verbose_name = "Yordam ticketi"
        verbose_name_plural = "Yordam ticketlari"
