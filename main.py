from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
import math

class VolumeLab(App):
    def build(self):
        self.title = "VolumeLab"
        layout = BoxLayout(orientation="vertical", padding=20, spacing=12)

        layout.add_widget(Label(
            text="VOLUMELAB 3D",
            font_size=30,
            bold=True
        ))

        self.shape = Spinner(
            text="Cube",
            values=("Cube", "Cuboid", "Cylinder", "Cone", "Sphere", "Pyramid"),
            size_hint_y=None,
            height=50
        )
        layout.add_widget(self.shape)

        self.inputs = []
        for name in ["Length / Radius", "Width", "Height"]:
            field = TextInput(
                hint_text=name,
                multiline=False,
                input_filter="float",
                size_hint_y=None,
                height=50
            )
            self.inputs.append(field)
            layout.add_widget(field)

        self.result = Label(text="Volume will appear here", font_size=20)
        layout.add_widget(self.result)

        button = Button(
            text="CALCULATE",
            size_hint_y=None,
            height=55
        )
        button.bind(on_press=self.calculate)
        layout.add_widget(button)

        return layout

    def calculate(self, instance):
        try:
            a = float(self.inputs[0].text)
            b = float(self.inputs[1].text or 0)
            c = float(self.inputs[2].text or 0)

            shape = self.shape.text

            if shape == "Cube":
                v = a ** 3
                formula = "V = a³"

            elif shape == "Cuboid":
                v = a * b * c
                formula = "V = a × b × h"

            elif shape == "Cylinder":
                v = math.pi * a ** 2 * c
                formula = "V = πr²h"

            elif shape == "Cone":
                v = math.pi * a ** 2 * c / 3
                formula = "V = πr²h / 3"

            elif shape == "Sphere":
                v = 4 * math.pi * a ** 3 / 3
                formula = "V = 4πr³ / 3"

            else:
                v = a * b * c / 3
                formula = "V = S × h / 3"

            self.result.text = (
                f"{formula}\nVolume = {v:.2f}"
            )

        except ValueError:
            self.result.text = "Please enter valid numbers!"

VolumeLab().run()
