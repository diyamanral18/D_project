
from django.contrib import admin
from.models import Account
from django.utils.html import format_html
# Register your models here.


'''class AccountAdmin(admin.ModelAdmin):
      list_display = (
        'email','user_name','first_name','last_name' )

    list_filter = ('is_active', 'is_staff')

admin.site.register(Account, AccountAdmin)
 
admin.site.register(Account,AccountAdmin)
# Register your models here.
'''