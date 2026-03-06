"""
Tablas Hash - Estructuras de Datos


Implementación de tabla hash con encadenamiento (chaining).

Complejidades (caso promedio):
- Inserción: O(1)
- Búsqueda: O(1)
- Eliminación: O(1)

Peor caso: O(n) cuando todas las claves colisionan.
"""


class HashTable:
    """
    Tabla Hash con encadenamiento para manejo de colisiones.
    
    Usa __hash__() de Python para hashear claves.
    """
    
    def __init__(self, capacidad=16, factor_carga_max=0.75):
        self.capacidad = capacidad
        self.factor_carga_max = factor_carga_max
        self.buckets = [[] for _ in range(capacidad)]
        self.tamano = 0
    
    def _hash(self, clave) -> int:
        """Calcular índice del bucket."""
        return hash(clave) % self.capacidad
    
    def _factor_carga(self) -> float:
        """Factor de carga actual."""
        return self.tamano / self.capacidad
    
    def _redimensionar(self):
        """Duplicar capacidad cuando factor de carga excede máximo."""
        buckets_viejos = self.buckets
        self.capacidad *= 2
        self.buckets = [[] for _ in range(self.capacidad)]
        self.tamano = 0
        
        for bucket in buckets_viejos:
            for clave, valor in bucket:
                self.insertar(clave, valor)
    
    def insertar(self, clave, valor):
        """
        Insertar o actualizar par clave-valor.
        
        Complejidad: O(1) amortizado.
        """
        # Redimensionar si es necesario
        if self._factor_carga() > self.factor_carga_max:
            self._redimensionar()
        
        indice = self._hash(clave)
        bucket = self.buckets[indice]
        
        # Buscar si la clave ya existe
        for i, (k, v) in enumerate(bucket):
            if k == clave:
                bucket[i] = (clave, valor)  # Actualizar
                return
        
        # Insertar nuevo
        bucket.append((clave, valor))
        self.tamano += 1
    
    def obtener(self, clave, default=None):
        """
        Obtener valor asociado a clave.
        
        Complejidad: O(1) promedio.
        """
        indice = self._hash(clave)
        bucket = self.buckets[indice]
        
        for k, v in bucket:
            if k == clave:
                return v
        
        return default
    
    def eliminar(self, clave) -> bool:
        """
        Eliminar par clave-valor.
        
        Complejidad: O(1) promedio.
        Retorna True si se eliminó, False si no existía.
        """
        indice = self._hash(clave)
        bucket = self.buckets[indice]
        
        for i, (k, v) in enumerate(bucket):
            if k == clave:
                bucket.pop(i)
                self.tamano -= 1
                return True
        
        return False
    
    def contiene(self, clave) -> bool:
        """Verificar si la clave existe."""
        return self.obtener(clave, KeyError) is not KeyError
    
    def claves(self):
        """Obtener todas las claves."""
        resultado = []
        for bucket in self.buckets:
            for clave, _ in bucket:
                resultado.append(clave)
        return resultado
    
    def valores(self):
        """Obtener todos los valores."""
        resultado = []
        for bucket in self.buckets:
            for _, valor in bucket:
                resultado.append(valor)
        return resultado
    
    def items(self):
        """Obtener todos los pares clave-valor."""
        resultado = []
        for bucket in self.buckets:
            for par in bucket:
                resultado.append(par)
        return resultado
    
    def __getitem__(self, clave):
        valor = self.obtener(clave, KeyError)
        if valor is KeyError:
            raise KeyError(clave)
        return valor
    
    def __setitem__(self, clave, valor):
        self.insertar(clave, valor)
    
    def __delitem__(self, clave):
        if not self.eliminar(clave):
            raise KeyError(clave)
    
    def __contains__(self, clave):
        return self.contiene(clave)
    
    def __len__(self):
        return self.tamano
    
    def __str__(self):
        pares = [f"{k}: {v}" for k, v in self.items()]
        return "{" + ", ".join(pares) + "}"
    
    def estadisticas(self):
        """Mostrar estadísticas de la tabla."""
        longitudes = [len(bucket) for bucket in self.buckets]
        colisiones = sum(1 for l in longitudes if l > 1)
        max_cadena = max(longitudes)
        
        return {
            'capacidad': self.capacidad,
            'elementos': self.tamano,
            'factor_carga': round(self._factor_carga(), 3),
            'buckets_con_colision': colisiones,
            'longitud_max_cadena': max_cadena,
        }


