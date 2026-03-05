from rest_framework import viewsets
from api_telemetria import models
from api_telemetria.api import serializers
from drf_yasg.utils import swagger_auto_schema

class MarcaViewSet(viewsets.ModelViewSet):
    queryset = models.Marca.objects.all()
    serializer_class = serializers.MarcaSerializer
    @swagger_auto_schema(
    operation_description="Retorna todas as informações de tipo de marcas",
    response={200: serializers.MarcaSerializer(many=True)}
)
    def list(self, request, *args, **kwargs):
     return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Cria um novo registro de marca",
    response={201: serializers.MarcaSerializer(many=True)}
)
    def create(self, request, *args, **kwargs):
     return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Retorna o registro de marca conforme ID informado",
    response={200: serializers.MarcaSerializer(many=True)}
)
    def retrieve(self, request, *args, **kwargs):
     return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Altera a marca conforme dados passados, para o ID informado",
    response={200: serializers.MarcaSerializer(many=True)}
)
    def update(self, request, *args, **kwargs):
     return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Apaga o registro de marca conforme ID informado",
    response={200: serializers.MarcaSerializer(many=True)}
)
    def destroy(self, request, *args, **kwargs):
     return super().destroy(request, *args, **kwargs)

class ModeloViewSet(viewsets.ModelViewSet):
    queryset = models.Modelo.objects.all()
    serializer_class = serializers.ModeloSerializer
    @swagger_auto_schema(
    operation_description="Retorna todas as informações de tipo de modelos",
    response={200: serializers.ModeloSerializer(many=True)}
)
    def list(self, request, *args, **kwargs):
     return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Cria um novo registro de modelo",
    response={201: serializers.ModeloSerializer(many=True)}
)
    def create(self, request, *args, **kwargs):
     return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Retorna o registro de modelo conforme ID informado",
    response={200: serializers.ModeloSerializer(many=True)}
)
    def retrieve(self, request, *args, **kwargs):
      return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Altera o modelo conforme dados passados, para o ID informado",
    response={200: serializers.ModeloSerializer(many=True)}
)
    def update(self, request, *args, **kwargs):
     return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Apaga o registro de modelo conforme ID informado",
    response={200: serializers.ModeloSerializer(many=True)}
)
    def destroy(self, request, *args, **kwargs):
     return super().destroy(request, *args, **kwargs)

class VeiculoViewSet(viewsets.ModelViewSet):
    queryset = models.Veiculo.objects.all()
    serializer_class = serializers.VeiculoSerializer
    @swagger_auto_schema(
    operation_description="Retorna todas as informações de tipo de veículos",
    response={200: serializers.VeiculoSerializer(many=True)}
)
    def list(self, request, *args, **kwargs):
     return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Cria um novo registro de veículo",
    response={201: serializers.VeiculoSerializer(many=True)}
)
    def create(self, request, *args, **kwargs):
     return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Retorna o registro de veículo conforme ID informado",
    response={200: serializers.VeiculoSerializer(many=True)}
)
    def retrieve(self, request, *args, **kwargs):
     return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Altera o veículo conforme dados passados, para o ID informado",
    response={200: serializers.VeiculoSerializer(many=True)}
)
    def update(self, request, *args, **kwargs):
      return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Apaga o registro de veículo conforme ID informado",
    response={200: serializers.VeiculoSerializer(many=True)}
)
    def destroy(self, request, *args, **kwargs):
     return super().destroy(request, *args, **kwargs)

class UnidadeMedidaViewSet(viewsets.ModelViewSet):
    queryset = models.UnidadeMedida.objects.all()
    serializer_class = serializers.UnidadeMedidaSerializer
    @swagger_auto_schema(
    operation_description="Retorna todas as informações de tipo de unidades de medida",
    response={200: serializers.UnidadeMedidaSerializer(many=True)}
)
    def list(self, request, *args, **kwargs):
     return super().list(request, *args, **kwargs)

     
    @swagger_auto_schema(
     operation_description="Cria um novo registro de unidade de medida",
     response={201: serializers.UnidadeMedidaSerializer(many=True)})

    def create(self, request, *args, **kwargs):
     return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Retorna o registro de unidade de medida conforme ID informado",
    response={200: serializers.UnidadeMedidaSerializer(many=True)})

    def retrieve(self, request, *args, **kwargs):
     return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Altera a unidade de medida conforme dados passados, para o ID informado",
    response={200: serializers.UnidadeMedidaSerializer(many=True)})

    def update(self, request, *args, **kwargs):
     return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Apaga o registro de unidade de medida conforme ID informado",
    response={200: serializers.UnidadeMedidaSerializer(many=True)}
)
    def destroy(self, request, *args, **kwargs):
     return super().destroy(request, *args, **kwargs)

class MedicaoViewSet(viewsets.ModelViewSet):
    queryset = models.Medicao.objects.all()
    serializer_class = serializers.MedicaoSerializer
    @swagger_auto_schema(
        operation_description="Retorna todas as informações de tipo de medições",
        response={200: serializers.MedicaoSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
     return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Cria um novo registro de tipo de medição",
        response={2001: serializers.MedicaoSerializer(many=True)}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_description="Retorna o registro de tipo medição confrome ID informado",
        response={200: serializers.MedicaoSerializer(many=True)}
     )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Altera o tipo de medição conforme dados passados, para o ID informado",
        response={200: serializers.MedicaoSerializer(many=True)}
     )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description="Apaga o registro de tipo de medição conforme ID informado",
        response={200: serializers.MedicaoSerializer(many=True)}
     )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
    
class MedicaoVeiculoViewSet(viewsets.ModelViewSet):
    queryset = models.MedicaoVeiculo.objects.all()
    serializer_class = serializers.MedicaoVeiculoSerializer
    
    @swagger_auto_schema(
    operation_description="Retorna todas as informações de tipo de medições de veículos",
    response={200: serializers.MedicaoVeiculoSerializer(many=True)}
)
    def list(self, request, *args, **kwargs):
     return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Cria um novo registro de medição de veículo",
    response={201: serializers.MedicaoVeiculoSerializer(many=True)}
)
    def create(self, request, *args, **kwargs):
     return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
    operation_description="Retorna o registro de medição de veículo conforme ID informado",
    response={200: serializers.MedicaoVeiculoSerializer(many=True)}
)
    def retrieve(self, request, *args, **kwargs):
     return super().retrieve(request, *args, **kwargs)


    @swagger_auto_schema(
    operation_description="Altera a medição de veículo conforme dados passados, para o ID informado",
    response={200: serializers.MedicaoVeiculoSerializer(many=True)}
)
    def update(self, request, *args, **kwargs):
     return super().update(request, *args, **kwargs)


    @swagger_auto_schema(
    operation_description="Apaga o registro de medição de veículo conforme ID informado",
    response={200: serializers.MedicaoVeiculoSerializer(many=True)}
)
    def destroy(self, request, *args, **kwargs):
     return super().destroy(request, *args, **kwargs)