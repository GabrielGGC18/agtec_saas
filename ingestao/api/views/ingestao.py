from rest_framework import filters, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from ingestao.models import Ingestao
from ingestao.api.serializers.ingestao import (
    IngestaoDetailSerializer,
    IngestaoListSerializer,
    IngestaoWriteSerializer,
)

WRITE_ACTIONS = {"create", "update", "partial_update"}


class IngestaoViewSet(ModelViewSet):
    queryset = Ingestao.objects.select_related("fonte").order_by("-created_at")
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    filterset_fields = ["status", "fonte"]
    ordering_fields = ["created_at", "status"]

    def get_serializer_class(self):
        if self.action in WRITE_ACTIONS:
            return IngestaoWriteSerializer
        if self.action == "list":
            return IngestaoListSerializer
        return IngestaoDetailSerializer

    @action(detail=True, methods=["post"], url_path="cancelar")
    def cancelar(self, request, pk=None):
        ingestao = self.get_object()
        if ingestao.status not in ("pendente", "em_andamento"):
            return Response(
                {
                    "detail": (
                        f"Não é possível cancelar uma ingestão com status '{ingestao.status}'. "
                        "Apenas ingestões com status 'pendente' ou 'em_andamento' podem ser canceladas."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        ingestao.status = "cancelada"
        ingestao.save(update_fields=["status"])
        serializer = IngestaoDetailSerializer(ingestao, context={"request": request})
        return Response(serializer.data)