class HashSet:
    """
    Conjunto implementado con tabla hash.
    
    Solo almacena claves (sin valores asociados).
    """
    
    def __init__(self, capacidad=16):
        self._tabla = HashTable(capacidad)
    
    def agregar(self, elemento):
        """Agregar elemento - O(1)."""
        self._tabla.insertar(elemento, True)
    
    def eliminar(self, elemento) -> bool:
        """Eliminar elemento - O(1)."""
        return self._tabla.eliminar(elemento)
    
    def contiene(self, elemento) -> bool:
        """Verificar si existe - O(1)."""
        return self._tabla.contiene(elemento)
    
    def elementos(self):
        """Obtener todos los elementos."""
        return self._tabla.claves()
    
    def __contains__(self, elemento):
        return self.contiene(elemento)
    
    def __len__(self):
        return len(self._tabla)
    
    def __str__(self):
        return "{" + ", ".join(str(e) for e in self.elementos()) + "}"


# ===========================================
# APLICACIONES
# ===========================================

def dos_sumas(numeros: list, objetivo: int) -> tuple:
    """
    Encontrar dos números que sumen el objetivo.
    
    Complejidad: O(n) usando tabla hash.
    LeetCode Two Sum problem.
    """
    vistos = {}  # valor -> índice
    
    for i, num in enumerate(numeros):
        complemento = objetivo - num
        if complemento in vistos:
            return (vistos[complemento], i)
        vistos[num] = i
    
    return None


def primer_caracter_unico(cadena: str) -> str:
    """
    Encontrar primer caracter que no se repite.
    
    Complejidad: O(n)
    """
    conteo = {}
    
    for c in cadena:
        conteo[c] = conteo.get(c, 0) + 1
    
    for c in cadena:
        if conteo[c] == 1:
            return c
    
    return None


def agrupar_anagramas(palabras: list) -> list:
    """
    Agrupar palabras que son anagramas.
    
    Complejidad: O(n * k) donde k es longitud promedio.
    """
    grupos = {}
    
    for palabra in palabras:
        # Clave: letras ordenadas
        clave = ''.join(sorted(palabra))
        if clave not in grupos:
            grupos[clave] = []
        grupos[clave].append(palabra)
    
    return list(grupos.values())


if __name__ == "__main__":
    print("=" * 50)
    print("DEMO: Tabla Hash")
    print("=" * 50)
    
    ht = HashTable()
    
    # Insertar
    ht["nombre"] = "Juan"
    ht["edad"] = 25
    ht["ciudad"] = "México"
    ht.insertar("pais", "México")
    
    print(f"Tabla: {ht}")
    print(f"Tamaño: {len(ht)}")
    
    # Obtener
    print(f"\nht['nombre'] = {ht['nombre']}")
    print(f"ht.obtener('edad') = {ht.obtener('edad')}")
    print(f"ht.contiene('ciudad') = {ht.contiene('ciudad')}")
    
    # Actualizar
    ht["edad"] = 26
    print(f"\nDespués de ht['edad'] = 26: {ht}")
    
    # Eliminar
    del ht["pais"]
    print(f"Después de eliminar 'pais': {ht}")
    
    # Estadísticas
    print(f"\nEstadísticas: {ht.estadisticas()}")
    
    print("\n" + "=" * 50)
    print("DEMO: Redimensionamiento automático")
    print("=" * 50)
    
    ht2 = HashTable(capacidad=4)
    print(f"Capacidad inicial: {ht2.capacidad}")
    
    for i in range(10):
        ht2[f"clave_{i}"] = i
    
    print(f"Después de 10 inserciones:")
    print(f"  Capacidad: {ht2.capacidad}")
    print(f"  Factor de carga: {ht2._factor_carga():.2f}")
    
    print("\n" + "=" * 50)
    print("APLICACIÓN: Two Sum")
    print("=" * 50)
    
    nums = [2, 7, 11, 15]
    objetivo = 9
    resultado = dos_sumas(nums, objetivo)
    print(f"nums = {nums}, objetivo = {objetivo}")
    print(f"Índices: {resultado}")
    print(f"Verificación: {nums[resultado[0]]} + {nums[resultado[1]]} = {objetivo}")
    
    print("\n" + "=" * 50)
    print("APLICACIÓN: Primer caracter único")
    print("=" * 50)
    
    texto = "abracadabra"
    resultado = primer_caracter_unico(texto)
    print(f"Texto: '{texto}'")
    print(f"Primer caracter único: '{resultado}'")
    
    print("\n" + "=" * 50)
    print("APLICACIÓN: Agrupar anagramas")
    print("=" * 50)
    
    palabras = ["roma", "amor", "mora", "arbol", "lobar", "libro"]
    grupos = agrupar_anagramas(palabras)
    print(f"Palabras: {palabras}")
    print("Grupos de anagramas:")
    for grupo in grupos:
        print(f"  {grupo}")
