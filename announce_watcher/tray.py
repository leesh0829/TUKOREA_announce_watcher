from pathlib import Path
from desktop_updates import mark_ready
from update_ui import updater, manual_update


def run_tray_app(restart_args=None):
    import pystray
    from PIL import Image
    image = Image.open(Path(__file__).resolve().parent.parent / "assets/branding/app-icon-v1/icon.png")
    def check(icon, item):
        manual_update(shutdown=icon.stop, args=restart_args)
    menu = pystray.Menu(pystray.MenuItem("업데이트 확인", check), pystray.MenuItem("종료", lambda icon, item: icon.stop()))
    icon = pystray.Icon("announce_watcher", image, "TUKOREA Announce Watcher", menu)
    def ready(icon):
        icon.visible = True
        mark_ready()
        updater.check_async(lambda found: __import__('logging').getLogger(__name__).info("Stable update %s available; use tray update menu", found["version"]))
    icon.run(setup=ready)
