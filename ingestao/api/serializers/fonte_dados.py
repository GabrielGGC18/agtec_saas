from rest_framework import serializers

from ingestao.models import FonteDados


class FonteDadosListSerializer(serializers.ModelSerializer):
    class Meta:
        model = FonteDados
        fields = ["id", "nome", "tipo", "ativo", "created_at"]


class FonteDadosDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = FonteDados
        exclude = ["deleted", "enabled"]


class FonteDadosWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = FonteDados
        fields = ["nome", "tipo", "url", "configuracao", "descricao", "ativo"]

    def validate(self, attrs):
        tipo = attrs.get("tipo")
        url = attrs.get("url")

        # Para update parcial, tipo pode vir do objeto existente
        if self.instance is not None:
            tipo = attrs.get("tipo", self.instance.tipo)
            url = attrs.get("url", self.instance.url)

        if tipo != "excel" and not url:
            raise serializers.ValidationError(
                {"url": "URL é obrigatória quando o tipo não é excel."}
            )
        return attrs
