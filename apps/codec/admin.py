from django.contrib import admin
from apps.main.admin import *
from .models import *


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Entidades municipales
'''
@admin.register(entidad_municipal)
class admin_entidad_municipal(admin.ModelAdmin):
  campos = ['descripcion', 'abreviatura']
  list_filter        = filterFields()
  list_display       = displayFields(campos)
  list_display_links = linkFields(campos)
  readonly_fields    = readFields()
  fieldsets          = fieldSet(list_display)
  date_hierarchy     = 'create_date'


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Disciplinas para planos
'''
@admin.register(disciplina)
class admin_disciplina(admin.ModelAdmin):
  campos = ['entidad_municipal', 'descripcion', 'codigo']
  list_filter        = filterFields()
  list_display       = displayFields(campos)
  list_display_links = linkFields(campos)
  readonly_fields    = readFields()
  fieldsets          = fieldSet(list_display)
  date_hierarchy     = 'create_date'


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Niveles de disciplinas para planos
'''
@admin.register(nivel_disciplina)
class admin_nivel_disciplina(admin.ModelAdmin):
  campos = ['disciplina', 'descripcion', 'codigo']
  list_filter        = filterFields()
  list_display       = displayFields(campos)
  list_display_links = linkFields(campos)
  readonly_fields    = readFields()
  fieldsets          = fieldSet(list_display)
  date_hierarchy     = 'create_date'


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Maestro para generación de tokens
'''
@admin.register(mae_token)
class admin_mae_token(admin.ModelAdmin):
  campos = ['desarrolladora', 'nombre_proyecto', 'originador', 'abreviatura', 'sectorizacion', 'expediente']
  list_filter        = filterFields()
  list_display       = displayFields(campos)
  list_display_links = linkFields(campos)
  readonly_fields    = readFields()
  fieldsets          = fieldSet(list_display)
  date_hierarchy     = 'create_date'


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Detalle para generación de tokens
'''
@admin.register(det_token)
class admin_det_token(admin.ModelAdmin):
  campos = ['mae_token', 'nombre_proyecto', 'ciclo_vida', 'sectorizacion', 'nivel_disciplina', 'tipo', 'nivel_piso', 'correlativo', 'descripcion', 'estado', 'version', 'token']
  list_filter        = filterFields()
  list_display       = displayFields(campos)
  list_display_links = linkFields(campos)
  readonly_fields    = readFields()
  fieldsets          = fieldSet(list_display)
  date_hierarchy     = 'create_date'
