from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from swiplserver import PrologMQI

class ActionHelloWorld(Action):
    def name(self) -> Text:
        return "action_que_quiere_comprar"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        producto = tracker.get_slot("nombre_producto")
        if producto:
            producto = producto.lower()
            with PrologMQI(port=8000) as mqi:
                with mqi.create_thread() as prolog_thread:
                    prolog_thread.query("consult('/home/tecdaz/chatbot/prolog/conocimiento.pl').")
                    response = prolog_thread.query(f'devolver_producto("{producto}",Categoria,Estado,Precio,Tamanio,Color,Marca,Edad)')
                    if response:
                        dispatcher.utter_message(text=str(response[0]))
                    else:
                        dispatcher.utter_message(text=f"No tenemos {producto} en nuestra base de datos")
        else:
            dispatcher.utter_message(text="No encontramos el producto que desea comprar en nuestra base de datos")

        return []
