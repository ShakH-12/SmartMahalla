from apps.mahalla.models import AholiVaBandlik, InfratuzulmaTaxlili
from apps.mahalla.serializers import AholiVaBandlikSerializer, InfratuzulmaTaxliliSerializer
from decouple import config

import requests
import json

body = {"aholivabandlik": [AholiVaBandlikSerializer(i).data for i in AholiVaBandlik.objects.all()], "infratuzulma": [InfratuzulmaTaxliliSerializer(i).data for i in InfratuzulmaTaxlili.objects.all()]}
key = config('API_KEY')

