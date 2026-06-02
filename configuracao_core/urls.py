from django.urls import path

from configuracao_core import views

app_name = "configuracao_core"

urlpatterns = [
    path("", views.Configuracao_CoreIndexTemplateView.as_view(), name="index"),
    # Gestor
    path("gestor/", views.GestorListView.as_view(), name="gestor-list"),
    path("gestor/<uuid:pk>/", views.GestorDetailView.as_view(), name="gestor-detail"),
    path("gestor/novo/", views.GestorCreateView.as_view(), name="gestor-create"),
    path("gestor/<uuid:pk>/editar/", views.GestorUpdateView.as_view(), name="gestor-update"),
    path("gestor/<uuid:pk>/excluir/", views.GestorDeleteView.as_view(), name="gestor-delete"),
    # ImagemLogin
    path("imagem-login/", views.ImagemLoginListView.as_view(), name="imagemlogin-list"),
    path("imagem-login/<uuid:pk>/", views.ImagemLoginDetailView.as_view(), name="imagemlogin-detail"),
    path("imagem-login/nova/", views.ImagemLoginCreateView.as_view(), name="imagemlogin-create"),
    path("imagem-login/<uuid:pk>/editar/", views.ImagemLoginUpdateView.as_view(), name="imagemlogin-update"),
    path("imagem-login/<uuid:pk>/excluir/", views.ImagemLoginDeleteView.as_view(), name="imagemlogin-delete"),
    # LogoSistema
    path("logo/", views.LogoSistemaListView.as_view(), name="logosistema-list"),
    path("logo/<uuid:pk>/", views.LogoSistemaDetailView.as_view(), name="logosistema-detail"),
    path("logo/nova/", views.LogoSistemaCreateView.as_view(), name="logosistema-create"),
    path("logo/<uuid:pk>/editar/", views.LogoSistemaUpdateView.as_view(), name="logosistema-update"),
    path("logo/<uuid:pk>/excluir/", views.LogoSistemaDeleteView.as_view(), name="logosistema-delete"),
    # DadosGerais
    path("dados-gerais/", views.DadosGeraisListView.as_view(), name="dadosgerais-list"),
    path("dados-gerais/<uuid:pk>/", views.DadosGeraisDetailView.as_view(), name="dadosgerais-detail"),
    path("dados-gerais/novo/", views.DadosGeraisCreateView.as_view(), name="dadosgerais-create"),
    path("dados-gerais/<uuid:pk>/editar/", views.DadosGeraisUpdateView.as_view(), name="dadosgerais-update"),
    path("dados-gerais/<uuid:pk>/excluir/", views.DadosGeraisDeleteView.as_view(), name="dadosgerais-delete"),
    # ImagemGenerica
    path("imagem-generica/", views.ImagemGenericaListView.as_view(), name="imagemgenerica-list"),
    path("imagem-generica/<uuid:pk>/", views.ImagemGenericaDetailView.as_view(), name="imagemgenerica-detail"),
    path("imagem-generica/nova/", views.ImagemGenericaCreateView.as_view(), name="imagemgenerica-create"),
    path("imagem-generica/<uuid:pk>/editar/", views.ImagemGenericaUpdateView.as_view(), name="imagemgenerica-update"),
    path("imagem-generica/<uuid:pk>/excluir/", views.ImagemGenericaDeleteView.as_view(), name="imagemgenerica-delete"),
    # RedeSocial
    path("rede-social/", views.RedeSocialListView.as_view(), name="redesocial-list"),
    path("rede-social/<uuid:pk>/", views.RedeSocialDetailView.as_view(), name="redesocial-detail"),
    path("rede-social/nova/", views.RedeSocialCreateView.as_view(), name="redesocial-create"),
    path("rede-social/<uuid:pk>/editar/", views.RedeSocialUpdateView.as_view(), name="redesocial-update"),
    path("rede-social/<uuid:pk>/excluir/", views.RedeSocialDeleteView.as_view(), name="redesocial-delete"),
    # ImagensSistema
    path("imagens-sistema/", views.ImagensSistemaListView.as_view(), name="imagenssistema-list"),
    path("imagens-sistema/<uuid:pk>/", views.ImagensSistemaDetailView.as_view(), name="imagenssistema-detail"),
    path("imagens-sistema/nova/", views.ImagensSistemaCreateView.as_view(), name="imagenssistema-create"),
    path("imagens-sistema/<uuid:pk>/editar/", views.ImagensSistemaUpdateView.as_view(), name="imagenssistema-update"),
    path("imagens-sistema/<uuid:pk>/excluir/", views.ImagensSistemaDeleteView.as_view(), name="imagenssistema-delete"),
]
