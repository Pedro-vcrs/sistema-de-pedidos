from django.contrib import admin

from .models import Pedido

class PedidoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'descricao', 'status', 'data_criacao')
    list_filter = ('status', 'data_criacao')
    search_fields = ('clientes', 'descricao')
