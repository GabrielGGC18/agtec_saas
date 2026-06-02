"""
Testes de integração para a API do módulo ingestao.

Cobre endpoints de FonteDados, Ingestao e RegistroIngerido.
"""

import pytest
from django.contrib.auth import get_user_model

from ingestao.models import FonteDados, Ingestao, RegistroIngerido

User = get_user_model()

BASE_URL = "/ingestao/api/v1"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _criar_fonte(tipo="excel", nome="Fonte Teste", url=None):
    """Cria uma FonteDados diretamente no banco para uso em testes."""
    return FonteDados.objects.create(nome=nome, tipo=tipo, url=url)


def _criar_ingestao(fonte, status="pendente"):
    """Cria uma Ingestao diretamente no banco para uso em testes."""
    return Ingestao.objects.create(fonte=fonte, status=status)


# ---------------------------------------------------------------------------
# FonteDados
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestFonteDados:
    def test_listar_fontes_sem_autenticacao(self, api_client):
        response = api_client.get(f"{BASE_URL}/fontes-dados/")
        assert response.status_code in (401, 403)

    def test_listar_fontes_vazia(self, user_autenticado):
        response = user_autenticado.get(f"{BASE_URL}/fontes-dados/")
        assert response.status_code == 200
        data = response.json()
        assert data["results"] == []

    def test_criar_fonte_excel(self, user_autenticado):
        payload = {"nome": "Planilha Mensal", "tipo": "excel"}
        response = user_autenticado.post(f"{BASE_URL}/fontes-dados/", data=payload, format="json")
        assert response.status_code == 201
        assert FonteDados.objects.filter(nome="Planilha Mensal").exists()

    def test_criar_fonte_api_sem_url(self, user_autenticado):
        payload = {"nome": "API Sem URL", "tipo": "api_rest"}
        response = user_autenticado.post(f"{BASE_URL}/fontes-dados/", data=payload, format="json")
        assert response.status_code == 400
        assert "url" in response.json()

    def test_criar_fonte_api_com_url(self, user_autenticado):
        payload = {
            "nome": "API Com URL",
            "tipo": "api_rest",
            "url": "https://api.example.com/dados",
        }
        response = user_autenticado.post(f"{BASE_URL}/fontes-dados/", data=payload, format="json")
        assert response.status_code == 201
        assert FonteDados.objects.filter(nome="API Com URL").exists()

    def test_detalhe_fonte(self, user_autenticado):
        fonte = _criar_fonte()
        response = user_autenticado.get(f"{BASE_URL}/fontes-dados/{fonte.id}/")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == str(fonte.id)
        assert data["nome"] == fonte.nome
        assert data["tipo"] == fonte.tipo

    def test_atualizar_fonte(self, user_autenticado):
        fonte = _criar_fonte()
        response = user_autenticado.patch(
            f"{BASE_URL}/fontes-dados/{fonte.id}/",
            data={"nome": "Nome Atualizado"},
            format="json",
        )
        assert response.status_code == 200
        fonte.refresh_from_db()
        assert fonte.nome == "Nome Atualizado"

    def test_deletar_fonte(self, user_autenticado):
        fonte = _criar_fonte()
        response = user_autenticado.delete(f"{BASE_URL}/fontes-dados/{fonte.id}/")
        assert response.status_code == 204
        # Soft-delete: objeto ainda existe no banco com deleted=True
        fonte_db = FonteDados.all_objects.get(id=fonte.id)
        assert fonte_db.deleted is True


# ---------------------------------------------------------------------------
# Ingestao
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestIngestao:
    def test_listar_ingestoes_vazia(self, user_autenticado):
        response = user_autenticado.get(f"{BASE_URL}/ingestoes/")
        assert response.status_code == 200
        data = response.json()
        assert data["results"] == []

    def test_criar_ingestao(self, user_autenticado):
        fonte = _criar_fonte()
        payload = {"fonte": fonte.id}
        response = user_autenticado.post(f"{BASE_URL}/ingestoes/", data=payload, format="json")
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "pendente"

    def test_cancelar_ingestao_pendente(self, user_autenticado):
        fonte = _criar_fonte()
        ingestao = _criar_ingestao(fonte, status="pendente")
        response = user_autenticado.post(f"{BASE_URL}/ingestoes/{ingestao.id}/cancelar/")
        assert response.status_code == 200
        ingestao.refresh_from_db()
        assert ingestao.status == "cancelada"

    def test_cancelar_ingestao_concluida(self, user_autenticado):
        fonte = _criar_fonte()
        ingestao = _criar_ingestao(fonte, status="concluida")
        response = user_autenticado.post(f"{BASE_URL}/ingestoes/{ingestao.id}/cancelar/")
        assert response.status_code == 400
        assert "detail" in response.json()


# ---------------------------------------------------------------------------
# RegistroIngerido
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestRegistroIngerido:
    def test_listar_registros(self, user_autenticado):
        response = user_autenticado.get(f"{BASE_URL}/registros/")
        assert response.status_code == 200
        data = response.json()
        assert "results" in data

    def test_registros_somente_leitura(self, user_autenticado):
        response = user_autenticado.post(f"{BASE_URL}/registros/", data={}, format="json")
        assert response.status_code == 405
