from django.db import models
from django.contrib.auth.models import User
from apps.main.constant import *

class BaseTable(models.Model):
  status          = models.BooleanField('ACTIVO', default=True, choices=TRUEFALSE)
  create_date     = models.DateTimeField('FECHA CREACION', auto_now_add=True, editable=False, null=True, blank=True)
  create_user     = models.ForeignKey(User, on_delete=models.CASCADE, null=True,  default=None, related_name='create_%(class)s', editable=False, verbose_name='USUARIO CREACION')
  update_date     = models.DateTimeField('FECHA MODIFICACION', auto_now=True, editable=False, null=True, blank=True)
  update_user     = models.ForeignKey(User, on_delete=models.CASCADE, null=True, default=None, related_name='update_%(class)s', editable=False, verbose_name='USUARIO MODIFICACION')
  create_ip_addr  = models.CharField('IP CREACION', default="", max_length=128, editable=False, null=True, blank=True)
  create_hostname = models.CharField('HOST CREACION', default="", max_length=128, editable=False, null=True, blank=True)
  update_ip_addr  = models.CharField('IP MODIFICACION', default="", max_length=128, editable=False, null=True, blank=True)
  update_hostname = models.CharField('HOST MODIFICACION', default="", max_length=128, editable=False, null=True, blank=True)
  create_mobile   = models.BooleanField('CREADO POR MOVIL', default=True, editable=False, null=False, blank=False)
  update_mobile   = models.BooleanField('MODIFICADO POR MOVIL', default=True, editable=False, null=False, blank=False)

  class Meta:
    abstract =  True
    indexes  = [
                models.Index(fields=['create_date', 'create_user']),
                models.Index(fields=['create_user', 'create_date']),
               ]

  @classmethod
  def actives(self):
    return self.objects.filter(status=True)

  @classmethod
  def inactives(self):
    return self.objects.filter(status=False)

