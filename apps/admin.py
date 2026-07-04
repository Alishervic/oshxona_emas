from django.contrib import admin
from .models import Category, MenuItem, Order, OrderItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    # Siz so'ragan list_display sozlamalari:
    list_display = ('id', 'name', 'category', 'price', 'is_available', 'created_at')
    list_filter = ('is_available', 'category', 'created_at')
    search_fields = ('name', 'description')
    list_editable = ('price', 'is_available')  # To'g'ridan-to'g'ri ro'yxatdan o'zgartirish uchun


# Buyurtma ichida buyurtma tovarlarini ko'rsatish uchun Inline klass
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    fields = ('menu_item', 'quantity', 'price_at_purchase')
    readonly_fields = ('price_at_purchase',)  # Avtomatik hisoblangani uchun faqat ko'rishga


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'get_total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__username', 'customer__email')
    inlines = [OrderItemInline]

    # Model ichidagi total_price metodini adminda ko'rsatish
    def get_total_price(self, obj):
        return f"${obj.total_price()}"
    get_total_price.short_description = 'Total Price'