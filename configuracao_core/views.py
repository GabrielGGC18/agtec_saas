from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from configuracao_core.models import (
    DadosGerais,
    Gestor,
    ImagemGenerica,
    ImagemLogin,
    ImagensSistema,
    LogoSistema,
    RedeSocial,
)


class Configuracao_CoreIndexTemplateView(LoginRequiredMixin, TemplateView):
    template_name = "configuracao_core/index.html"


# --- Gestor ---

class GestorListView(LoginRequiredMixin, ListView):
    model = Gestor
    template_name = "configuracao_core/gestor/list.html"
    context_object_name = "gestores"
    paginate_by = 20


class GestorDetailView(LoginRequiredMixin, DetailView):
    model = Gestor
    template_name = "configuracao_core/gestor/detail.html"
    context_object_name = "gestor"


class GestorCreateView(LoginRequiredMixin, CreateView):
    model = Gestor
    template_name = "configuracao_core/gestor/form.html"
    fields = ["nome", "email", "funcao", "telefone", "assinatura"]
    success_url = reverse_lazy("configuracao_core:gestor-list")


class GestorUpdateView(LoginRequiredMixin, UpdateView):
    model = Gestor
    template_name = "configuracao_core/gestor/form.html"
    fields = ["nome", "email", "funcao", "telefone", "assinatura"]
    success_url = reverse_lazy("configuracao_core:gestor-list")


class GestorDeleteView(LoginRequiredMixin, DeleteView):
    model = Gestor
    template_name = "configuracao_core/gestor/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:gestor-list")


# --- ImagemLogin ---

class ImagemLoginListView(LoginRequiredMixin, ListView):
    model = ImagemLogin
    template_name = "configuracao_core/imagemlogin/list.html"
    context_object_name = "imagens"
    paginate_by = 20


class ImagemLoginDetailView(LoginRequiredMixin, DetailView):
    model = ImagemLogin
    template_name = "configuracao_core/imagemlogin/detail.html"
    context_object_name = "imagem"


class ImagemLoginCreateView(LoginRequiredMixin, CreateView):
    model = ImagemLogin
    template_name = "configuracao_core/imagemlogin/form.html"
    fields = ["imagem", "ativo", "login_usuario"]
    success_url = reverse_lazy("configuracao_core:imagemlogin-list")


class ImagemLoginUpdateView(LoginRequiredMixin, UpdateView):
    model = ImagemLogin
    template_name = "configuracao_core/imagemlogin/form.html"
    fields = ["imagem", "ativo", "login_usuario"]
    success_url = reverse_lazy("configuracao_core:imagemlogin-list")


class ImagemLoginDeleteView(LoginRequiredMixin, DeleteView):
    model = ImagemLogin
    template_name = "configuracao_core/imagemlogin/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:imagemlogin-list")


# --- LogoSistema ---

class LogoSistemaListView(LoginRequiredMixin, ListView):
    model = LogoSistema
    template_name = "configuracao_core/logosistema/list.html"
    context_object_name = "logos"
    paginate_by = 20


class LogoSistemaDetailView(LoginRequiredMixin, DetailView):
    model = LogoSistema
    template_name = "configuracao_core/logosistema/detail.html"
    context_object_name = "logo"


class LogoSistemaCreateView(LoginRequiredMixin, CreateView):
    model = LogoSistema
    template_name = "configuracao_core/logosistema/form.html"
    fields = ["imagem", "ativo"]
    success_url = reverse_lazy("configuracao_core:logosistema-list")


class LogoSistemaUpdateView(LoginRequiredMixin, UpdateView):
    model = LogoSistema
    template_name = "configuracao_core/logosistema/form.html"
    fields = ["imagem", "ativo"]
    success_url = reverse_lazy("configuracao_core:logosistema-list")


class LogoSistemaDeleteView(LoginRequiredMixin, DeleteView):
    model = LogoSistema
    template_name = "configuracao_core/logosistema/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:logosistema-list")


# --- DadosGerais ---

class DadosGeraisListView(LoginRequiredMixin, ListView):
    model = DadosGerais
    template_name = "configuracao_core/dadosgerais/list.html"
    context_object_name = "dados"
    paginate_by = 20


class DadosGeraisDetailView(LoginRequiredMixin, DetailView):
    model = DadosGerais
    template_name = "configuracao_core/dadosgerais/detail.html"
    context_object_name = "dado"


