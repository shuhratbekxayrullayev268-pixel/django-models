from django.db import models

# Create your models here.




class Student(models.Model):
    full_name = models.CharField(max_length=255)
    birth_date = models.DateField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(unique=True)
    course = models.PositiveSmallIntegerField(default=1)
    gpa = models.FloatField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - GPA: {self.gpa}"

    class Meta:
        verbose_name = "Talaba"
        verbose_name_plural = "Talabalar"
        ordering = ['-created_at']



class Teacher(models.Model):
    name = models.CharField(max_length=255)
    specialization = models.CharField(max_length=255)
    experience_year = models.PositiveSmallIntegerField(default=0)
    salary = models.PositiveBigIntegerField(default=0)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(unique=True)
    avatar = models.ImageField(upload_to='teacher-avatars/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.specialization}"

    class Meta:
        verbose_name = "O'qituvchi"
        verbose_name_plural = "O'qituvchilar"



class Car(models.Model):
    brand = models.CharField(max_length=255)
    model = models.CharField(max_length=255)
    year = models.PositiveSmallIntegerField(default=2020)
    price = models.PositiveBigIntegerField(default=0)
    mileage = models.PositiveIntegerField(default=0)
    fuel_type = models.CharField(max_length=50, default="Benzin")
    image = models.ImageField(upload_to='car-images/', blank=True, null=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"

    class Meta:
        verbose_name = "Mashina"
        verbose_name_plural = "Mashinalar"



class Employee(models.Model):
    full_name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    salary = models.PositiveBigIntegerField(default=0)
    passport_id = models.CharField(max_length=20, unique=True)
    phone = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.position}"

    class Meta:
        verbose_name = "Xodim"
        verbose_name_plural = "Xodimlar"



class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.PositiveBigIntegerField(default=0)
    count = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='product-images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.price} so'm"

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"



class News(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.CharField(max_length=100, blank=True, null=True)
    views_count = models.PositiveIntegerField(default=0)
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to='news-images/', blank=True, null=True)
    published_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"



class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.PositiveBigIntegerField(default=0)
    duration_months = models.PositiveSmallIntegerField(default=3)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"



class Order(models.Model):
    order_id = models.CharField(max_length=50, unique=True)
    customer_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    total_price = models.PositiveBigIntegerField(default=0)
    status = models.CharField(max_length=50, default="Kutilmoqda")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.order_id}"

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"



class Blog(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    author = models.CharField(max_length=255, blank=True, null=True)
    views = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Maqola"
        verbose_name_plural = "Maqolalar"



class Patient(models.Model):
    name = models.CharField(max_length=255)
    birth_date = models.DateField()
    blood_group = models.CharField(max_length=10, blank=True, null=True)
    diagnosis = models.TextField()
    phone = models.CharField(max_length=20)
    admission_date = models.DateTimeField(auto_now_add=True)
    is_discharged = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.diagnosis[:20]}"

    class Meta:
        verbose_name = "Bemor"
        verbose_name_plural = "Bemorlar"
