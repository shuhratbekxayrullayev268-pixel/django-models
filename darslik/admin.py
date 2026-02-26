from django.contrib import admin
from .models import Universitet
from .models import Teacher
from .models import Student

# Register your models here.

admin.site.register(Universitet)
admin.site.register(Teacher)
admin.site.register(Student)