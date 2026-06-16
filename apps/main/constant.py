CERO  = 0
BLANK = ''
SPACE = ' '
ON    = 1
OFF   = 0
DASH  = '-'
POINT = ','
DOT   = '.'
SLASH = '/'
PLUS  = '+'
LESS  = '-'
LEFT  = 'L'
RIGHT = 'R'
MES   = 'M'
ANIO  = 'A'
DIA   = 'D'

ERROR   = -1
SUCCESS = 1
WARNING = 2
INFO    = 3
PRIMARY = 4

EXP_EMAIL="^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$"
MONTH_LIST = [BLANK, 'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']
DAY_LIST   = ['DOM', 'LUN', 'MAR', 'MIE', 'JUE', 'VIE', 'SAB']


GROUP_IN  = 1
GROUP_OUT = 2

SERVICE = 1
PRODUCT = 2

LAP_NONE     = 0
LAP_MONTH    = 1
LAP_TRIMONTH = 2
LAP_ANUAL    = 3

LEV_GUEST     = 0
LEV_OPERATION = 1
LEV_ADMIN     = 2
LEV_SUDOERS   = 3

ORIGEN  = 1
DESTINO = 2

PORTRAIT  = 'portrait'
LANDSCAPE = 'landscape'

RESIZE_QUAD      = 0
RESIZE_WIDTH     = 1
RESIZE_HEIGHT    = 2
RESIZE_RECTANGLE = 3

INTEGER   = 'integer'
STRING    = 'string'
FLOAT     = 'float'
DATE      = 'date'
UPPERCASE = 'uppercase'
LOWERCASE = 'lowercase'

MNU_TITLE = 1
MNU_OPTION = 2
MNU_CATALOG = ((MNU_TITLE, 'TITULO'),(MNU_OPTION, 'OPCION'))

YESNO        = [(ON, 'SI')  , (OFF, 'NO')]
TRUEFALSE    = [(True, 'SI'),(False, 'NO')]