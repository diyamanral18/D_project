from django.contrib import admin
from.models import Category
from django.utils.html import format_html
# Register your models here.


class CategoryAdmin(admin.ModelAdmin):
    def picture(request,object):
        return format_html('<img src={} height=40 >'.format(object.image.url))
    list_display=('category_name','description','picture','is_active','created_on')
    prepopulated_fields={'slug':('category_name',)}
    list_filter=('is_active',)
    list_editable=('is_active',)
 
admin.site.register(Category,CategoryAdmin)
    