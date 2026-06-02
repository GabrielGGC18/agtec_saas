from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from ingestao.models import FonteDados
from ingestao.api.serializers.fonte_dados import (
    FonteDadosDetailSerializer,
    FonteDadosListSerializer,
    FonteDadosWriteSerializer,
)

WRITE_ACTIONS = {"create", "update", "partial_update"}


class FonteDadosViewSet(ModelViewSet):
    queryset = FonteDados.objects.all().order_by("-created_at")
    permission_classes = [IsAuthenticated]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ["nome", "tipo"]
    filterset_fields = ["tipo", "ativo"]
    ordering_fields = ["nome", "created_at"]

    def get_serializer_class(self):
        if self.action in WRITE_ACTIONS:
            return FonteDadosWriteSerializer
        if self.action == "list":
            return FonteDadosListSerializer
        return FonteDadosDetailSerializer
