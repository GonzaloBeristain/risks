from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from risks.pagination import SmallMediumPagination
from rest_framework.permissions import IsAuthenticated

class AbstractViewSet(viewsets.ModelViewSet):
    pagination_class = SmallMediumPagination
    #permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return self.queryset.filter(is_deleted=False).order_by('pk')

    @action(detail=True, methods=['DELETE'])
    def logic_delete(self, request, pk=None):
        instance = self.get_object()
        instance.is_deleted = True
        instance.save()

        # Cuando se borra el riesgo, se borran los controles asociados
        if hasattr(instance, "controles"):
            instance.controles.update(is_deleted=True)

        return Response(None, status=status.HTTP_204_NO_CONTENT)