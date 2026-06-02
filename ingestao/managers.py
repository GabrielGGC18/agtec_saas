from django.db import models


class SoftDeleteQuerySet(models.QuerySet):
    def delete(self):
        return self.update(deleted=True, enabled=False)


class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db).filter(deleted=False)


class AllObjectsManager(models.Manager):
    """Manager sem filtro de soft-delete — para admin e auditoria."""

    def get_queryset(self):
        return super().get_queryset()
