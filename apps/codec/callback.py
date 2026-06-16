from django.views.decorators.csrf import csrf_exempt
from .libraries.codec import codecs


'''
@author  : Brandon Paredes
@desc    : Mostrar formulario
'''
@csrf_exempt
def loadFormC(_request):
    return codecs(_request).loadForm()


'''
@author  : Brandon Paredes
@desc    : Valida campos para generar el token
'''
@csrf_exempt
def validateTokenC(_request):
    return codecs(_request).validateToken()


'''
@author  : Brandon Paredes
@desc    : Genera Token
'''
@csrf_exempt
def generateTokenC(_request):
    return codecs(_request).generateToken()


'''
@author  : Brandon Paredes
@desc    : Obtiene el listado de disciplinas de una dependencia
'''
@csrf_exempt
def getDisciplinasC(_request):
    return codecs(_request).getDisciplinas()


'''
@author  : Brandon Paredes
@desc    : Obtener los niveles de las disciplinas
'''
@csrf_exempt
def getNdisciplinasC(_request):
    return codecs(_request).getNdisciplinas()

