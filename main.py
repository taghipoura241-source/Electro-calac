from math import sqrt
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.uix.label import Label

KV = r"""
<MainUI>:
    orientation: "vertical"
    padding: "16dp"
    spacing: "10dp"
    canvas.before:
        Color:
            rgba: 0.055, 0.065, 0.075, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: "58dp"
        spacing: "10dp"
        Label:
            text: "⚡"
            font_size: "34sp"
            color: 1, 0.82, 0.05, 1
            size_hint_x: None
            width: "45dp"
        Label:
            text: "ElectroCalc"
            font_size: "25sp"
            bold: True
            color: 1, 0.82, 0.05, 1
            halign: "left"
            valign: "middle"
            text_size: self.size

    Label:
        text: "Electrical calculator"
        color: 0.78, 0.81, 0.84, 1
        size_hint_y: None
        height: "24dp"
        halign: "left"
        text_size: self.size

    Spinner:
        id: mode
        text: "DC"
        values: ["DC", "Single-phase AC"]
        size_hint_y: None
        height: "48dp"
        background_normal: ""
        background_color: 0.16, 0.18, 0.20, 1
        color: 1, 1, 1, 1
        on_text: root.change_mode(self.text)

    Label:
        id: hint
        text: "Enter any two known values, then choose the value to calculate."
        color: 0.82, 0.84, 0.86, 1
        size_hint_y: None
        height: "44dp"
        halign: "left"
        valign: "middle"
        text_size: self.width, None

    GridLayout:
        cols: 2
        spacing: "8dp"
        size_hint_y: None
        height: self.minimum_height
        row_default_height: "48dp"
        row_force_default: True

        Label:
            text: "Power P (W)"
            color: 1, 1, 1, 1
            halign: "left"
        TextInput:
            id: p
            multiline: False
            hint_text: "e.g. 100"
            input_filter: "float"
            background_normal: ""
            background_color: 0.15, 0.17, 0.19, 1
            foreground_color: 1, 1, 1, 1
            cursor_color: 1, 0.82, 0.05, 1

        Label:
            text: "Voltage V (V)"
            color: 1, 1, 1, 1
            halign: "left"
        TextInput:
            id: v
            multiline: False
            hint_text: "e.g. 12"
            input_filter: "float"
            background_normal: ""
            background_color: 0.15, 0.17, 0.19, 1
            foreground_color: 1, 1, 1, 1
            cursor_color: 1, 0.82, 0.05, 1

        Label:
            text: "Current I (A)"
            color: 1, 1, 1, 1
            halign: "left"
        TextInput:
            id: i
            multiline: False
            hint_text: "e.g. 2"
            input_filter: "float"
            background_normal: ""
            background_color: 0.15, 0.17, 0.19, 1
            foreground_color: 1, 1, 1, 1
            cursor_color: 1, 0.82, 0.05, 1

        Label:
            id: fourth_label
            text: "Resistance R (Ω)"
            color: 1, 1, 1, 1
            halign: "left"
        TextInput:
            id: fourth
            multiline: False
            hint_text: "e.g. 6"
            input_filter: "float"
            background_normal: ""
            background_color: 0.15, 0.17, 0.19, 1
            foreground_color: 1, 1, 1, 1
            cursor_color: 1, 0.82, 0.05, 1

    Label:
        text: "Calculate"
        color: 1, 0.82, 0.05, 1
        bold: True
        size_hint_y: None
        height: "26dp"
        halign: "left"

    Spinner:
        id: target
        text: "Power P (W)"
        values: ["Power P (W)", "Voltage V (V)", "Current I (A)", "Resistance R (ohm)"]
        size_hint_y: None
        height: "48dp"
        background_normal: ""
        background_color: 0.16, 0.18, 0.20, 1
        color: 1, 1, 1, 1

    Button:
        text: "CALCULATE"
        size_hint_y: None
        height: "52dp"
        background_normal: ""
        background_color: 1, 0.78, 0.02, 1
        color: 0.06, 0.07, 0.08, 1
        bold: True
        on_release: root.calculate()

    Label:
        id: result
        text: "Result will appear here."
        color: 1, 1, 1, 1
        font_size: "18sp"
        halign: "left"
        valign: "middle"
        text_size: self.width, None

    Label:
        id: formula
        text: ""
        color: 0.78, 0.81, 0.84, 1
        halign: "left"
        valign: "top"
        text_size: self.width, None

    Widget:
        size_hint_y: 1

    Label:
        text: "For learning and reference. Verify real electrical work with proper instruments and safety procedures."
        color: 0.55, 0.58, 0.61, 1
        font_size: "10sp"
        size_hint_y: None
        height: "34dp"
        halign: "center"
        valign: "middle"
        text_size: self.width, None
"""

