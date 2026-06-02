from django.db import models

from core.models import Base
from ingestao.managers import AllObjectsManager, SoftDeleteManager


class FonteDados(Base):
    TIPO_CHOICES = [
        ("excel", "Planilha Excel"),
        ("api_rest", "API REST"),
        ("api_soap", "API SOAP"),
    ]

    nome = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    url = models.URLField(blank=True, null=True)
    configuracao = models.JSONField(default=dict, blank=True)
    descricao = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)

    objects = SoftDeleteManager()
    all_objects = AllObjectsManager()

    class Meta:
        verbose_name = "Fonte de Dados"
        verbose_name_plural = "Fontes de Dados"
        ordering = ["-created_at"]
        icon_model = "fas fa-database"
        fields_display = ["nome", "tipo", "ativo"]

    def __str__(self):
        return self.nome


class Ingestao(Base):
    STATUS_CHOICES = [
        ("pendente", "Pendente"),
        ("em_andamento", "Em Andamento"),
        ("concluida", "Concluída"),
        ("erro", "Erro"),
        ("cancelada", "Cancelada"),
    ]

    fonte = models.ForeignKey(
        "ingestao.FonteDados",
        on_delete=models.PROTECT,
        related_name="ingestoes",
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pendente")
    arquivo = models.FileField(upload_to="ingestao/arquivos/", blank=True, null=True)
    total_registros = models.PositiveIntegerField(default=0)
    registros_processados = models.PositiveIntegerField(default=0)
    registros_erro = models.PositiveIntegerField(default=0)
    iniciada_em = models.DateTimeField(null=True, blank=True)
    concluida_em = models.DateTimeField(null=True, blank=True)
    log = models.TextField(blank=True)

    objects = SoftDeleteManager()
    all_objects = AllObjectsManager()

    class Meta:
        verbose_name = "Ingestão"
        verbose_name_plural = "Ingestões"
        ordering = ["-created_at"]
        icon_model = "fas fa-file-import"
        fields_display = ["fonte", "status", "total_registros", "registros_processados"]

    def __str__(self):
        return f"Ingestão {self.id} — {self.get_status_display()}"


class RegistroIngerido(Base):
    STATUS_CHOICES = [
        ("novo", "Novo"),
        ("duplicado", "Duplicado"),
        ("erro", "Erro"),
    ]

    ingestao = models.ForeignKey(
        "ingestao.Ingestao",
        on_delete=models.CASCADE,
        related_name="registros",
    )
    dados = models.JSONField(default=dict)
    hash_conteudo = models.CharField(max_length=64, db_index=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="novo")
    erro_detalhe = models.TextField(blank=True)

    objects = SoftDeleteManager()
    all_objects = AllObjectsManager()

    class Meta:
        verbose_name = "Registro Ingerido"
        verbose_name_plural = "Registros Ingeridos"
        ordering = ["-created_at"]
        icon_model = "fas fa-table"
        fields_display = ["ingestao", "status", "hash_conteudo"]
        indexes = [
            models.Index(fields=["hash_conteudo"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"Registro {self.hash_conteudo[:8]} — {self.get_status_display()}"