class DadosGeraisCreateView(LoginRequiredMixin, CreateView):
    model = DadosGerais
    template_name = "configuracao_core/dadosgerais/form.html"
    fields = ["telefone", "endereco", "horario_atendimento"]
    success_url = reverse_lazy("configuracao_core:dadosgerais-list")


class DadosGeraisUpdateView(LoginRequiredMixin, UpdateView):
    model = DadosGerais
    template_name = "configuracao_core/dadosgerais/form.html"
    fields = ["telefone", "endereco", "horario_atendimento"]
    success_url = reverse_lazy("configuracao_core:dadosgerais-list")


class DadosGeraisDeleteView(LoginRequiredMixin, DeleteView):
    model = DadosGerais
    template_name = "configuracao_core/dadosgerais/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:dadosgerais-list")


# --- ImagemGenerica ---

class ImagemGenericaListView(LoginRequiredMixin, ListView):
    model = ImagemGenerica
    template_name = "configuracao_core/imagemgenerica/list.html"
    context_object_name = "imagens"
    paginate_by = 20

class ImagemGenericaDetailView(LoginRequiredMixin, DetailView):
    model = ImagemGenerica
    template_name = "configuracao_core/imagemgenerica/detail.html"
    context_object_name = "imagem"

class ImagemGenericaCreateView(LoginRequiredMixin, CreateView):
    model = ImagemGenerica
    template_name = "configuracao_core/imagemgenerica/form.html"
    fields = ["titulo", "imagem"]
    success_url = reverse_lazy("configuracao_core:imagemgenerica-list")

class ImagemGenericaUpdateView(LoginRequiredMixin, UpdateView):
    model = ImagemGenerica
    template_name = "configuracao_core/imagemgenerica/form.html"
    fields = ["titulo", "imagem"]
    success_url = reverse_lazy("configuracao_core:imagemgenerica-list")

class ImagemGenericaDeleteView(LoginRequiredMixin, DeleteView):
    model = ImagemGenerica
    template_name = "configuracao_core/imagemgenerica/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:imagemgenerica-list")


# --- RedeSocial ---

class RedeSocialListView(LoginRequiredMixin, ListView):
    model = RedeSocial
    template_name = "configuracao_core/redesocial/list.html"
    context_object_name = "redes"
    paginate_by = 20

class RedeSocialDetailView(LoginRequiredMixin, DetailView):
    model = RedeSocial
    template_name = "configuracao_core/redesocial/detail.html"
    context_object_name = "rede"

class RedeSocialCreateView(LoginRequiredMixin, CreateView):
    model = RedeSocial
    template_name = "configuracao_core/redesocial/form.html"
    fields = ["nome", "link", "icone"]
    success_url = reverse_lazy("configuracao_core:redesocial-list")

class RedeSocialUpdateView(LoginRequiredMixin, UpdateView):
    model = RedeSocial
    template_name = "configuracao_core/redesocial/form.html"
    fields = ["nome", "link", "icone"]
    success_url = reverse_lazy("configuracao_core:redesocial-list")

class RedeSocialDeleteView(LoginRequiredMixin, DeleteView):
    model = RedeSocial
    template_name = "configuracao_core/redesocial/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:redesocial-list")


# --- ImagensSistema ---

class ImagensSistemaListView(LoginRequiredMixin, ListView):
    model = ImagensSistema
    template_name = "configuracao_core/imagenssistema/list.html"
    context_object_name = "imagens_sistema"
    paginate_by = 20

class ImagensSistemaDetailView(LoginRequiredMixin, DetailView):
    model = ImagensSistema
    template_name = "configuracao_core/imagenssistema/detail.html"
    context_object_name = "imagens_sistema"

class ImagensSistemaCreateView(LoginRequiredMixin, CreateView):
    model = ImagensSistema
    template_name = "configuracao_core/imagenssistema/form.html"
    fields = ["login", "footer", "footer_principal", "favicon"]
    success_url = reverse_lazy("configuracao_core:imagenssistema-list")

class ImagensSistemaUpdateView(LoginRequiredMixin, UpdateView):
    model = ImagensSistema
    template_name = "configuracao_core/imagenssistema/form.html"
    fields = ["login", "footer", "footer_principal", "favicon"]
    success_url = reverse_lazy("configuracao_core:imagenssistema-list")

class ImagensSistemaDeleteView(LoginRequiredMixin, DeleteView):
    model = ImagensSistema
    template_name = "configuracao_core/imagenssistema/confirm_delete.html"
    success_url = reverse_lazy("configuracao_core:imagenssistema-list")