class MainUI(BoxLayout):
    def change_mode(self, mode):
        if mode == "DC":
            self.ids.fourth_label.text = "Resistance R (ohm)"
            self.ids.fourth.hint_text = "e.g. 6"
            self.ids.target.values = [
                "Power P (W)", "Voltage V (V)", "Current I (A)", "Resistance R (ohm)"
            ]
            self.ids.target.text = "Power P (W)"
            self.ids.hint.text = "DC: enter any two known values. Leave the target field empty."
        else:
            self.ids.fourth_label.text = "Power factor PF"
            self.ids.fourth.hint_text = "0 to 1, e.g. 0.8"
            self.ids.target.values = [
                "Power P (W)", "Voltage V (V)", "Current I (A)", "Power factor PF"
            ]
            self.ids.target.text = "Power P (W)"
            self.ids.hint.text = "Single-phase AC: enter any three known values. Voltage and current are RMS values."

    def _number(self, widget_id):
        raw = self.ids[widget_id].text.strip()
        if not raw:
            return None
        return float(raw)

    def calculate(self):
        try:
            mode = self.ids.mode.text
            p = self._number("p")
            v = self._number("v")
            current = self._number("i")
            fourth = self._number("fourth")
            target = self.ids.target.text

            if mode == "DC":
                r = fourth
                known = {"P": p, "V": v, "I": current, "R": r}
                missing = {"Power P (W)": "P", "Voltage V (V)": "V",
                           "Current I (A)": "I", "Resistance R (ohm)": "R"}[target]
                if known[missing] is not None:
                    raise ValueError("Clear the target value before calculating.")
                if missing == "P":
                    if v is not None and current is not None:
                        value, formula = v * current, "P = V x I"
                    elif current is not None and r is not None:
                        value, formula = current**2 * r, "P = I^2 x R"
                    elif v is not None and r is not None:
                        value, formula = v**2 / r, "P = V^2 / R"
                    else:
                        raise ValueError("For power, enter V and I, I and R, or V and R.")
                    unit = "W"
                elif missing == "V":
                    if p is not None and current not in (None, 0):
                        value, formula = p / current, "V = P / I"
                    elif current is not None and r is not None:
                        value, formula = current * r, "V = I x R"
                    elif p is not None and r is not None and p >= 0 and r > 0:
                        value, formula = sqrt(p * r), "V = sqrt(P x R)"
                    else:
                        raise ValueError("For voltage, enter P and I, I and R, or P and R.")
                    unit = "V"
                elif missing == "I":
                    if p is not None and v not in (None, 0):
                        value, formula = p / v, "I = P / V"
                    elif v is not None and r not in (None, 0):
                        value, formula = v / r, "I = V / R"
                    elif p is not None and r is not None and p >= 0 and r > 0:
                        value, formula = sqrt(p / r), "I = sqrt(P / R)"
                    else:
                        raise ValueError("For current, enter P and V, V and R, or P and R.")
                    unit = "A"
                else:
                    if v is not None and current not in (None, 0):
                        value, formula = v / current, "R = V / I"
                    elif p is not None and current not in (None, 0):
                        value, formula = p / current**2, "R = P / I^2"
                    elif p is not None and v not in (None, 0):
                        value, formula = v**2 / p, "R = V^2 / P"
                    else:
                        raise ValueError("For resistance, enter V and I, P and I, or V and P.")
                    unit = "ohm"
            else:
                pf = fourth
                known = {"P": p, "V": v, "I": current, "PF": pf}
                missing = {"Power P (W)": "P", "Voltage V (V)": "V",
                           "Current I (A)": "I", "Power factor PF": "PF"}[target]
                if known[missing] is not None:
                    raise ValueError("Clear the target value before calculating.")
                if missing == "P":
                    if v is None or current is None or pf is None:
                        raise ValueError("For AC power, enter V, I and PF.")
                    if not 0 <= pf <= 1:
                        raise ValueError("Power factor must be between 0 and 1.")
                    value, formula, unit = v * current * pf, "P = V x I x PF", "W"
                elif missing == "V":
                    if p is None or current in (None, 0) or pf is None:
                        raise ValueError("For AC voltage, enter P, I and PF.")
                    if not 0 < pf <= 1:
                        raise ValueError("Power factor must be greater than 0 and at most 1.")
                    value, formula, unit = p / (current * pf), "V = P / (I x PF)", "V"
                elif missing == "I":
                    if p is None or v in (None, 0) or pf is None:
                        raise ValueError("For AC current, enter P, V and PF.")
                    if not 0 < pf <= 1:
                        raise ValueError("Power factor must be greater than 0 and at most 1.")
                    value, formula, unit = p / (v * pf), "I = P / (V x PF)", "A"
                else:
                    if p is None or v in (None, 0) or current in (None, 0):
                        raise ValueError("For power factor, enter P, V and I.")
                    value, formula, unit = p / (v * current), "PF = P / (V x I)", "PF"
                    if not 0 <= value <= 1:
                        raise ValueError("The calculated power factor is outside 0 to 1. Check your values.")

            if value < 0:
                raise ValueError("This result is negative. Check your input values.")
            self.ids.result.text = f"Result: {value:.4g} {unit}"
            self.ids.formula.text = f"Formula: {formula}"
        except (ValueError, ZeroDivisionError) as exc:
            self.ids.result.text = "Please check your inputs."
            self.ids.formula.text = str(exc)

class ElectroCalcApp(App):
    def build(self):
        Builder.load_string(KV)
        return MainUI()

if __name__ == "__main__":
    ElectroCalcApp().run()
