import os.path
import re as regex
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.events import SlotSet, AllSlotsReset
from rasa_sdk.executor import CollectingDispatcher
from swiplserver import PrologMQI


def hacer_consulta(slot, consulta):
    with (PrologMQI(port=8000) as mqi):
        with mqi.create_thread() as prolog_thread:

            ruta_prolog = os.path.join(os.path.dirname(__file__), '../prolog/conocimiento.pl')
            ruta_prolog = os.path.normpath(ruta_prolog)
            prolog_thread.query(f"consult('{ruta_prolog}').")
            response = prolog_thread.query(consulta)
            if response:
                results = set()
                for item in response:
                    result = ""
                    for key, value in item.items():
                        result += f"{key}: {value}\n"
                    result += '--------------------------\n'
                    results.add(result)

                return list(results)[:5]
            else:
                return None




class ActionHelloWorld(Action):
    def name(self) -> Text:
        return "action_que_quiere_comprar"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        producto = tracker.get_slot("nombre_producto")
        if producto:
            consulta = f'devolver_producto(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{producto}")'
            response = hacer_consulta(producto.lower(), consulta)
            if response:
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(f"No encontramos es producto {producto} en nuestra base de datos")
        else:
            dispatcher.utter_message(text="No encontramos el producto que desea comprar en nuestra base de datos")

        return [AllSlotsReset()]


class ActionPreguntarPorMas(Action):
    def name(self) -> Text:
        return "action_preguntar_por_mas"

    def run(
        self,
        dispatcher: "CollectingDispatcher",
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        filtros = []
        if not(tracker.get_slot("nombre_producto")):
            filtros.append('Nombre del producto')
        if not(tracker.get_slot("nombre_categoria")):
            filtros.append('Categoria')
        if not(tracker.get_slot("opcion_usado")):
            filtros.append('Estado')
        if not(tracker.get_slot("opcion_tamanio")):
            filtros.append('Tamaño')
        if not(tracker.get_slot("nombre_color")):
            filtros.append('Color')
        if not(tracker.get_slot("nombre_marca")):
            filtros.append('Marca')
        if not(tracker.get_slot("opcion_edad")):
            filtros.append('Edad')

        response = ", ".join(filtros)
        dispatcher.utter_message(text=f"¿Quieres agregar algo mas?. Recuerda que puedes preguntar por {response}")

        return []


class ActionBuscarCategoria(Action):
    def name(self) -> Text:
        return "action_buscar_categoria"

    def run(
        self,
        dispatcher: "CollectingDispatcher",
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        categoria = tracker.get_slot("nombre_categoria")
        if categoria:
            categoria = categoria.lower()
            consulta = f'buscar_categoria(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{categoria}")'
            response = hacer_consulta(categoria, consulta)
            if response:
                dispatcher.utter_message(text=f"Aqui te muestro algunos productos de la categoria {categoria} que pueden interesarte")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos de la categoria {categoria} en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos la categoria que desea buscar en nuestra base de datos")
        return []


class ActionBuscarColor(Action):
    def name(self) -> Text:
        return "action_buscar_color"

    def run(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: Tracker,
            domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        color = tracker.get_slot("nombre_color")
        if color:
            color = color.lower()
            consulta = f'buscar_color(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{color}")'
            response = hacer_consulta(color, consulta)
            if response:
                dispatcher.utter_message(text=f"Estos son los productos de color {color} que tenemos en nuestra "
                                              f"base de datos")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos del color {color} en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos el color que desea buscar en nuestra base de datos")
        return []


class ActionBuscarMarca(Action):
    def name(self) -> Text:
        return "action_buscar_marca"

    def run(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: Tracker,
            domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        marca = tracker.get_slot("nombre_marca")
        if marca:
            marca = marca.lower()
            consulta = f'buscar_marca(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{marca}")'
            response = hacer_consulta(marca, consulta)
            if response:
                dispatcher.utter_message(text=f"{marca} esta 🔥 ultimamente. No te quedes por fuera y mira estos "
                                              f"productos que tenemos para ti")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos de la marca {marca} en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos la marca que desea buscar en nuestra base de datos")
        return []

class ActionBuscarPrecio(Action):
    def name(self) -> Text:
        return "action_buscar_precio"

    def run(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: Tracker,
            domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        precio = tracker.get_slot("precio")
        # extraer valor numerico de precio
        precio = regex.search(r'\d+', precio).group()

        if precio:

            consulta = f'productos_con_precio_menor(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,{int(precio)}).'
            response = hacer_consulta(str(precio), consulta)
            if response:
                dispatcher.utter_message(text=f"Buscas mejorar tu economia? Te mostramos algunos productos que "
                                              f"pueden interesarte")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos del color {precio} en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos el color que desea buscar en nuestra base de datos")
        return []


class ActionBuscarEdad(Action):
    def name(self) -> Text:
        return "action_buscar_edad"

    def run(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: Tracker,
            domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        edad = tracker.get_slot("opcion_edad")
        if edad:
            edad = edad.lower()
            consulta = f'buscar_edad(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{edad}")'
            response = hacer_consulta(edad, consulta)
            if response:
                dispatcher.utter_message(text=f"Dicen que la edad no importa, pero si importa el estilo. Mira estos "
                                              f"productos para {edad} que tenemos para ti")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos de la edad {edad} en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos la edad que desea buscar en nuestra base de datos")
        return []


class ActionBuscarEstado(Action):
    def name(self) -> Text:
        return "action_buscar_estado"

    def run(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: Tracker,
            domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        estado = tracker.get_slot("opcion_usado")
        if estado:
            estado = estado.lower()
            consulta = f'buscar_estado(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{estado}")'
            response = hacer_consulta(estado, consulta)
            if response:
                dispatcher.utter_message(text=f"Aqui van los productos {estado}s que mas se venden en nuestra tienda")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos {estado}s en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos productos en el estado que desea buscar en nuestra base de "
                                          "datos")
        return []


class ActionBuscarTamanio(Action):
    def name(self) -> Text:
        return "action_buscar_tamanio"

    def run(
            self,
            dispatcher: "CollectingDispatcher",
            tracker: Tracker,
            domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        tamanio = tracker.get_slot("opcion_tamanio")
        if tamanio:
            tamanio = tamanio.lower()
            consulta = f'buscar_tamanio(Producto,Categoria,Estado,Precio,Tamanio,Color,Marca,Edad,"{tamanio}")'
            response = hacer_consulta(tamanio, consulta)
            if response:
                dispatcher.utter_message(text=f"Problemas con el tamaño? Mira estos productos {tamanio}s que "
                                              f"tenemos para ti")
                for item in response:
                    dispatcher.utter_message(text=item)
            else:
                dispatcher.utter_message(text=f"No tenemos productos del tamaño {tamanio} en nuestra "
                                              f"base de datos")
        else:
            dispatcher.utter_message(text="No encontramos productos del tamaño que desea buscar en nuestra base de "
                                          "datos")
        return []
