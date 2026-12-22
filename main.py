import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput


class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=10, **kwargs)
        self.expenses = []

        self.add_widget(Label(text="Catatan Pengeluaran", font_size=24, size_hint_y=None, height=48))

        self.name_input = TextInput(
            hint_text="Nama pengeluaran",
            multiline=False,
            size_hint_y=None,
            height=48,
        )
        self.add_widget(self.name_input)

        self.amount_input = TextInput(
            hint_text="Jumlah (Rp)",
            input_filter="int",
            multiline=False,
            size_hint_y=None,
            height=48,
        )
        self.add_widget(self.amount_input)

        add_button = Button(text="Tambah", size_hint_y=None, height=48)
        add_button.bind(on_press=self.add_expense)
        self.add_widget(add_button)

        self.message_label = Label(text="", size_hint_y=None, height=32)
        self.add_widget(self.message_label)

        self.expenses_label = Label(text="", halign="left", valign="top")
        self.expenses_label.bind(size=self._update_text_size)
        self.add_widget(self.expenses_label)

        self.load_expenses()
        self.refresh_expenses()

    def _update_text_size(self, label, size):
        label.text_size = size

    def _expenses_file(self):
        return os.path.join(App.get_running_app().user_data_dir, "pengeluaran.txt")

    def load_expenses(self):
        path = self._expenses_file()
        if not os.path.exists(path):
            return

        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                name, separator, amount = line.rstrip("\n").rpartition(",")
                if separator:
                    try:
                        self.expenses.append((name, int(amount.strip())))
                    except ValueError:
                        continue

    def save_expenses(self):
        with open(self._expenses_file(), "w", encoding="utf-8") as file:
            for name, amount in self.expenses:
                file.write("{}, {}\n".format(name, amount))

    def add_expense(self, _button):
        name = self.name_input.text.strip()
        amount_text = self.amount_input.text.strip()
        if not name or not amount_text:
            self.message_label.text = "Isi nama dan jumlah pengeluaran."
            return

        amount = int(amount_text)
        self.expenses.append((name, amount))
        self.save_expenses()
        self.name_input.text = ""
        self.amount_input.text = ""
        self.message_label.text = "Pengeluaran berhasil ditambahkan."
        self.refresh_expenses()

    def refresh_expenses(self):
        lines = [
            "{}. {} - Rp {}".format(index, name, amount)
            for index, (name, amount) in enumerate(self.expenses, 1)
        ]
        total = sum(amount for _, amount in self.expenses)
        if lines:
            lines.append("")
        lines.append("Total: Rp {}".format(total))
        self.expenses_label.text = "\n".join(lines)


class CatatanHarianApp(App):
    def build(self):
        return MainLayout()


if __name__ == "__main__":
    CatatanHarianApp().run()
