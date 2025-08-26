from datetime import datetime
from django.db import models


class Ambiente(models.Model):
    nome = models.CharField(max_length=100)
    localizacao = models.CharField(max_length=200)

    def __str__(self):
        return self.nome


class Patrimonio(models.Model):
    descricao = models.CharField(max_length=200)
    numero_patrimonio = models.CharField(max_length=50, unique=True)
    estado = models.CharField(max_length=50)
    ambiente = models.ForeignKey(Ambiente, on_delete=models.CASCADE, related_name="patrimonios")

    def __str__(self):
        return f"{self.numero_patrimonio} - {self.descricao}"


class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=128)

    def __str__(self):
        return self.nome


class Conferencia(models.Model):
    ambiente = models.ForeignKey(Ambiente, on_delete=models.CASCADE, related_name="conferencias")
    data = models.DateField()
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="conferencias")

    def __str__(self):
        return f"Conferência em {self.ambiente.nome} - {self.data}"


class ItemConferencia(models.Model):
    conferencia = models.ForeignKey(Conferencia, on_delete=models.CASCADE, related_name="itens")
    patrimonio = models.ForeignKey(Patrimonio, on_delete=models.CASCADE, related_name="itens_conferencia")
    status = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.patrimonio.descricao} - {self.status}"


class Movimentacao(models.Model):
    patrimonio = models.ForeignKey(Patrimonio, on_delete=models.CASCADE, related_name="movimentacoes")
    destino = models.ForeignKey(Ambiente, on_delete=models.CASCADE, related_name="movimentacoes_destino")
    data_hora = models.DateTimeField(default=datetime.now)
    observacao = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.patrimonio.numero_patrimonio} -> {self.destino.nome} em {self.data}"