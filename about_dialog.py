"""
about_dialog.py — About dialog for Speech Bubble Editor.
"""

import os

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt

from version import __version__, __app_name__, __org_name__, __copyright__
import lwl_support


def _resource_path(relative: str) -> str:
    import sys
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative)


class AboutDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"About {__app_name__}")
        self.setFixedWidth(460)
        self.setModal(True)
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 20)
        layout.setSpacing(12)

        # ── Logo ─────────────────────────────────────────────────────────
        logo_path = _resource_path(os.path.join("icons", "long-weekend-labs-logo.png"))
        if os.path.exists(logo_path):
            ratio = self.devicePixelRatioF()
            logo_pm = QPixmap(logo_path).scaledToWidth(
                round(140 * ratio), Qt.TransformationMode.SmoothTransformation)
            logo_pm.setDevicePixelRatio(ratio)
            logo_label = QLabel()
            logo_label.setPixmap(logo_pm)
            logo_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
            layout.addWidget(logo_label)

        # ── App name ─────────────────────────────────────────────────────
        name_label = QLabel(__app_name__)
        f = QFont()
        f.setPointSize(18)
        f.setBold(True)
        name_label.setFont(f)
        name_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        name_label.setStyleSheet("font-size: 22px; font-weight: 700;")
        layout.addWidget(name_label)

        # ── Version ──────────────────────────────────────────────────────
        ver_label = QLabel(f"Version {__version__}")
        f2 = QFont()
        f2.setPointSize(11)
        ver_label.setFont(f2)
        ver_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        ver_label.setStyleSheet("color: #c8c8c8;")
        layout.addWidget(ver_label)

        # ── Org / copyright ──────────────────────────────────────────────
        org_label = QLabel(f"{__org_name__}\n{__copyright__}")
        org_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        org_label.setStyleSheet("color: #c8c8c8; font-size: 12px;")
        layout.addWidget(org_label)

        # ── Divider ──────────────────────────────────────────────────────
        from PyQt6.QtWidgets import QFrame
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(line)

        # ── Project links ────────────────────────────────────────────────
        links_label = QLabel(
            '<a style="color: #ff8a5c;" href="https://longweekendlabs.app/apps/speech-bubble-editor/">'
            'longweekendlabs.app/apps/speech-bubble-editor</a><br>'
            '<a style="color: #ff8a5c;" href="https://github.com/longweekendlabs/speech-bubble-editor">'
            'github.com/longweekendlabs/speech-bubble-editor</a>'
        )
        links_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        links_label.setOpenExternalLinks(True)
        links_label.setStyleSheet("font-size: 12px;")
        layout.addWidget(links_label)

        # ── License ──────────────────────────────────────────────────────
        license_text = (
            "Official release builds: Windows, Linux and Apple Silicon Macs.\n\n"
            "Built with: Python · PyQt6 · OpenCV · FFmpeg · Pillow\n"
            "Free and open source · GPL-3.0"
        )
        lic_label = QLabel(license_text)
        lic_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        lic_label.setStyleSheet("color: #b8b8b8; font-size: 11px;")
        lic_label.setWordWrap(True)
        layout.addWidget(lic_label)

        # ── Support ──────────────────────────────────────────────────────
        layout.addWidget(lwl_support.SupportBox(self))

        # ── Close button ─────────────────────────────────────────────────
        close_btn = QPushButton("Close")
        close_btn.setFixedWidth(100)
        close_btn.clicked.connect(self.accept)
        h = QHBoxLayout()
        h.addStretch()
        h.addWidget(close_btn)
        h.addStretch()
        layout.addLayout(h)
