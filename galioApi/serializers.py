from rest_framework import serializers
from tiendaApp.models import Computador, Venta
from bodegaApp.models import Figura3D


# --- MANTENEDOR 1: COMPUTADORES ---
class ComputadorAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Computador
        fields = '__all__'


class ComputadorPublicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Computador
        # Si tienes un campo financiero/sensible (ej. 'precio_costo'), ponlo aquí:
        exclude = ['precio']


# --- MANTENEDOR 2: FIGURAS 3D ---
class Figura3DAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Figura3D
        fields = '__all__'


class Figura3DPublicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Figura3D
        exclude = ['precio']


# --- TRANSACCIÓN: VENTAS ---
class VentaAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venta
        fields = '__all__'


class VentaPublicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venta
        # Pon aquí los campos privados del cliente de tu modelo Venta
        # Ejemplo: exclude = ['rut_cliente', 'correo_cliente', 'telefono_cliente']
        exclude = ['vendedor']