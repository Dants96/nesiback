from django.db import connection
from wsgiref.util import request_uri
from django.views import View
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
class MsmView(View):
    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, tipo=None):

        try:
            jsData = json.loads(request.body)
            tipoID = jsData['tipo']
            numIdentificacion = jsData['identificacion']
            txtMensaje = jsData['sms']

            queryPacienteInfo = """SELECT COALESCE(nombre1, '') || COALESCE(' ' || paciente.nombre2, '') || COALESCE(' ' || paciente.apellido1, '') ||
                    COALESCE(' ' || paciente.apellido2, '') nombre,
                    tipo_id tipo_id,
                    identificacion identificacion,
                    telefono telefono
                FROM hc.paciente
                WHERE tipo_id = '{0}'
                AND identificacion = '{1}';
            """.format(tipoID, numIdentificacion)

            print(queryPacienteInfo)

            #with connection.cursor() as cursor:
            #   cursor.execute()

        except:
            return JsonResponse({"message": "ERROR, no se envio el mensaje de texto"})    
            

        return JsonResponse({"msm": "hi {0}".format(numIdentificacion)})

    def get(self, request):
        return JsonResponse({"message": "Usar metodo POST para enviar mensaje de texto."})    