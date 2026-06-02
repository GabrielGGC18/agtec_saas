from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ReadOnlyModelViewSet

from ingestao.models import RegistroIngerido
from ingestao.api.serializers.registro_ingerido import (
    RegistroIngeridoDetailSerializer,
    RegistroIngeridoListSerializer,
)


class RegistroIngeridoViewSet(ReadOnlyModelViewSet):
    queryset = RegistroIngerido.objects.select_related("ingestao").order_by("-created_at")
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    filterset_fields = ["status", "ingestao"]

    def get_serializer_class(self):
        if self.action == "list":
            return RegistroIngeridoListSerializer
        return RegistroIngeridoDetailSerializer
