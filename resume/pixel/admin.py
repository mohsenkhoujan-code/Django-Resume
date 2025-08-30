from django.contrib import admin
from .models import Accounts,pages,users,skills
# Register your models here.

class customers(admin.ModelAdmin):
    list_display = ('id','codeacc','power')
    pass

class customers1(admin.ModelAdmin):
    list_display = ('id','username','codeacc','lname','age')
    pass

admin.site.register(Accounts,customers)
admin.site.register(pages)
admin.site.register(users,customers1)
admin.site.register(skills)

