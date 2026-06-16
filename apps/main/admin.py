from django.contrib import admin
from apps.main.constant import *

admin.site.site_header = BLANK
admin.site.index_title = BLANK
admin.site.site_title  = BLANK

'''
  campos que aceptan click
'''
def linkFields(_list=[]):
  dev = ['id'] + _list

  return dev

'''
  Columnas que se despliegan
'''
def displayFields(_list=[]):
  dev = ['id', 'status'] + _list
  return dev

'''
  Columnas como filtro
'''
def filterFields(_list=[]):
  dev = ['status'] + _list
  return dev

'''
  Columnas solo lectura
'''
def readFields(_list=[]):
  dev = ['id', 'create_date', 'create_user', 'create_hostname', 'update_date', 'update_user', 'update_hostname'] + _list
  return dev

'''
  Columnas secciones del crud
'''
def fieldSet(_list=[], _set=[]):
  if len(_set) == CERO:
    _set = ['create_date', 'create_user', 'create_hostname', 'update_date', 'update_user', 'update_hostname']

  dev = (
    ('Datos del registro', {
        'fields': _list,
        'classes': ['wide', 'extrapretty'],
    }),
    ('Datos de Auditoria', {
      'fields': _set,
      'classes': ['collapse', 'wide', 'extrapretty'],
      }
    ),
  )
  return dev