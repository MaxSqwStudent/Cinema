from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Film
from .serializers import FilmSerializer, FilmSerializerDetail

@api_view(['GET'])
def film_list_api_view(request):
    # step 1: Collect Film (QuerySet)
    films = Film.objects.all()
    # step 2: Reformat QuerySer to list of dict (Serializer)
    data = FilmSerializer(films, many=True).data
    # step 3: return response (status, data)
    return Response(
        status=status.HTTP_200_OK,
        data=data # str, int, dict
    )

@api_view(['GET'])
def film_detail_api_view(request, id):
    try:
        film = Film.objects.get(id=id)
    except Film.DoesNotExist:
        return Response(
            status=status.HTTP_404_NOT_FOUND
        )

    data = FilmSerializerDetail(film, many=False).data
    return Response(
        status=status.HTTP_200_OK,
        data=data
    )