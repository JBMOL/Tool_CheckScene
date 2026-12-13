"""Maya Qt styling helpers for Scene Check Tool."""
from __future__ import annotations

from maya import OpenMayaUI

try:
    from PySide6 import QtWidgets
    from shiboken6 import wrapInstance
except ImportError:
    from PySide2 import QtWidgets
    from shiboken2 import wrapInstance


STYLE = """
QLabel[role="appName"] {
    color: #F7F8F8;
    font-size: 14px;
    font-weight: 700;
}
"""


def _widget(control, window=False):
    pointer = (
        OpenMayaUI.MQtUtil.findWindow(control)
        if window else OpenMayaUI.MQtUtil.findControl(control)
    )
    if not pointer:
        raise RuntimeError("Could not find Maya UI control: {}".format(control))
    return wrapInstance(int(pointer), QtWidgets.QWidget)


def tag(control, role):
    widget = _widget(control)
    widget.setProperty("role", role)
    widget.style().unpolish(widget)
    widget.style().polish(widget)


def apply(window):
    _widget(window, window=True).setStyleSheet(STYLE)
