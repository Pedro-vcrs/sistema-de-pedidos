from django.db import models

class Pedido(models.Model):
    STATUS_CHOICE = [
        ('R', 'Recebido'),
        ('P', 'Em Produção'),
        ('F', 'Finalizado'),
        ('E', 'Entregue'),
    ]

    cliente = models.CharField(max_length=100)
    descricao = models.TextField()
    tipo_servico = models.CharField()
    valor = models.DecimalField(max_digits=8, decimal_places=2)
    data_entrada = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=1, choices=STATUS_CHOICE, default='R')

    def __str__(self):
        return f"{self.cliente} - {self.get_status_display()}"
