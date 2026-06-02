from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)
from django.urls import reverse_lazy

from ingestao.models import FonteDados, Ingestao, RegistroIngerido


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "ingestao/dashboard.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["total_fontes"] = FonteDados.objects.count()
        ctx["total_ingestoes"] = Ingestao.objects.count()
        ctx["ingestoes_recentes"] = Ingestao.objects.select_related("fonte").order_by("-created_at")[:5]
        ctx["ingestoes_erro"] = Ingestao.objects.filter(status="erro").count()
        return ctx


class FonteDadosListView(LoginRequiredMixin, ListView):
    model = FonteDados
    template_name = "ingestao/fonte_dados_list.html"
    context_object_name = "fontes"
    paginate_by = 20


class FonteDadosCreateView(LoginRequiredMixin, CreateView):
    model = FonteDados
    template_name = "ingestao/fonte_dados_form.html"
    fields = ["nome", "tipo", "url", "configuracao", "descricao", "ativo"]
    success_url = reverse_lazy("ingestao:fonte_dados_list")


class FonteDadosUpdateView(LoginRequiredMixin, UpdateView):
    model = FonteDados
    template_name = "ingestao/fonte_dados_form.html"
    fields = ["nome", "tipo", "url", "configuracao", "descricao", "ativo"]
    success_url = reverse_lazy("ingestao:fonte_dados_list")


class FonteDadosDetailView(LoginRequiredMixin, DetailView):
    model = FonteDados
    template_name = "ingestao/fonte_dados_detail.html"
    context_object_name = "fonte"


class IngestaoListView(LoginRequiredMixin, ListView):
    model = Ingestao
    template_name = "ingestao/ingestao_list.html"
    context_object_name = "ingestoes"
    paginate_by = 20

    def get_queryset(self):
        qs = Ingestao.objects.select_related("fonte").order_by("-created_at")
        status = self.request.GET.get("status")
        if status:
            qs = qs.filter(status=status)
        return qs


class IngestaoCreateView(LoginRequiredMixin, CreateView):
    model = Ingestao
    template_name = "ingestao/ingestao_form.html"
    fields = ["fonte", "arquivo"]
    success_url = reverse_lazy("ingestao:ingestao_list")


class IngestaoDetailView(LoginRequiredMixin, DetailView):
    model = Ingestao
    template_name = "ingestao/ingestao_detail.html"
    context_object_name = "ingestao"
    queryset = Ingestao.objects.select_related("fonte").prefetch_related("registros")


class RegistroIngeridoListView(LoginRequiredMixin, ListView):
    model = RegistroIngerido
    template_name = "ingestao/registro_ingerido_list.html"
    context_object_name = "registros"
    paginate_by = 20
    queryset = RegistroIngerido.objects.select_related("ingestao").order_by("-created_at")


class RegistroIngeridoDetailView(LoginRequiredMixin, DetailView):
    model = RegistroIngerido
    template_name = "ingestao/registro_ingerido_detail.html"
    context_object_name = "registro"
