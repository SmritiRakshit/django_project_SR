from django.contrib import admin
from .models import UserProfile, profile_create, productmodel

# Register your models here.
admin.site.register(UserProfile)
admin.site.register(profile_create)
admin.site.register(productmodel)
