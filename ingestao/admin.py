from django.contrib import admin

from ingestao.models import FonteDados, Ingestao, RegistroIngerido


@admin.register(FonteDados)
class FonteDadosAdmin(admin.ModelAdmin):
    list_display = ("nome", "tipo", "ativo", "created_at")
    search_fields = ("nome", "url", "descricao")
    list_filter = ("tipo", "ativo")


@admin.register(Ingestao)
class IngestaoAdmin(admin.ModelAdmin):
    list_display = ("id", "fonte", "status", "total_registros", "registros_processados", "iniciada_em", "created_at")
    search_fields = ("fonte__nome", "log")
    list_filter = ("status",)


@admin.register(RegistroIngerido)
class RegistroIngeridoAdmin(admin.ModelAdmin):
    list_display = ("hash_conteudo", "ingestao", "status", "created_at")
    search_fields = ("hash_conteudo", "erro_detalhe")
    list_filter = ("status",)
