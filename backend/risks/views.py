from .models import User, Riesgo, Control
from .serializers import UserSerializer, RiesgoDetailSerializer, RiesgoListSerializer, ControlSerializer
from libs.abstract_viewset import AbstractViewSet

class UserViewSet(AbstractViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class RiesgoViewSet(AbstractViewSet):
    queryset = Riesgo.objects.all()

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return RiesgoDetailSerializer
        return RiesgoListSerializer

class ControlViewSet(AbstractViewSet):
    queryset = Control.objects.all()
    serializer_class = ControlSerializer

    def get_queryset(self):
        queryset = super().get_queryset()  
        riesgo_id = self.request.query_params.get("riesgo")
        if riesgo_id:
            queryset = queryset.filter(riesgo_id=riesgo_id)
        return queryset