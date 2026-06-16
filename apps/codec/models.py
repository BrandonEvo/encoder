from django.db import models
from apps.main.models import BaseTable


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Catalogo para entidades municipales
'''
class entidad_municipal(BaseTable):
  descripcion = models.CharField('DESCRIPCION', max_length=128, blank=True, null=True)
  abreviatura = models.CharField('ABREVIATURA', max_length=8  , null=True , blank=True)

  class Meta:
    verbose_name        = 'ENTIDAD MUNICIPAL'
    verbose_name_plural = verbose_name

  def __str__(self):
    return self.abreviatura


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Catalogo de disciplinas de una entidad municipal
'''
class disciplina(BaseTable):
  descripcion       = models.CharField('DESCRIPCION', max_length=256, blank=True, null=True)
  entidad_municipal = models.ForeignKey(entidad_municipal, verbose_name="ENTIDAD MUNICIPAL", on_delete=models.SET_NULL, null=True, blank=True)
  codigo            = models.CharField('CODIGO', max_length=8, null=False, blank=False)

  class Meta:
    verbose_name        = 'DISCIPLINA'
    verbose_name_plural = verbose_name

  def __str__(self):
    entidad_municipal = str(self.entidad_municipal) if self.entidad_municipal is not None else "Sin entidad municipal"
    descripcion       = str(self.descripcion)       if self.descripcion       is not None else "Sin descripción"

    return f"{entidad_municipal} - {descripcion}"


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Catalogo de niveles para una disciplina
'''
class nivel_disciplina(BaseTable):
  descripcion = models.CharField('DESCRIPCION', max_length=256, blank=True, null=True)
  disciplina  = models.ForeignKey(disciplina, verbose_name="DISCIPLINA", on_delete=models.SET_NULL, null=True, blank=True)
  codigo      = models.CharField('CODIGO', max_length=4, null=False, blank=False)

  class Meta:
    verbose_name        = 'NIVEL DE DISCIPLINA'
    verbose_name_plural = verbose_name

  def __str__(self):
    disciplina  = str(self.disciplina)  if self.disciplina  is not None else "Sin disciplina"
    descripcion = str(self.descripcion) if self.descripcion is not None else "Sin descripción"

    return f"{disciplina} - {descripcion}"


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Maestro para generación de tokens
'''
class mae_token(BaseTable):
  desarrolladora  = models.CharField('DESARROLLADORA', max_length=128, blank=True , null=True)
  nombre_proyecto = models.CharField('PROYECTO'      , max_length=128, blank=False, null=False)
  sectorizacion   = models.CharField('SECTORIZACION' , max_length=128, blank=True , null=True)
  expediente      = models.CharField('EXPEDIENTE'    , max_length=10 , blank=True , null=True)
  originador      = models.CharField('ORIGINADOR'    , max_length=6  , blank=False, null=False)
  abreviatura     = models.CharField('ABREVIATURA'   , max_length=5  , blank=True , null=True)

  class Meta:
    verbose_name        = 'MAESTRO TOKEN'
    verbose_name_plural = verbose_name

  def __str__(self):
    return self.desarrolladora


'''
@author  : Brandon Paredes
@contact : bparedes@muniguate.com
@license : http://opensource.org/licenses/MIT  MIT License
@version : 1.0.a
@desc    : Detalle para generación de tokens
'''
class det_token(BaseTable):
  mae_token         = models.ForeignKey(mae_token        , verbose_name="MAE TOKEN", on_delete=models.SET_NULL, null=True, blank=True)
  nombre_proyecto   = models.CharField('PROYECTO'        , max_length=5  , blank=True, null=True)
  ciclo_vida        = models.CharField('CICLO VIDA'      , max_length=4  , blank=True, null=True)
  sectorizacion     = models.CharField('SECTORIZACION'   , max_length=8  , blank=True, null=True)
  nivel_disciplina  = models.ForeignKey(nivel_disciplina , verbose_name="NIVEL DISCIPLINA", on_delete=models.SET_NULL, null=True, blank=True)
  tipo              = models.CharField('TIPO'            , max_length=8  , blank=True, null=True)
  nivel_piso        = models.CharField('NIVEL PISO'      , max_length=5  , blank=True, null=True)
  correlativo       = models.CharField('CORRELATIVO'     , max_length=5  , blank=True, null=True)
  descripcion       = models.CharField('DESCRIPCION'     , max_length=128, blank=True, null=True)
  estado            = models.CharField('ESTADO'          , max_length=4  , blank=True, null=True)
  version           = models.CharField('VERSION'         , max_length=5  , blank=True, null=True)
  token             = models.CharField('TOKEN'           , max_length=256, blank=True, null=True)

  class Meta:
    verbose_name        = 'DETALLE TOKEN'
    verbose_name_plural = verbose_name

  def __str__(self):
    return self.nombre_proyecto
