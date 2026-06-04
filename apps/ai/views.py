from google.genai.errors import ClientError, ServerError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, response
from utils import ai

from apps.mahalla.models import AholiVaBandlik, InfratuzulmaTaxlili
from apps.mahalla.serializers import AholiVaBandlikSerializer, InfratuzulmaTaxliliSerializer

import json


class AIAdviceAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):

        print(request.GET)

        avb = AholiVaBandlikSerializer(AholiVaBandlik.objects.all(), many=True).data
        infra = InfratuzulmaTaxliliSerializer(InfratuzulmaTaxlili.objects.all(), many=True).data
        try:
            data = ai.ask_analysis(avb, infra).replace("```json", "").replace("```", "")
            return Response(json.loads(data))
        except ClientError as e:
            return Response({"error": e.message}, status=e.response.status_code)

        except ServerError as e:
            return Response({"error": e.message}, status=e.response.status_code)
        except Exception as e:
            return Response({"error": str(e)}, status=500)