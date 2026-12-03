"""Запуск SkyUI как Android-приложения (и как домашнего экрана)."""
from kivy.config import Config
Config.set("kivy", "exit_on_escape", "0")      # кнопка "назад" не закрывает ОС

from kivy.core.window import Window
import skyui_v39_2 as sky


class SkyUILauncher(sky.SkyUIApp):
    def build(self):
        root = super().build()
        Window.bind(on_keyboard=self._hw_key)
        return root

    def _hw_key(self, win, key, *args):
        if key == 27:                           # системная кнопка/жест "назад"
            try:
                self.nav.go_back()
            except Exception:
                pass
            return True                         # приложение не закрываем
        return False

    def on_pause(self):
        return True                             # работаем в фоне (музыка и т.д.)


if __name__ == "__main__":
    SkyUILauncher().run()
