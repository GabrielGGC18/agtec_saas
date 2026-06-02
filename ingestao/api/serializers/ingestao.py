from rest_framework import serializers

from ingestao.models import Ingestao
from ingestao.api.serializers.fonte_dados import FonteDadosListSerializer


class IngestaoListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingestao
        fields = [
            "id",
            "fonte",
            "status",
            "total_registros",
            "registros_processados",
            "registros_erro",
            "created_at",
        ]


class IngestaoDetailSerializer(serializers.ModelSerializer):
    fonte = FonteDadosListSerializer(read_only=True)

    class Meta:
        model = Ingestao
        exclude = ["deleted", "enabled"]


class IngestaoWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingestao
        fields = ["id", "fonte", "arquivo", "status"]
        read_only_fields = ["status"]
