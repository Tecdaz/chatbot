from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionHelloWorld(Action):
    def name(self) -> Text:
        return "action_que_quiere_comprar"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        print(tracker.latest_message.get("entities"))
        producto = tracker.get_slot("nombre_producto").lower()
        dispatcher.utter_message(text=f"Usted quiere comprar {producto}")

        return []
