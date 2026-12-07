from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema

from tiendaApp.models import Computador, Venta
from bodegaApp.models import Figura3D
from .serializers import (
    ComputadorAdminSerializer, ComputadorPublicoSerializer,
    Figura3DAdminSerializer, Figura3DPublicoSerializer,
    VentaAdminSerializer, VentaPublicoSerializer
)


def es_administrador(user):
    return user.is_superuser or user.is_staff or user.groups.filter(name='Administrador').exists()


# ==========================================================
# 1. MANTENEDOR COMPUTADORES
# ==========================================================
@extend_schema(
    tags=['Mantenedor 1 - Computadores'],
    summary='Listar o registrar computadores',
    description='GET retorna todos los computadores (filtrando campos según rol). POST crea uno nuevo (solo Administrador).',
    request=ComputadorAdminSerializer,
    responses=ComputadorAdminSerializer,
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def computador_lista(request):
    admin = es_administrador(request.user)
    SerializerClass = ComputadorAdminSerializer if admin else ComputadorPublicoSerializer

    if request.method == 'GET':
        computadores = Computador.objects.all()
        serializer = SerializerClass(computadores, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        if not admin:
            return Response(
                {'detail': 'Acceso denegado. Solo el perfil Administrador puede registrar computadores.'},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer = ComputadorAdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Mantenedor 1 - Computadores'],
    summary='Consultar, actualizar o eliminar un computador por ID',
    request=ComputadorAdminSerializer,
    responses=ComputadorAdminSerializer,
)
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def computador_detalle(request, pk):
    try:
        computador = Computador.objects.get(pk=pk)
    except Computador.DoesNotExist:
        return Response({'detail': 'Computador no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

    admin = es_administrador(request.user)
    SerializerClass = ComputadorAdminSerializer if admin else ComputadorPublicoSerializer

    if request.method == 'GET':
        serializer = SerializerClass(computador)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if not admin:
        return Response(
            {'detail': 'Acceso denegado. Se requiere rol Administrador para modificar o eliminar.'},
            status=status.HTTP_403_FORBIDDEN
        )

    if request.method == 'PUT':
        serializer = ComputadorAdminSerializer(computador, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        computador.delete()
        return Response({'detail': 'Computador eliminado correctamente.'}, status=status.HTTP_204_NO_CONTENT)


# ==========================================================
# 2. MANTENEDOR FIGURAS 3D
# ==========================================================
@extend_schema(
    tags=['Mantenedor 2 - Figuras 3D'],
    summary='Listar o registrar figuras 3D',
    request=Figura3DAdminSerializer,
    responses=Figura3DAdminSerializer,
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def figura_lista(request):
    admin = es_administrador(request.user)
    SerializerClass = Figura3DAdminSerializer if admin else Figura3DPublicoSerializer

    if request.method == 'GET':
        figuras = Figura3D.objects.all()
        serializer = SerializerClass(figuras, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        if not admin:
            return Response(
                {'detail': 'Acceso denegado. Solo el perfil Administrador puede registrar figuras.'},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer = Figura3DAdminSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Mantenedor 2 - Figuras 3D'],
    summary='Consultar, actualizar o eliminar una figura 3D por ID',
    request=Figura3DAdminSerializer,
    responses=Figura3DAdminSerializer,
)
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def figura_detalle(request, pk):
    try:
        figura = Figura3D.objects.get(pk=pk)
    except Figura3D.DoesNotExist:
        return Response({'detail': 'Figura 3D no encontrada.'}, status=status.HTTP_404_NOT_FOUND)

    admin = es_administrador(request.user)
    SerializerClass = Figura3DAdminSerializer if admin else Figura3DPublicoSerializer

    if request.method == 'GET':
        serializer = SerializerClass(figura)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if not admin:
        return Response(
            {'detail': 'Acceso denegado. Se requiere rol Administrador para modificar o eliminar.'},
            status=status.HTTP_403_FORBIDDEN
        )

    if request.method == 'PUT':
        serializer = Figura3DAdminSerializer(figura, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        figura.delete()
        return Response({'detail': 'Figura 3D eliminada correctamente.'}, status=status.HTTP_204_NO_CONTENT)


# ==========================================================
# 3. TRANSACCIÓN: VENTAS
# ==========================================================
@extend_schema(
    tags=['Transacción - Ventas'],
    summary='Listar o registrar ventas',
    description='Registra una venta asociando productos de los mantenedores y actualiza su estado a vendido.',
    request=VentaAdminSerializer,
    responses=VentaAdminSerializer,
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def venta_lista(request):
    admin = es_administrador(request.user)
    SerializerClass = VentaAdminSerializer if admin else VentaPublicoSerializer

    if request.method == 'GET':
        ventas = Venta.objects.all()
        serializer = SerializerClass(ventas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = VentaAdminSerializer(data=request.data)
        if serializer.is_valid():
            venta = serializer.save()
            if getattr(venta, 'computador', None):
                venta.computador.vendido = True
                venta.computador.save()
            if getattr(venta, 'figura', None):
                venta.figura.vendido = True
                venta.figura.save()
            return Response(SerializerClass(venta).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Transacción - Ventas'],
    summary='Consultar, modificar o anular una venta por ID',
    request=VentaAdminSerializer,
    responses=VentaAdminSerializer,
)
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def venta_detalle(request, pk):
    try:
        venta = Venta.objects.get(pk=pk)
    except Venta.DoesNotExist:
        return Response({'detail': 'Venta no encontrada.'}, status=status.HTTP_404_NOT_FOUND)

    admin = es_administrador(request.user)
    SerializerClass = VentaAdminSerializer if admin else VentaPublicoSerializer

    if request.method == 'GET':
        serializer = SerializerClass(venta)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if not admin:
        return Response(
            {'detail': 'Acceso denegado. Solo Administrador puede modificar o anular ventas.'},
            status=status.HTTP_403_FORBIDDEN
        )

    if request.method == 'PUT':
        serializer = VentaAdminSerializer(venta, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        venta.delete()
        return Response({'detail': 'Venta anulada y eliminada.'}, status=status.HTTP_204_NO_CONTENT)