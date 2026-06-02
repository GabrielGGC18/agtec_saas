from rest_framework import serializers

from ingestao.models import RegistroIngerido


class RegistroIngeridoListSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegistroIngerido
        fields = ["id", "ingestao", "status", "hash_conteudo", "created_at"]


class RegistroIngeridoDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegistroIngerido
        exclude = ["deleted", "enabled"]
