from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
import ast
import operator

Window.clearcolor = (0.04, 0.04, 0.05, 1)

# Safe calculation
def calculate(expression):
    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos
    }

    def solve(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp):
            op = type(node.op)
            if op not in operations:
                raise ValueError()
            return operations[op](solve(node.left), solve(node.right))

        if isinstance(node, ast.UnaryOp):
            op = type(node.op)
            if op not in operations:
                raise ValueError()
            return operations[op](solve(node.operand))

        raise ValueError()

    tree = ast.parse(expression, mode="eval")
    return solve(tree.body)


class MyCalculator(App):

    def build(self):
        self.title = "my Calculator"

        main = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        title = Label(
            text="MY CALCULATOR",
            font_size=22,
            bold=True,
            color=(1, 0.55, 0.15, 1),
            size_hint_y=0.12
        )
        main.add_widget(title)

        self.display = TextInput(
            text="0",
            font_size=42,
            readonly=True,
            halign="right",
            multiline=False,
            background_color=(0.12, 0.12, 0.14, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 0.55, 0.15, 1),
            size_hint_y=0.25
        )
        main.add_widget(self.display)

        grid = GridLayout(
            cols=4,
            spacing=10
        )

        buttons = [
            ["C", "DEL", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="]
        ]

        for row in buttons:
            for item in row:

                color = (
                    (0.95, 0.42, 0.12, 1)
                    if item in ["÷", "×", "-", "+", "="]
                    else (0.20, 0.20, 0.23, 1)
                )

                if item in ["C", "DEL", "%", "+/-"]:
                    color = (0.35, 0.35, 0.38, 1)

                btn = Button(
                    text=item,
                    font_size=25,
                    bold=True,
                    background_normal="",
                    background_color=color
                )

                btn.bind(on_press=self.press)
                grid.add_widget(btn)

        main.add_widget(grid)
        return main

    def press(self, button):
        value = button.text
        current = self.display.text

        if current == "Error":
            current = "0"

        if value == "C":
            self.display.text = "0"

        elif value == "DEL":
            self.display.text = (
                current[:-1] if len(current) > 1 else "0"
            )

        elif value == "=":
            try:
                expression = current.replace("×", "*")
                expression = expression.replace("÷", "/")

                result = calculate(expression)

                if isinstance(result, float):
                    result = round(result, 10)

                self.display.text = str(result)

            except Exception:
                self.display.text = "Error"

        elif value == "+/-":
            try:
                self.display.text = str(-float(current))
            except Exception:
                self.display.text = "Error"

        else:
            if current == "0":
                self.display.text = value
            else:
                self.display.text += value


if __name__ == "__main__":
    MyCalculator().run()
  
