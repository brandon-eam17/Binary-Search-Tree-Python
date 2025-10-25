class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None
        
class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None

# - - - Insertar - - -

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar(self.raiz, valor)
    
    def _insertar(self, nodo, valor):
        if valor < nodo.valor:
            if nodo.izq is None:
                nodo.izq = Nodo(valor)
            else:
                self._insertar(nodo.izq, valor)
        elif valor > nodo.valor:
            if nodo.der is None:
                nodo.der = Nodo(valor)
            else:
                self._insertar(nodo.der, valor)

# - - - Busqueda - - -

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None:
            return False
        if valor == nodo.valor:
            return True
        elif valor < nodo.valor:
            return self._buscar(nodo.izq, valor)
        else:
            return self._buscar(nodo.der, valor)

# - - - Eliminacion - - -

    def eliminar(self, valor):
        self.raiz = self._eliminar(self.raiz, valor)

    def _eliminar(self, nodo, valor):
        if nodo is None:
            return None
        if valor < nodo.valor:
            nodo.izq = self._eliminar(nodo.izq, valor)
        elif valor > nodo.valor:
            nodo.der = self._eliminar(nodo.der, valor)
        else:
# Caso 1: sin hijos
            if nodo.izq is None and nodo.der is None:
                return None
# Caso 2: un hijo
            elif nodo.izq is None:
                return nodo.der
            elif nodo.der is None:
                return nodo.izq
# Caso 3: dos hijos
            sucesor = self._minimo(nodo.der)
            nodo.valor = sucesor.valor
            nodo.der = self._eliminar(nodo.der, sucesor.valor)
        return nodo

    def _minimo(self, nodo):
        while nodo.izq:
            nodo = nodo.izq
        return nodo

# - - - Recorridos - - -
# In-orden
    def inorden(self):
        self._inorden(self.raiz)
        print()
    
    def _inorden(self, nodo):
        if nodo:
            self._inorden(nodo.izq) # Sub-Arbol Izquierdo
            print(nodo.valor, end=" ") # Nodo Padre
            self._inorden(nodo.der) # Sub-Arbol Derecho

# Pre-orden
    def preorden(self):
        self._preorden(self.raiz)
        print()

    def _preorden(self, nodo):
        if nodo:
            print(nodo.valor, end=" ") # Nodo Padre
            self._preorden(nodo.izq) # Sub-Arbol Izquierdo
            self._preorden(nodo.der) # Sub-Arbol Derecho

# Post-orden
    def postorden(self):
        self._postorden(self.raiz)
        print()

    def _postorden(self, nodo):
        if nodo:
            self._postorden(nodo.izq) # Sub-Arbol Izquierdo
            self._postorden(nodo.der) # Sub-Arbol Derecho
            print(nodo.valor, end=" ") # Nodo Padre

# - - - Implementacion - - -

if __name__ == "__main__":
    bst = ArbolBinarioBusqueda()
    valores = [50, 30, 70, 20, 40, 60, 80]
    for v in valores:
        bst.insertar(v)

    print("Inorden:")
    bst.inorden()

    print("Preorden:")
    bst.preorden()

    print("Postorden:")
    bst.postorden()

    print("Buscar 40:", bst.buscar(40))
    print("Eliminar 30")
    bst.eliminar(30)
    print("Inorden después de eliminar:")
    bst.inorden()



