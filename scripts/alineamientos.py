#!coding:utf8
import numpy as np

class alineador(object):
    
    def __init__(self, u, v, mu = 2, nu = -1, sigma = -2):
        
        self._u = u
        self._v = v
        # filas len(u) + 1
        # columnas len(v) + 1 
        dimensiones = (len(u)+1, len(v)+1)
        # generamos la matrices S y B
        # con u+1 filas y v+1 columnas
        self._S = np.zeros(dimensiones)
        self._B = np.zeros(dimensiones)
        print("=== Inicio ===")
        print(f"({len(u)},{len(v)})")
        print(f"{self._S}, \n {self._B}")
        self._m = mu
        self._n = nu
        self._sigma = sigma
        print(f"Parámetros {mu}, {nu}, {sigma}")
        print("==============")

    def delta(self, x, y):
        return self._m if x==y else self._n

    def _direccion():
        """
        Metodo abstracto que regresa las entradas
        de S y B
        """
        pass
        
    def _entrada(self,i,j):
        '''
        Procesa la entrada para fila i y columnas j
        donde u[i] y v[j]

        - Returns
            Lista de valores para arriba, izquierda y diagonal
        '''
        sigma = self._sigma
        # print(f"{self._S}, {self._u}, {self._v}")
        try:
            arriba    = self._S[i-1,  j] + sigma
            izquierda = self._S[i  ,j-1] + sigma
            u,v       = self._u[i-1], self._v[j-1]
            valdelta  = self.delta(u,v)
            match     = self._S[i-1,j-1] + valdelta

        except:
            print(f"Calculo de entrada {i},{j}")
            print(f"{self._u[i-1]},{self._v[j-1]}")
            raise
        
        ## valor de donde viene el maximo
        return self._direccion([arriba,izquierda,match])
        
    @property
    def score(self):
        return self._S
    
    @property
    def dirs(self):
        return self._B



class NW(alineador):
    
    def __init__(self, u, v, mu = 2, nu = -1, sigma = -2):
        super().__init__(u,v, mu=mu, nu=nu, sigma=sigma)
    
    def _direccion(self,L):
        '''
        Regresa el cómputo de score y la dirección a partir 
        del valor máximo en L

        - Parameter: 
            L lista con cómputo de celdas vecinas

        - Returns:
            Valor max y codificación
        '''
        mx = max(L)
        cod = 0
        idxs = [i for i,j in enumerate(L) if j==mx]
        if(len(idxs)==1):
            # si la lista mide 1 entonces el max es la entrada i 
            # la regresamos +1 (0->1, 1->2, 2->3)
            cod = idxs[0]+1
        else:
            # 
            cod = sum([i+1 for i in idxs]) + 1
        return mx, cod
    
    
    def alinea(self):
        '''
        Se calcula el interior de la matriz

        - Returns:
            Matrices de score y direcciones de reconstruccion
        '''
        # recuperamos variables del objeto para
        # hacer los calculos
        #
        U,V, sigma = self._u, self._v, self._sigma
        S, B = self._S, self._B
        
        # condicion inicial
        #
        for i in range(1,len(U)+1):
            S[i,0], B[i,0] = S[i-1,0] - sigma, 1  #siempre de arriba
        for j in range(1,len(V)+1):
            S[0,j], B[0,j] = S[0,j-1] - sigma, 2  #siempre de la izq
        print(self._B)
        
        # Calculamos el score y direccion
        # interior de la matriz
        try:
            for i in range(1,len(U) + 1):
                for j in range(1,len(V) + 1):
                    crd = (i,j)
                    self._S[crd], self._B[crd] = self._entrada(i,j)
        except:
            print(f"Error en alinamiento pral : {i},{j} - {U[i-1]}, {V[j-1]}")
            print(f"Entrada en matrices S {self._S[(i,j)]}  B {self._B[(i,j)]}")
            raise
            
        print(self._S)
        return self._S, self._B

class SW(alineador):
    
    def __init__(self, u, v, mu = 2, nu = -1, sigma = -2):
        super().__init__(u,v, mu=mu, nu=nu, sigma=sigma)
    
    def _direccion(self,L):
        '''
        Regresa el cómputo de score y la dirección a partir 
        del valor máximo en L

        - Parameter: 
            L lista con cómputo de celdas vecinas

        - Returns:
            Valor max y codificación
        '''
        mx = max(L)
        if mx<0:
            cod = 0
            idxs = [i for i,j in enumerate(L) if j==mx]
            if(len(idxs)==1):
                # si la lista mide 1 entonces el max es la entrada i 
                # la regresamos +1 (0->1, 1->2, 2->3)
                cod = idxs[0]+1
            else:
                # 
                cod = sum([i+1 for i in idxs]) + 1
            return mx, cod
        else:
            return 0, 0
    
    
    def alinea(self):
        '''
        Se calcula el interior de la matriz

        - Returns:
            Matrices de score y direcciones de reconstruccion
        '''
        # recuperamos variables del objeto para
        # hacer los calculos
        #
        U,V, sigma = self._u, self._v, self._sigma
        S, B = self._S, self._B
        
        # condicion inicial
        #
        for i in range(1,len(U)+1):
            S[i,0], B[i,0] = S[i-1,0] - sigma, 1  #siempre de arriba
        for j in range(1,len(V)+1):
            S[0,j], B[0,j] = S[0,j-1] - sigma, 2  #siempre de la izq
        print(self._B)
        
        # Calculamos el score y direccion
        # interior de la matriz
        try:
            for i in range(1,len(U) + 1):
                for j in range(1,len(V) + 1):
                    crd = (i,j)
                    self._S[crd], self._B[crd] = self._entrada(i,j)
        except:
            print(f"Error en alinamiento pral : {i},{j} - {U[i-1]}, {V[j-1]}")
            print(f"Entrada en matrices S {self._S[(i,j)]}  B {self._B[(i,j)]}")
            raise
            
        print(self._S)
        return self._S, self._B
