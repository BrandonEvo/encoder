from django.template.loader import render_to_string
from django.http import JsonResponse # Devolver respuesta html en formato JSON
from apps.codec.models import *      # Modelos
from apps.main.constant import *     # Constantes
from django.db import DatabaseError  # Errores de base de datos
import re                            # Análizar expresiones regulares

class codecs:
    def __init__(self, request) -> None:
        self.__request = request

    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Mostrar los elementos para el formulario con un html
    '''
    def loadForm(self):
        html = {}
        entidades = entidad_municipal.objects.filter(status=True)

        for entidad in entidades:
            entidad.descripcion = entidad.descripcion.capitalize()

        html = render_to_string('html/form-box.html', {'entidades':entidades})
        return JsonResponse({'html': html})

    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Mostrar formulario
    '''
    def validateToken(self):
        html = {'code':200}

        desarrolladora = self.__request.POST.get('desarrolladora', BLANK)
        proyecto       = self.__request.POST.get('proyecto'      , BLANK)
        originador     = self.__request.POST.get('originador'    , BLANK)
        sectorizacion  = self.__request.POST.get('sectorizacion' , BLANK)
        entidad        = self.__request.POST.get('entidad'       , BLANK)
        npiso          = self.__request.POST.get('npiso'         , BLANK)
        expediente     = self.__request.POST.get('expediente'    , BLANK)
        disciplina     = self.__request.POST.get('disciplina'    , BLANK)
        ndisciplina    = self.__request.POST.get('ndisciplina'   , BLANK)
        correlativo    = self.__request.POST.get('correlativo'   , BLANK)
        descripcion    = self.__request.POST.get('descripcion'   , BLANK)
        estado         = self.__request.POST.get('estado'        , BLANK)
        version        = self.__request.POST.get('version'       , BLANK)

        validaciones = {
            'desarrolladora': {'mensaje': 'Debe ingresar el nombre de la desarrolladora', 'max_caracteres': 128},
            'proyecto'      : {'mensaje': 'Debe ingresar el proyecto'                   , 'max_caracteres': 128},
            'originador'    : {'mensaje': 'Debe ingresar el originador'                 , 'max_caracteres': 6, 'solo_numeros': True},
            'sectorizacion' : {'mensaje': 'Debe ingresar la sectorización'               },
            'expediente'    : {'mensaje': 'Debe ingresar el expediente'                 , 'longitud': 10},
            'entidad'       : {'mensaje': 'Debe seleccionar una entidad municipal'       , 'seleccion_default': True},
            'disciplina'    : {'mensaje': 'Debe seleccionar una disciplina'              , 'seleccion_default': True},
            'ndisciplina'   : {'mensaje': 'Debe seleccionar un nivel de disciplina'      , 'seleccion_default': True},
            'correlativo'   : {'mensaje': 'Debe ingresar el correlativo'                 },
            'npiso'         : {'mensaje': 'Debe ingresar información en nivel de piso'   },
            'descripcion'   : {'mensaje': 'Debe ingresar la descripción'                , 'max_caracteres': 128},
            'estado'        : {'mensaje': 'Debe ingresar el estado'                     , 'max_caracteres': 4},
            'version'       : {'mensaje': 'Debe ingresar la versión'                    , 'max_caracteres': 5, 'alfanumerico': True}
        }

        nombres = {
            'desarrolladora': 'desarrolladora',
            'proyecto'      : 'proyecto',
            'originador'    : 'originador',
            'sectorizacion' : 'sectorización',
            'entidad'       : 'entidad municipal',
            'npiso'         : 'nivel de piso',
            'expediente'    : 'expediente',
            'disciplina'    : 'disciplina',
            'ndisciplina'   : 'nivel de disciplina',
            'correlativo'   : 'correlativo',
            'descripcion'   : 'descripción',
            'estado'        : 'estado',
            'version'       : 'versión'
        }

        for campo, reglas in validaciones.items():
            valor  = self.__request.POST.get(campo, BLANK)
            nombre = nombres.get(campo, campo)

            if not valor:
                html['code'] = 400
                html['msg'] = reglas['mensaje']
                break
            elif 'max_caracteres' in reglas and len(valor) > reglas['max_caracteres']:
                html['code'] = 400
                html['msg'] = f"El campo {nombre} excede el máximo de caracteres permitidos ({reglas['max_caracteres']})"
                break
            elif 'longitud' in reglas and len(valor) != reglas['longitud']:
                html['code'] = 400
                html['msg'] = f"El campo {nombre} debe tener {reglas['longitud']} caracteres"
                break
            elif 'solo_numeros' in reglas and not valor.isdigit():
                html['code'] = 400
                html['msg'] = f"El campo {nombre} solo puede contener números"
                break
            elif 'alfanumerico' in reglas and not valor.isalnum():
                html['code'] = 400
                html['msg'] = f"El campo {nombre} solo puede contener letras y números"
                break
            elif 'seleccion_default' in reglas and valor == '0':
                html['code'] = 400
                html['msg'] = f"Debe seleccionar una opción en el campo {nombre}"
                break

        html['inf'] = {
            'des': desarrolladora,
            'ori': originador,
            'pro': proyecto,
            'sec': sectorizacion,
            'ent': entidad,
            'npi': npiso,
            'exp': expediente,
            'dis': disciplina,
            'ndi': ndisciplina,
            'cor': correlativo,
            'dsc': descripcion,
            'est': estado,
            'ver': version
        }

        return JsonResponse(html)


    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Mostrar formulario
    '''
    def generateToken(self):
        html = {}

        idesarrolladora = self.__request.POST.get('des', BLANK)
        iproyecto       = self.__request.POST.get('pro', BLANK)
        ioriginador     = self.__request.POST.get('ori', BLANK)
        isectorizacion  = self.__request.POST.get('sec', BLANK)
        ientidad        = self.__request.POST.get('ent', BLANK)
        inpiso          = self.__request.POST.get('npi', BLANK)
        iexpediente     = self.__request.POST.get('exp', BLANK)
        idisciplina     = self.__request.POST.get('dis', BLANK)
        indisciplina    = self.__request.POST.get('ndi', BLANK)
        icorrelativo    = self.__request.POST.get('cor', BLANK)
        idescripcion    = self.__request.POST.get('dsc', BLANK)
        iestado         = self.__request.POST.get('est', BLANK)
        iversion        = self.__request.POST.get('ver', BLANK)

        def_desarrolladora = 'DESARROLLADORA'
        def_proyecto       = 'PROYECTO'
        def_originador     = '01'
        def_sectorizacion  = '1'
        def_entidad        = '1'
        def_npiso          = '01'
        def_expediente     = '0000000000'
        def_disciplina     = '01PG'
        def_ndisciplina    = '01'
        def_correlativo    = '001'
        def_descripcion    = 'PLANOS'
        def_estado         = 'S2'
        def_version        = 'V01'

        mascara       = '{PROYECTO}-{CICLO}-{ORIGINADOR}-{SECTORIZACION}-{ENTIDAD}-{TIPO}-{NIVEL}-{CORRELATIVO}-{DESCRIPCION}-{ESTADO}-{VERSION}'
        obj_disc      = disciplina.objects.get(id=idisciplina)
        obj_nivel     = nivel_disciplina.objects.get(id=indisciplina)
        entidad_obj   = entidad_municipal.objects.get(id=ientidad)

        proyecto      = self.f_proyecto(idesarrolladora, iproyecto, isectorizacion, iexpediente, ioriginador)      if iproyecto      else def_proyecto
        ciclo         = 'PL'
        originador    = ioriginador                                  if ioriginador    else def_originador
        sectorizacion = self.f_sectorizacion(isectorizacion).upper() if isectorizacion else def_sectorizacion
        entidad       = entidad_obj.abreviatura
        tipo          = obj_disc.codigo+obj_nivel.codigo
        nivel         = inpiso.upper()                               if inpiso         else def_npiso
        correlativo   = str(icorrelativo).zfill(3)                   if icorrelativo   else def_correlativo
        descripcion   = idescripcion.replace(' ', '').lower()        if idescripcion   else def_descripcion
        estado        = iestado.upper()                              if iestado        else def_estado
        version       = iversion.upper()                             if iversion       else def_version

        valores = {
            'PROYECTO'      : proyecto,
            'CICLO'         : ciclo,
            'ORIGINADOR'    : originador,
            'SECTORIZACION' : sectorizacion,
            'ENTIDAD'       : entidad,
            'TIPO'          : tipo,
            'NIVEL'         : nivel,
            'CORRELATIVO'   : correlativo,
            'DESCRIPCION'   : descripcion.upper(),
            'ESTADO'        : estado,
            'VERSION'       : version
        }

        variables = re.findall(r'\{(.*?)\}', mascara)

        token = mascara
        for variable in variables:
            if variable in valores:
                token = token.replace(f"{{{variable}}}", str(valores[variable]))

        data = {'token':token}
        html = render_to_string('html/token-box.html', data)

        return JsonResponse({'html': html})


    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Valida si ya existe la combinación entre proyecto y originador. Si no existe genera nueva abreviatura de proyecto
    '''
    def f_proyecto(self, desarrolladora, proyecto, sectorizacion, expediente, originador):
        abreviatura_propuesta = proyecto[:3].upper()

        # Buscar si ya existe una abreviatura igual en la tabla mae_token
        abreviaturas_existentes = mae_token.objects.filter(abreviatura=abreviatura_propuesta).values_list('abreviatura', flat=True)
        if abreviaturas_existentes: print('abreviaturas iguales: \n', abreviaturas_existentes)

        # Buscar si ya existe una combinación de proyecto y originador igual en la tabla mae_token
        combinacion_existe = mae_token.objects.filter(abreviatura=abreviatura_propuesta, originador=originador).exists()
        if combinacion_existe : print('combinacion existente: \n', combinacion_existe)

        if abreviaturas_existentes and combinacion_existe:
            # Si ya existe una abreviatura y la combinación de abreviatura y originador / Se están generando tokens de uno ya existente
            abreviatura = abreviaturas_existentes[0]
            print('abreviatura y originador ya existente: \n', abreviatura)

        elif abreviaturas_existentes:
            # Si ya existe una abreviatura igual pero no combinación dar abreviatura +1
            ultimo_digito = max([int(abr[-1]) for abr in abreviaturas_existentes if abr[-1].isdigit()] or [0])
            abreviatura = abreviatura_propuesta + str(ultimo_digito + 1)

            print('se genero nueva abreviatura +1: \n', abreviatura)

            nuevo_proyecto = mae_token(
                            desarrolladora  = desarrolladora.upper(),
                            nombre_proyecto = proyecto.upper(),
                            sectorizacion   = sectorizacion.upper(),
                            expediente      = expediente,
                            originador      = originador,
                            abreviatura     = abreviatura
                            )
            nuevo_proyecto.save()

        else:
            # Si no existe una abreviatura igual, utilizar la propuesta
            abreviatura = abreviatura_propuesta
            print('se genero nueva abreviatura : \n', abreviatura)

            nuevo_proyecto = mae_token(
                            desarrolladora  = desarrolladora.upper(),
                            nombre_proyecto = proyecto.upper(),
                            sectorizacion   = sectorizacion.upper(),
                            expediente      = expediente,
                            originador      = originador,
                            abreviatura     = abreviatura
                            )
            nuevo_proyecto.save()

        return abreviatura


    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Extrae el primer carácter de las primeras 4 palabras del texto enviado
    '''
    def f_sectorizacion(self, sectorizacion):
        # Dividir la sectorizacion en palabras
        palabras = sectorizacion.split()

        # Inicializar una lista para almacenar los primeros caracteres de las palabras
        acronimos = []

        # Iterar sobre las cuatro primeras palabras y obtener su primer carácter
        for palabra in palabras[:4]:
            acronimos.append(palabra[0])

        # Convertir la lista de acrónimos en una cadena y devolverla
        return ''.join(acronimos)


    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Obtener disciplinas de una entidad
    '''
    def getDisciplinas(self):
        data       = {}
        entidad_id = self.__request.POST.get('entidad_id', None)

        if entidad_id is not None:
            disciplinas      = disciplina.objects.filter(entidad_municipal_id=entidad_id, status=True)
            disciplinas_list = list(disciplinas.values('id', 'descripcion'))

            for dic in disciplinas_list:
                dic['descripcion'] = dic['descripcion'].capitalize()

            disciplinas_list.insert(0, {'id': 0, 'descripcion': 'Disciplina'})
            data['html'] = disciplinas_list

        return JsonResponse(data)


    '''
    @author  : Brandon Paredes
    @contact : bparedes@muniguate.com
    @desc    : Obtener niveles de una disciplina
    '''
    def getNdisciplinas(self):
        data = {}
        disciplina_id = self.__request.POST.get('disciplina_id', None)

        if disciplina_id is not None:
            niveles      = nivel_disciplina.objects.filter(disciplina=disciplina_id, status=True)
            niveles_list = list(niveles.values('id', 'descripcion'))

            # Formatear las descripciones
            for nivel in niveles_list:
                nivel['descripcion'] = nivel['descripcion'].capitalize()

            niveles_list.insert(0, {'id':0, 'descripcion':'Nivel de disciplina'})
            data['html'] = niveles_list

        return JsonResponse(data)