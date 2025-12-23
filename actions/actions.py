from typing import Any, Dict, List
from rasa_sdk import Action, Tracker    # type: ignore
from rasa_sdk.executor import CollectingDispatcher # type: ignore
from rasa_sdk.events import SlotSet # type: ignore
import requests
import os


BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "https://api.magicwatchesstore.io.vn/products/search"
)


# =========================
# SET USER NAME
# =========================
class ActionSetUserName(Action):
    def name(self) -> str:
        return "action_set_user_name"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[str, Any],
    ) -> List[Dict]:

        sender = tracker.sender_id or "bạn"
        return [SlotSet("user_name", sender)]
class ActionSetUserName(Action):
    def name(self) -> str:
        return "action_set_user_name"

    def run(self, dispatcher, tracker, domain):
        sender_id = tracker.sender_id

        # giả lập: lấy tên từ frontend hoặc sender
        name = "bạn"

        dispatcher.utter_message(text=f"")
        return [{"event": "slot", "name": "user_name", "value": name}]


# =========================
# SEARCH PRODUCT
# =========================
class ActionSearchProduct(Action):
    def name(self) -> str:
        return "action_search_product"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[str, Any]
    ) -> List[Dict]:

        category = tracker.get_slot("category")
        product_name = tracker.get_slot("product_name")

        keyword = product_name or category

        if not keyword:
            dispatcher.utter_message(
                text="Bạn muốn tìm **đồng hồ như thế nào** ạ? (nam, nữ, casio, điện tử...)"
            )
            return []

        # =========================
        # CALL BACKEND
        # =========================
        try:
            resp = requests.get(
                BACKEND_URL,
                params={"q": keyword},
                timeout=5
            )
            resp.raise_for_status()
            result = resp.json()
            data = result.get("data", [])

        except Exception as e:
            dispatcher.utter_message(
                text="⚠️ Hiện tại mình không kết nối được dữ liệu sản phẩm."
            )
            print("API ERROR:", e)
            return []

        if not data:
            dispatcher.utter_message(
                text=f"😥 Không tìm thấy đồng hồ phù hợp với **{keyword}**."
            )
            return []

        # =========================
        # TRẢ JSON CHO FRONTEND
        # =========================
        dispatcher.utter_message(
            json_message={
                "type": "WATCH_SEARCH_RESULT",
                "keyword": keyword,
                "count": len(data),
                "data": [
                    {
                        "id": p["_id"],
                        "name": p["TenDH"],
                        "price": p["Gia"],
                        "quantity": p["SoLuong"],
                        "brand": p.get("ThuongHieu", {}).get("TenTH"),
                        "category": p.get("MaLoai", {}).get("TenLoai"),
                        "images": p.get("images", {})
                    }
                    for p in data
                ]
            }
        )

        return []
