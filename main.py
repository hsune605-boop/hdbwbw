from kivy.app import App
from kivy.lang import Builder
from kivy.properties import BooleanProperty, StringProperty
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.clock import Clock
import random

KV = r"""
#:import dp kivy.metrics.dp
<MainScreen>:
    BoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(12)
        canvas.before:
            Color:
                rgba: (0.035, 0.055, 0.09, 1)
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(54)
            Label:
                text: "[b]CART3R X[/b]\\n[size=12]OXIDE RESOURCE LAB[/size]"
                markup: True
                halign: "left"
                valign: "middle"
                text_size: self.size
            Label:
                text: "ANDROID LAB"
                color: (0.25, 0.9, 0.65, 1)
                size_hint_x: .45
        Label:
            text: "محاكي الموارد التجريبي"
            font_size: "21sp"
            bold: True
            size_hint_y: None
            height: dp(38)
        Label:
            text: "هذه بيئة محاكاة مستقلة؛ لا تتصل بلعبة Oxide ولا تقرأ بياناتها."
            font_size: "12sp"
            color: (.65, .75, .85, 1)
            size_hint_y: None
            height: dp(38)
        GridLayout:
            cols: 2
            spacing: dp(10)
            size_hint_y: None
            height: dp(112)
            canvas.before:
                Color:
                    rgba: (.08, .13, .2, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(12)]
            Label:
                text: "الموارد المكتشفة\\n[b]{}[/b]".format(root.count)
                markup: True
                font_size: "17sp"
            Label:
                text: "المضاعف التجريبي\\n[b]×{}[/b]".format(10 if root.multiplier else 1)
                markup: True
                font_size: "17sp"
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            spacing: dp(8)
            Button:
                text: "فحص الخريطة التجريبية"
                on_release: root.scan()
                background_normal: ""
                background_color: (.08, .55, .42, 1)
            Button:
                text: "مسح النتائج"
                on_release: root.clear()
                background_normal: ""
                background_color: (.25, .32, .43, 1)
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            spacing: dp(8)
            Label:
                text: "مضاعفة الكمية ×10"
                font_size: "15sp"
            Switch:
                active: root.multiplier
                on_active: root.multiplier = self.active
        Label:
            text: "نتائج الفحص"
            bold: True
            size_hint_y: None
            height: dp(28)
            halign: "left"
            text_size: self.size
        ScrollView:
            do_scroll_x: False
            GridLayout:
                id: results
                cols: 1
                spacing: dp(7)
                size_hint_y: None
                height: self.minimum_height
        Label:
            text: root.status
            color: (.35, .85, .7, 1)
            size_hint_y: None
            height: dp(28)
            font_size: "12sp"
"""

RESOURCES = [
    ("خشب", "Wood", "🪵"),
    ("حجر", "Stone", "🪨"),
    ("حديد", "Metal", "⛓"),
    ("كبريت", "Sulfur", "🟡"),
    ("صندوق تجريبي", "Crate", "📦"),
]

class MainScreen(Screen):
    count = 0
    multiplier = BooleanProperty(False)
    status = StringProperty("جاهز — اضغط فحص لبدء المحاكاة.")

    def scan(self):
        from kivy.uix.label import Label
        from kivy.uix.boxlayout import BoxLayout
        area = self.ids.results
        area.clear_widgets()
        found = random.sample(RESOURCES, k=random.randint(3, 5))
        self.count = len(found)
        for ar, en, icon in found:
            amount = random.randint(2, 18)
            shown = amount * (10 if self.multiplier else 1)
            row = BoxLayout(size_hint_y=None, height="52dp", padding=("10dp", 0))
            row.canvas.before.clear()
            with row.canvas.before:
                from kivy.graphics import Color, RoundedRectangle
                Color(.09, .15, .22, 1)
                RoundedRectangle(pos=row.pos, size=row.size, radius=[10])
            row.bind(pos=lambda inst, val: setattr(inst.canvas.before.children[0], 'pos', val))
            row.bind(size=lambda inst, val: setattr(inst.canvas.before.children[0], 'size', val))
            row.add_widget(Label(text=f"{icon}  {ar}  ({en})", halign="left"))
            row.add_widget(Label(text=f"{shown} وحدة", color=(.3, .9, .68, 1)))
            area.add_widget(row)
        self.status = "اكتمل الفحص التجريبي — النتائج مولّدة محلياً."

    def clear(self):
        self.ids.results.clear_widgets()
        self.count = 0
        self.status = "تم مسح النتائج."

class Cart3rApp(App):
    def build(self):
        Builder.load_string(KV)
        sm = ScreenManager()
        sm.add_widget(MainScreen(name="main"))
        return sm

if __name__ == "__main__":
    Cart3rApp().run()
