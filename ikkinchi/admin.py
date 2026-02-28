from django.contrib import admin
from .models import LibraryMember
from .models import Event
from .models import Payment
from .models import Movie
from .models import RestaurantMenuItem
from .models import Delivery
from .models import Complaint
from .models import InventoryItem
from .models import FitnessProgress
from .models import SupportTicket


admin.site.register(LibraryMember)
admin.site.register(Event)
admin.site.register(Payment)
admin.site.register(Movie)
admin.site.register(RestaurantMenuItem)
admin.site.register(Delivery)
admin.site.register(Complaint)
admin.site.register(InventoryItem)
admin.site.register(FitnessProgress)
admin.site.register(SupportTicket)