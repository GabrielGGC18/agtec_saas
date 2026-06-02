from django.urls import path

from ingestao import views

app_name = "ingestao"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
    # FonteDados — URLs funcionais
    path("fontes/", views.FonteDadosListView.as_view(), name="fonte_dados_list"),
    path("fontes/nova/", views.FonteDadosCreateView.as_view(), name="fonte_dados_create"),
    path("fontes/<uuid:pk>/", views.FonteDadosDetailView.as_view(), name="fonte_dados_detail"),
    path("fontes/<uuid:pk>/editar/", views.FonteDadosUpdateView.as_view(), name="fonte_dados_update"),
    # Ingestao — URLs funcionais
    path("ingestoes/", views.IngestaoListView.as_view(), name="ingestao_list"),
    path("ingestoes/nova/", views.IngestaoCreateView.as_view(), name="ingestao_create"),
    path("ingestoes/<uuid:pk>/", views.IngestaoDetailView.as_view(), name="ingestao_detail"),
    # Aliases exigidos pelo core (padrão <modelname_lower>-list/detail/create/update/delete)
    path("fontes/", views.FonteDadosListView.as_view(), name="fontedados-list"),
    path("fontes/nova/", views.FonteDadosCreateView.as_view(), name="fontedados-create"),
    path("fontes/<uuid:pk>/", views.FonteDadosDetailView.as_view(), name="fontedados-detail"),
    path("fontes/<uuid:pk>/editar/", views.FonteDadosUpdateView.as_view(), name="fontedados-update"),
    path("ingestoes/", views.IngestaoListView.as_view(), name="ingestao-list"),
    path("ingestoes/nova/", views.IngestaoCreateView.as_view(), name="ingestao-create"),
    path("ingestoes/<uuid:pk>/", views.IngestaoDetailView.as_view(), name="ingestao-detail"),
    path("registros/", views.RegistroIngeridoListView.as_view(), name="registroingerido-list"),
    path("registros/<uuid:pk>/", views.RegistroIngeridoDetailView.as_view(), name="registroingerido-detail"),
]
