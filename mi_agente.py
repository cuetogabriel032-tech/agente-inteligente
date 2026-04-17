"""
mi_agente.py — Aquí defines tu agente.
╔══════════════════════════════════════════════╗
║  ✏️  EDITA ESTE ARCHIVO                      ║
╚══════════════════════════════════════════════╝

Tu agente debe:
    1. Heredar de la clase Agente
    2. Implementar el método decidir(percepcion)
    3. Retornar: 'arriba', 'abajo', 'izquierda' o 'derecha'

Lo que recibes en 'percepcion':
───────────────────────────────
percepcion = {
    'posicion':       (3, 5),          # Tu fila y columna actual
    'arriba':         'libre',         # Qué hay arriba
    'abajo':          'pared',         # Qué hay abajo
    'izquierda':      'libre',         # Qué hay a la izquierda
    'derecha':        None,            # None = fuera del mapa

    # OPCIONAL — brújula hacia la meta.
    # No es percepción real del entorno, es información global.
    # Usarla hace el ejercicio más fácil. No usarla es más realista.
    'direccion_meta': ('abajo', 'derecha'),
}

Valores posibles de cada dirección:
    'libre'  → puedes moverte ahí
    'pared'  → bloqueado
    'meta'   → ¡la meta! ve hacia allá
    None     → borde del mapa, no puedes ir

Si tu agente retorna un movimiento inválido (hacia pared o
fuera del mapa), simplemente se queda en su lugar.
"""

import random # Para elegir un movimiento al azar si no hay opción clara
from entorno import Agente


class MiAgente(Agente):
    """
    Tu agente de navegación.

    Implementa el método decidir() para que el agente
    llegue del punto A al punto B en el grid.
    """

    def __init__(self):
        super().__init__(nombre="Mi Agente")
        # Puedes agregar atributos aquí si los necesitas.
        # Ejemplo:
        #   self.pasos = 0
        #   self.memoria = {}
        self.visitados = set() # Aqui guardo las posiciones visitadas

    def al_iniciar(self):
        """Se llama una vez al iniciar la simulación. Opcional."""
        self.visitados = set() # Reiniciar el conjunto de visitados al iniciar la simulación
        pass

    def decidir(self, percepcion):
        
        pos = percepcion['posicion']  # Posición actual del agente
        self.visitados.add(pos)       # Guardamos la posición

        #Si la meta está al lado, ir directamente

        for direccion in self.ACCIONES:
            if percepcion[direccion] == 'meta':
                return direccion
            
        mejor_accion = None
        mejor_utilidad = -999

        # Direcciones que apuntan hacia la meta (heurística)

        direccion_meta = percepcion.get('direccion_meta', (None, None))
        ideales = list(direccion_meta)

        #Moverse a cualquier celda libre

        for direccion in self.ACCIONES:
            estado = percepcion[direccion]
            if estado == 'libre':

                utilidad = 0

                # Calcular posición futura
                df, dc = self.DELTAS[direccion]
                pos_futura = (pos[0] + df, pos[1] + dc)

                # +10 si va hacia la meta
                if direccion in ideales:
                    utilidad += 10

                # -5 si ya fue visitado
                if pos_futura in self.visitados:
                    utilidad -= 5

                # pequeño factor aleatorio para desempatar
                utilidad += random.uniform(0, 1)

                # elegir la mejor acción
                if utilidad > mejor_utilidad:
                    mejor_utilidad = utilidad
                    mejor_accion = direccion

        #Si no hay opción clara, moverse al azar

        if mejor_accion:
            return mejor_accion

        return random.choice(self.ACCIONES)  # Escoge una dirección aleatoria
        """
        Decide la siguiente acción del agente.
        
        Parámetros:
            percepcion – diccionario con lo que el agente puede ver

        Retorna:
            'arriba', 'abajo', 'izquierda' o 'derecha'
        """
        # ╔══════════════════════════════════════╗
        # ║   ESCRIBE TU LÓGICA AQUÍ             ║
        # ╚══════════════════════════════════════╝

        # Ejemplo básico (bórralo y escribe tu propia lógica):
        #
        # vert, horiz = percepcion['direccion_meta']
        #
        # if percepcion[vert] == 'libre' or percepcion[vert] == 'meta':
        #     return vert
        # if percepcion[horiz] == 'libre' or percepcion[horiz] == 'meta':
        #     return horiz
        #
        # return 'abajo'
        # print('Hola decidir')
        # for direccion in self.ACCIONES:
        #    celda = percepcion[direccion]
        #    if celda == 'meta':
        #        return direccion
        #    if celda == 'libre':
        #        return direccion

        # return 'abajo'  # ← Reemplazar con tu lógica
