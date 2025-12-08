from django.db import models # Importa el módulo base de modelos de Django.
from django.contrib.auth.models import User # Importa el modelo de Usuario predeterminado de Django.

# Modelo 1: Categoría (Para clasificar productos)
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True) # Campo de texto para el nombre, debe ser único.
    descripcion = models.TextField(blank=True, null=True) # Campo de texto largo, opcional (puede ser vacío o nulo en DB).

    def __str__(self):
        return self.nombre # Representación en string del objeto.

# Modelo 2: Proveedor
class Proveedor(models.Model):
    nombre = models.CharField(max_length=150) # Nombre del proveedor.
    contacto = models.CharField(max_length=100, blank=True) # Nombre del contacto, opcional.
    telefono = models.CharField(max_length=15, blank=True) # Número de teléfono, opcional.

    def __str__(self):
        return self.nombre # Representación en string del objeto.

# Modelo 3: Producto
class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2) # Campo decimal para el precio (máx. 10 dígitos, 2 decimales).
    stock = models.IntegerField(default=0) # Cantidad en inventario, valor predeterminado 0.
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE) # Relación uno a muchos con Categoria (si se borra la categoría, se borran los productos).
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, blank=True) # Relación con Proveedor (opcional, si se borra el proveedor, se establece a NULL).
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='productos_creados') # Usuario que creó el producto (opcional, si se borra el usuario, se establece a NULL).
    fecha_creacion = models.DateTimeField(auto_now_add=True) # Fecha y hora de creación (se establece automáticamente al crear).
    activo = models.BooleanField(default=True) # Campo booleano para eliminación lógica (determina si está activo o desactivado).

    def __str__(self):
        return self.nombre # Representación en string del objeto.

# Modelo 4: Cliente
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=191, blank=True)
    telefono = models.CharField(max_length=15, blank=True)
    email = models.EmailField(unique=True) # Dirección de correo, debe ser única.

    def __str__(self):
        return self.nombre # Representación en string del objeto.

# Modelo 5: Venta (Transacción)
class Venta(models.Model):
    fecha_venta = models.DateTimeField(auto_now_add=True) # Fecha y hora de la venta.
    total = models.DecimalField(max_digits=10, decimal_places=2) # Total de la venta.
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True) # Cliente asociado (opcional, SET_NULL al eliminar cliente).
    vendido_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True) # Usuario que realizó la venta (opcional, SET_NULL al eliminar usuario).

    def __str__(self):
        return f"Venta #{self.id} - Total: {self.total}" # Representación en string con ID y total.