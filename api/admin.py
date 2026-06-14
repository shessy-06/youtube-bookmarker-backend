from django.contrib import admin

# Register your models here.
from .models import Bookmark, Collection

admin.site.register(Bookmark)
admin.site.register(Collection)