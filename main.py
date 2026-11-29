import math
import ast
import operator
import json
import os

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.035, 0.05, 0.09, 1)

KV = """
BoxLayout:
    orientation: "vertical"
    padding: 12
    spacing: 8

    Label:
        text: "ULTIMATE CALCULATOR"
        size_hint_y: 0.08
        font_size: "22sp"
        bold: True
        color: 0.3, 0.65, 1, 1

    TextInput:
        id: display
        size_hint_y: 0.14
        font_size: "28sp"
        multiline: False
        halign: "right"
        background_color: 0.09, 0.12, 0.19, 1
        foreground_color: 1, 1, 1, 1

    Button:
        text: "HISTORY"
        size_hint_y: 0.08
        on_release: app.show_history()

    GridLayout:
        id: buttons
        cols: 4
        spacing: 5

    Button:
        text: "DARK / LIGHT"
        size_hint_y: 0.08
        on_release: app.change_theme()
"""

class CalculatorApp(App):

    def build(self):
        self.history = []
        self.dark = True
        self.interface = Builder.load_string(KV)

        buttons = [
            "sin(", "cos(", "tan(", "log(",
            "ln(", "sqrt(", "π", "e",
            "(", ")", ",", "DEL",
            "7", "8", "9", "÷",
            "4", "5", "6", "×",
            "1", "2", "3", "-",
            "0", ".", "%", "+",
            "^", "AC", "x²", "="
        ]

        for item in buttons:
            button = Button(
                text=item,
                font_size="17sp",
                background_normal="",
                background_color=(0.13, 0.20, 0.32, 1),
                color=(1, 1, 1, 1)
            )
            button.bind(on_release=self.press)
            self.interface.ids.buttons.add_widget(button)

        return self.interface

    def press(self, button):
        value = button.text
        display = self.interface.ids.display

        if value == "AC":
            display.text = ""

        elif value == "DEL":
            display.text = display.text[:-1]

        elif value == "=":
            self.calculate()

        elif value == "π":
            display.text += "pi"

        elif value == "x²":
            display.text += "**2"

        elif value == "÷":
            display.text += "/"

        elif value == "×":
            display.text += "*"

        elif value == "^":
            display.text += "**"

        elif value == "%":
            display.text += "/100"

        else:
            display.text += value

    def safe_eval(self, expression):

        functions = {
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "sqrt": math.sqrt,
            "log": math.log10,
            "ln": math.log,
            "pi": math.pi,
            "e": math.e
        }

        binary = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod
        }

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value

            if isinstance(node, ast.Name):
                if node.id in functions:
                    return functions[node.id]

            if isinstance(node, ast.BinOp):
                op = binary.get(type(node.op))
                if op:
                    return op(
                        evaluate(node.left),
                        evaluate(node.right)
                    )

            if isinstance(node, ast.UnaryOp):
                if isinstance(node.op, ast.USub):
                    return -evaluate(node.operand)
                if isinstance(node.op, ast.UAdd):
                    return evaluate(node.operand)

            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    name = node.func.id
                    if name in functions and callable(functions[name]):
                        return functions[name](
                            *[evaluate(arg) for arg in node.args]
                        )

            raise ValueError("Invalid expression")

        return evaluate(ast.parse(expression, mode="eval"))

    def calculate(self):
        display = self.interface.ids.display
        expression = display.text

        try:
            result = self.safe_eval(expression)

            self.history.insert(
                0, f"{expression} = {result}"
            )

            display.text = str(result)

        except Exception:
            display.text = "Error"

    def show_history(self):
        from kivy.uix.popup import Popup

        content = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=8
        )

        for item in self.history[:15]:
            content.add_widget(
                Label(text=item, font_size="14sp")
            )

        popup = Popup(
            title="Calculation History",
            content=content,
            size_hint=(0.9, 0.7)
        )
        popup.open()

    def change_theme(self):
        self.dark = not self.dark

        if self.dark:
            Window.clearcolor = (0.035, 0.05, 0.09, 1)
        else:
            Window.clearcolor = (0.85, 0.88, 0.94, 1)


CalculatorApp().run()