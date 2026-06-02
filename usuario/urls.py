from django.urls import path

from usuario.views.usuario import (
    UsuarioCreateView,
    UsuarioDeleteView,
    UsuarioDetailView,
    UsuarioListView,
    UsuarioLoginView,
    UsuarioLogoutView,
    UsuarioProfileView,
    UsuarioRestoreView,
    UsuarioUpdateView,
)

app_name = "usuario"

# URLs do Models Usuario
urlpatterns = [
    path("login/", UsuarioLoginView.as_view(), name="login"),
    path("logout/", UsuarioLogoutView.as_view(), name="logout"),
    path("profile/", UsuarioProfileView.as_view(), name="profile"),
    # Aliases exigidos pelo core (padrão <modelname_lower>-list/detail/create/update/delete)
    path("lista/", UsuarioListView.as_view(), name="usuario-list"),
    path("<int:pk>/", UsuarioDetailView.as_view(), name="usuario-detail"),
    path("novo/", UsuarioCreateView.as_view(), name="usuario-create"),
    path("<int:pk>/editar/", UsuarioUpdateView.as_view(), name="usuario-update"),
    path("<int:pk>/excluir/", UsuarioDeleteView.as_view(), name="usuario-delete"),
    path("<int:pk>/restaurar/", UsuarioRestoreView.as_view(), name="usuario-restore"),
]
