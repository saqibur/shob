from textual.app import App, ComposeResult
from textual.widgets import Footer, Header


class ShobTUI(App):
    def compose(self) -> ComposeResult:
        yield Header(show_clock=True, name="Shob")
        yield Footer()
