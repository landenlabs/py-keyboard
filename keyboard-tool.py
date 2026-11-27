#!/usr/bin/env python3
# ----------------------------------------------------------------------
# Copyright (c) 2026 LanDen Labs - Dennis Lang
# https://landenlabs.com
# ----------------------------------------------------------------------
"""keyboard-tool - show the name, decimal, and hex value of every key you press.

Defaults to a terminal logger (needs the 'pynput' package) so you can check
key identity without opening a window; pass --gui for a PyQt6 window instead.
Written to compare how one physical keyboard maps its modifier keys
(Ctrl/Alt/Shift/Win-or-Cmd) differently between Windows and macOS.

CLI usage:
    python3 keyboard-tool.py            # log key presses/releases to stdout
    python3 keyboard-tool.py --gui      # open the PyQt6 window instead

In the CLI logger, press Ctrl-C or Ctrl-Z to stop.
"""

from __future__ import annotations

import argparse
import sys

VERSION = "v1.00.00"

APP_NAME = "Keyboard Tool"

# Ctrl-C / Ctrl-Z arrive from pynput as these control characters on the key
# that was held down while the modifier was active, on every OS pynput supports.
_EXIT_CHARS = {"\x03", "\x1a"}


def _modifier_label(name: str) -> str | None:
    """Return a friendly, platform-neutral label for a modifier key name."""
    n = name.lower()
    if "ctrl" in n or "control" in n:
        return "CONTROL"
    if "alt" in n or "option" in n:
        return "ALT / OPTION"
    if "shift" in n:
        return "SHIFT"
    if "cmd" in n or "win" in n or "super" in n:
        return "WINDOWS / COMMAND"
    return None


def run_cli() -> None:
    """Log every key press/release to stdout until Ctrl-C or Ctrl-Z."""
    try:
        from pynput import keyboard
    except ImportError:
        print("Error: the CLI logger needs the 'pynput' package.\n"
              "Install it with: pip install pynput", file=sys.stderr)
        sys.exit(1)

    print(f"{APP_NAME} {VERSION} -- CLI key logger")
    print("Press keys to see name / decimal / hex.  Ctrl-C or Ctrl-Z to quit.\n")

    def describe(key) -> str:
        name = getattr(key, "name", None)
        if name is not None:
            # pynput.keyboard.Key -- a special key (includes bare modifiers).
            vk = None
            try:
                vk = key.value.vk
            except AttributeError:
                pass
            label = _modifier_label(name)
            tag = f"  [MODIFIER: {label}]" if label else ""
            vk_str = f"dec={vk:<5} hex=0x{vk:04X}" if vk is not None else "dec=?     hex=?    "
            return f"{name:<16} {vk_str}{tag}"

        # pynput.keyboard.KeyCode -- a regular character key.
        vk = getattr(key, "vk", None)
        ch = getattr(key, "char", None)
        shown = repr(ch) if ch else str(key)
        vk_str = f"dec={vk:<5} hex=0x{vk:04X}" if vk is not None else "dec=?     hex=?    "
        return f"{shown:<16} {vk_str}"

    def is_exit_combo(key) -> bool:
        return getattr(key, "char", None) in _EXIT_CHARS

    def on_press(key):
        print(f"[PRESS]   {describe(key)}")
        if is_exit_combo(key):
            print("\nExit key combo detected -- stopping.")
            return False  # stop the listener

    def on_release(key):
        print(f"[RELEASE] {describe(key)}")

    listener = keyboard.Listener(on_press=on_press, on_release=on_release)
    listener.start()
    try:
        listener.join()
    except KeyboardInterrupt:
        print("\nInterrupted -- stopping.")
    print("Done.")


def run_gui() -> None:
    """Launch the PyQt6 window."""
    from PyQt6.QtCore import QCoreApplication, Qt
    from PyQt6.QtGui import QKeySequence
    from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QTextEdit, QVBoxLayout, QWidget

    # Report the *physical* Ctrl/Cmd key, not Qt's default macOS Ctrl<->Cmd
    # swap -- with this set, MetaModifier means Win key on Windows and Cmd
    # key on macOS, so the same physical key reports the same modifier flag
    # on both platforms.
    QCoreApplication.setAttribute(Qt.ApplicationAttribute.AA_MacDontSwapCtrlAndMeta, True)

    def modifier_labels(mods) -> list[str]:
        labels = []
        if mods & Qt.KeyboardModifier.ControlModifier:
            labels.append("CONTROL")
        if mods & Qt.KeyboardModifier.AltModifier:
            labels.append("ALT / OPTION")
        if mods & Qt.KeyboardModifier.ShiftModifier:
            labels.append("SHIFT")
        if mods & Qt.KeyboardModifier.MetaModifier:
            labels.append("WINDOWS / COMMAND")
        return labels

    class KeyLogWindow(QMainWindow):
        def __init__(self):
            super().__init__()
            self.setWindowTitle(f"{APP_NAME} - {VERSION} - LanDen Labs 2026")
            self.resize(720, 480)

            self.current = QLabel("Press any key...")
            self.current.setStyleSheet("font-size: 15px; padding: 8px;")

            self.log = QTextEdit()
            self.log.setReadOnly(True)
            self.log.setStyleSheet("font-family: Menlo, Consolas, monospace; font-size: 12px;")

            central = QWidget()
            layout = QVBoxLayout(central)
            layout.addWidget(self.current)
            layout.addWidget(self.log)
            self.setCentralWidget(central)

        def keyPressEvent(self, event):
            self._log_event("PRESS", event)

        def keyReleaseEvent(self, event):
            self._log_event("RELEASE", event)

        def _log_event(self, action, event):
            key_name = QKeySequence(event.key()).toString() or f"Key_{event.key()}"
            native_vk = event.nativeVirtualKey()
            mods = modifier_labels(event.modifiers())
            mod_str = f"   [MODIFIER: {', '.join(mods)}]" if mods else ""
            line = (
                f"[{action:<7}] {key_name:<14}"
                f"  qt.key=dec:{event.key():<6} hex:0x{event.key():04X}"
                f"  native=dec:{native_vk:<5} hex:0x{native_vk:04X}"
                f"{mod_str}"
            )
            self.current.setText(line)
            self.log.append(line)

    app = QApplication(sys.argv)
    win = KeyLogWindow()
    win.show()
    sys.exit(app.exec())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--gui", action="store_true", help="launch the PyQt6 window instead of the CLI logger")
    parser.add_argument("--version", action="version", version=f"{APP_NAME} {VERSION}")
    args = parser.parse_args()

    if args.gui:
        run_gui()
    else:
        run_cli()


if __name__ == "__main__":
    main()
