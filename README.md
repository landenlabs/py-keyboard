<table border="0">
  <tr>
    <td>
      <!-- VERSION -->v1.00.00<br>
      <!-- DATE -->02-Aug-2026<br>
      macOS &nbsp;|&nbsp; Windows<br>
      <a href="https://landenlabs.com">Home</a>
    </td>
    <td>
      <a href="https://landenlabs.com">
        <img src="screens/landenlabs_400.webp" width="300" alt="LanDen Labs">
      </a>
    </td>
  </tr>
</table>

<img src="icon.png" width="72" align="left" alt="Keyboard Tool icon">

# Keyboard Tool

Shows the name, decimal, and hex value of every key you press -- and clearly
flags Control, Alt/Option, Shift, and Windows/Command so you can tell how one
physical keyboard maps its modifiers differently between Windows and macOS.

**By [LanDen Labs](https://github.com/landenlabs) (2026)**

---

## Usage

Defaults to a terminal logger, no PyQt6 needed for that path:

```bash
pip install pynput
python3 keyboard-tool.py
```

```
Keyboard Tool v1.00.00 -- CLI key logger
Press keys to see name / decimal / hex.  Ctrl-C or Ctrl-Z to quit.

[PRESS]   ctrl_l           dec=59    hex=0x3B  [MODIFIER: CONTROL]
[PRESS]   'a'              dec=97    hex=0x61
[RELEASE] 'a'              dec=97    hex=0x61
[RELEASE] ctrl_l           dec=59    hex=0x3B  [MODIFIER: CONTROL]
```

Press **Ctrl-C** or **Ctrl-Z** to stop the logger.

<img src="screens/terminal.png" width="450" alt="Keyboard Tool terminal key logger">

Pass `--gui` for a PyQt6 window that shows the same information for the
current window's key events instead:

```bash
pip install PyQt6
python3 keyboard-tool.py --gui
```

<img src="screens/gui.png" width="700" alt="Keyboard Tool GUI window">

Notes:
- The CLI logger uses a global keyboard hook so it can see bare modifier
  key presses (no other key held). On macOS this requires granting your
  terminal/Python **Accessibility** or **Input Monitoring** permission the
  first time you run it (System Settings > Privacy & Security).
- The GUI reports the *physical* key regardless of platform: the Windows key
  and the Command key both show as `WINDOWS / COMMAND`, so the same key on
  the same physical keyboard reads the same way on both OSes.

## Requirements

```bash
pip install -r requirements.txt
```

## License

Apache License 2.0 -- see [LICENSE](LICENSE).
