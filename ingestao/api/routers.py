from rest_framework.routers import DefaultRouter

from ingestao.api.views.fonte_dados import FonteDadosViewSet
from ingestao.api.views.ingestao import IngestaoViewSet
from ingestao.api.views.registro_ingerido import RegistroIngeridoViewSet

router = DefaultRouter()
router.register("fontes-dados", FonteDadosViewSet, basename="fontes-dados")
router.register("ingestoes", IngestaoViewSet, basename="ingestoes")
router.register("registros", RegistroIngeridoViewSet, basename="registros")

urlpatterns = router.urls
