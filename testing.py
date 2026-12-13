import calendar
import datetime
import json
import os
import sys

from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QPoint,
    QPointF,
    QPropertyAnimation,
    QRectF,
    QSize,
    Qt,
    QTimer,
)
from PySide6.QtGui import (
    QColor,
    QFont,
    QIntValidator,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
)
from PySide6.QtWidgets import (
    QAbstractButton,
    QApplication,
    QCheckBox,
    QFileDialog,
    QFrame,
    QGraphicsBlurEffect,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

LOG_FILE = "study_logs.json"
BG_DIR = "backgrounds"
MEDIA_DIR = "assets"
APP_CORNER_RADIUS = 26.0
SHADOW_MARGIN = 14

THEMES = [
    {
        "name": "Navy Lime",
        "shell_bg": "#25394e",
        "top_btn_bg": "#b9d89c",
        "top_btn_fg": "#1e3226",
        "top_btn_hover_bg": "#8bc34a",
        "top_btn_hover_fg": "#111827",
        "card_top": "#a3c684",
        "card_mid": "#b9d89c",
        "card_bot": "#92b573",
        "header_fg": "#1e3226",
        "switch_track": "#b9d89c",
        "switch_border": "#1a242f",
        "switch_thumb_on": "#8bc34a",
        "switch_thumb_off": "#25394e",
        "input_fg": "#1b2620",
        "input_line": "#2d4235",
        "checkbox_checked": "#689f38",
        "checkbox_border": "#1e3226",
        "heatmap_box_bg": "#25394e",
        "day_header_fg": "#b9d89c",
        "month_title_fg": "#1e3226",
        "mini_nav_bg": "#9ec27e",
        "mini_nav_fg": "#1b2620",
        "legend_fg": "#1e3226",
        "heatmap_levels": ["#d9d9d9", "#c5e1a5", "#9ccc65", "#7cb342", "#558b2f"],
        "heatmap_num_fg": "#1b2620",
        "timer_top": "#a3c684",
        "timer_mid": "#b9d89c",
        "timer_bot": "#92b573",
        "timer_fg": "#1e3226",
        "accent": "#3F4D67",
        "accent_hover": "#283141",
        "icon_fg": "#e8f5e9",
        "mini_outer_bg": "#25394e",
        "mini_cream_bg": "#b9d89c",
        "mini_screen_bg": "#25394e",
        "mini_time_fg": "#b9d89c",
        "mini_half_bg": "#b9d89c",
        "mini_half_hover": "#a3c684",
        "mini_half_icon": "#25394e",
        "popup_bg": "#b9d89c",
        "popup_border": "#1e3226",
        "popup_title_fg": "#1e3226",
        "popup_body_fg": "#1b2620",
    },
    {
        "name": "Navy Orange",
        "shell_bg": "#25394e",
        "top_btn_bg": "#e6d4b8",
        "top_btn_fg": "#8c4f32",
        "top_btn_hover_bg": "#ff8c52",
        "top_btn_hover_fg": "#ffffff",
        "card_top": "#cbb696",
        "card_mid": "#e6d4b8",
        "card_bot": "#bfa886",
        "header_fg": "#8c4f32",
        "switch_track": "#e6d4b8",
        "switch_border": "#1a242f",
        "switch_thumb_on": "#ff8c52",
        "switch_thumb_off": "#25394e",
        "input_fg": "#1f2937",
        "input_line": "#4b4237",
        "checkbox_checked": "#ff7e3e",
        "checkbox_border": "#8c4f32",
        "heatmap_box_bg": "#25394e",
        "day_header_fg": "#ff8c52",
        "month_title_fg": "#8c4f32",
        "mini_nav_bg": "#cbb594",
        "mini_nav_fg": "#1f2937",
        "legend_fg": "#8c4f32",
        "heatmap_levels": ["#d9d9d9", "#ffb38a", "#ff9159", "#ff742e", "#ff5e0e"],
        "heatmap_num_fg": "#25394e",
        "timer_top": "#cbb696",
        "timer_mid": "#e6d4b8",
        "timer_bot": "#bfa886",
        "timer_fg": "#8c4f32",
        "accent": "#ff8c52",
        "accent_hover": "#ff7e3e",
        "icon_fg": "#e6d4b8",
        "mini_outer_bg": "#25394e",
        "mini_cream_bg": "#e6d4b8",
        "mini_screen_bg": "#25394e",
        "mini_time_fg": "#ff8c52",
        "mini_half_bg": "#f28282",
        "mini_half_hover": "#ff7b7b",
        "mini_half_icon": "#e6d4b8",
        "popup_bg": "#e6d4b8",
        "popup_border": "#8c4f32",
        "popup_title_fg": "#8c4f32",
        "popup_body_fg": "#1f2937",
    },
    {
        "name": "Plum Blush",
        "shell_bg": "#e7c6dc",
        "top_btn_bg": "#5b2a66",
        "top_btn_fg": "#f7e6f0",
        "top_btn_hover_bg": "#7b3b8a",
        "top_btn_hover_fg": "#ffffff",
        "card_top": "#d8c3a5",
        "card_mid": "#ead8bc",
        "card_bot": "#c9b393",
        "header_fg": "#6a2c70",
        "switch_track": "#ead8bc",
        "switch_border": "#4b2354",
        "switch_thumb_on": "#7b3b8a",
        "switch_thumb_off": "#4b2354",
        "input_fg": "#2b1630",
        "input_line": "#5b2a66",
        "checkbox_checked": "#7b3b8a",
        "checkbox_border": "#4b2354",
        "heatmap_box_bg": "#d8b4d8",
        "day_header_fg": "#4b2354",
        "month_title_fg": "#6a2c70",
        "mini_nav_bg": "#d8c3a5",
        "mini_nav_fg": "#2b1630",
        "legend_fg": "#6a2c70",
        "heatmap_levels": ["#e8e0e8", "#d1a3d1", "#b57bb5", "#8e4e8e", "#5b2a66"],
        "heatmap_num_fg": "#2b1630",
        "timer_top": "#d8c3a5",
        "timer_mid": "#ead8bc",
        "timer_bot": "#c9b393",
        "timer_fg": "#6a2c70",
        "accent": "#5b2a66",
        "accent_hover": "#7b3b8a",
        "icon_fg": "#f7e6f0",
        "mini_outer_bg": "#4b2354",
        "mini_cream_bg": "#e7c6dc",
        "mini_screen_bg": "#f7eef5",
        "mini_time_fg": "#6a2c70",
        "mini_half_bg": "#4b2354",
        "mini_half_hover": "#6a2c70",
        "mini_half_icon": "#f7e6f0",
        "popup_bg": "#ead8bc",
        "popup_border": "#6a2c70",
        "popup_title_fg": "#6a2c70",
        "popup_body_fg": "#2b1630",
    },
    {
        "name": "Mint Gold",
        "shell_bg": "#cdeed2",
        "top_btn_bg": "#2c3e50",
        "top_btn_fg": "#f7c242",
        "top_btn_hover_bg": "#f7c242",
        "top_btn_hover_fg": "#1e293b",
        "card_top": "#ece6d8",
        "card_mid": "#f7f3e8",
        "card_bot": "#dfd8c8",
        "header_fg": "#2c3e50",
        "switch_track": "#f7f3e8",
        "switch_border": "#2c3e50",
        "switch_thumb_on": "#f7c242",
        "switch_thumb_off": "#2c3e50",
        "input_fg": "#1e293b",
        "input_line": "#475569",
        "checkbox_checked": "#f7c242",
        "checkbox_border": "#2c3e50",
        "heatmap_box_bg": "#1f2428",
        "day_header_fg": "#f7c242",
        "month_title_fg": "#2c3e50",
        "mini_nav_bg": "#e2dacb",
        "mini_nav_fg": "#1e293b",
        "legend_fg": "#f7c242",
        "heatmap_levels": ["#e5e7eb", "#fde68a", "#fcd34d", "#fbbf24", "#f59e0b"],
        "heatmap_num_fg": "#1e293b",
        "timer_top": "#e5e7eb",
        "timer_mid": "#f3f4f6",
        "timer_bot": "#d1d5db",
        "timer_fg": "#111827",
        "accent": "#f7c242",
        "accent_hover": "#eab308",
        "icon_fg": "#111827",
        "mini_outer_bg": "#8fae96",
        "mini_cream_bg": "#cdeed2",
        "mini_screen_bg": "#eef9f0",
        "mini_time_fg": "#111827",
        "mini_half_bg": "#f7c242",
        "mini_half_hover": "#eab308",
        "mini_half_icon": "#111827",
        "popup_bg": "#f7f3e8",
        "popup_border": "#2c3e50",
        "popup_title_fg": "#2c3e50",
        "popup_body_fg": "#1e293b",
    },
    {
        "name": "Mono Ink",
        "shell_bg": "#ffffff",
        "top_btn_bg": "#111111",
        "top_btn_fg": "#ffffff",
        "top_btn_hover_bg": "#333333",
        "top_btn_hover_fg": "#ffffff",
        "card_top": "#c8c8c8",
        "card_mid": "#d4d4d4",
        "card_bot": "#b8b8b8",
        "header_fg": "#111111",
        "switch_track": "#d4d4d4",
        "switch_border": "#111111",
        "switch_thumb_on": "#111111",
        "switch_thumb_off": "#666666",
        "input_fg": "#111111",
        "input_line": "#222222",
        "checkbox_checked": "#111111",
        "checkbox_border": "#111111",
        "heatmap_box_bg": "#e5e5e5",
        "day_header_fg": "#111111",
        "month_title_fg": "#111111",
        "mini_nav_bg": "#bdbdbd",
        "mini_nav_fg": "#111111",
        "legend_fg": "#111111",
        "heatmap_levels": ["#f3f4f6", "#d1d5db", "#9ca3af", "#4b5563", "#111111"],
        "heatmap_num_fg": "#111111",
        "timer_top": "#cfd4dc",
        "timer_mid": "#dfe3e8",
        "timer_bot": "#bfc5ce",
        "timer_fg": "#111111",
        "accent": "#111111",
        "accent_hover": "#333333",
        "icon_fg": "#ffffff",
        "mini_outer_bg": "#6b6b6b",
        "mini_cream_bg": "#ffffff",
        "mini_screen_bg": "#d4d4d4",
        "mini_time_fg": "#111111",
        "mini_half_bg": "#111111",
        "mini_half_hover": "#333333",
        "mini_half_icon": "#ffffff",
        "popup_bg": "#d4d4d4",
        "popup_border": "#111111",
        "popup_title_fg": "#111111",
        "popup_body_fg": "#111111",
    },
]


class ToggleSwitch(QAbstractButton):
    """Switch bentuk rounded rectangle untuk pojok kanan atas kartu."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(48, 24)
        self._thumb_w = 22.0
        self._thumb_h = 18.0
        self._min_x = 3.0
        self._max_x = float(self.width()) - self._thumb_w - 3.0
        self._offset = self._min_x

        self._track_color = QColor("#e6d4b8")
        self._border_color = QColor("#1a242f")
        self._thumb_on = QColor("#ff8c52")
        self._thumb_off = QColor("#25394e")

        self._anim = QPropertyAnimation(self, b"offset", self)
        self._anim.setDuration(160)
        self._anim.setEasingCurve(QEasingCurve.InOutCubic)
        self.toggled.connect(self._animate_toggle)

    def apply_theme_colors(self, track: str, border: str, thumb_on: str, thumb_off: str):
        self._track_color = QColor(track)
        self._border_color = QColor(border)
        self._thumb_on = QColor(thumb_on)
        self._thumb_off = QColor(thumb_off)
        self.update()

    def sizeHint(self) -> QSize:
        return QSize(48, 24)

    def get_offset(self) -> float:
        return self._offset

    def set_offset(self, value: float):
        self._offset = value
        self.update()

    offset = Property(float, get_offset, set_offset)

    def _animate_toggle(self, checked: bool):
        self._anim.stop()
        self._anim.setStartValue(self._offset)
        end_val = self._max_x if checked else self._min_x
        self._anim.setEndValue(end_val)
        self._anim.start()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        thumb_color = self._thumb_on if self.isChecked() else self._thumb_off

        track_rect = QRectF(1.0, 1.0, self.width() - 2.0, self.height() - 2.0)
        painter.setPen(QPen(self._border_color, 1.5))
        painter.setBrush(self._track_color)
        painter.drawRoundedRect(track_rect, 11.0, 11.0)

        top_y = (self.height() - self._thumb_h) / 2.0
        thumb_rect = QRectF(self._offset, top_y, self._thumb_w, self._thumb_h)
        painter.setPen(Qt.NoPen)
        painter.setBrush(thumb_color)
        painter.drawRoundedRect(thumb_rect, 8.0, 8.0)


class SideTriangleButton(QPushButton):
    """Tombol segitiga kiri/kanan di samping lingkaran."""

    def __init__(self, direction: str = "left", parent=None):
        super().__init__(parent)
        self.direction = direction
        self.setCursor(Qt.PointingHandCursor)
        self._color = QColor("#ff8c52")
        self._hover_color = QColor("#ff7e3e")

    def apply_theme_colors(self, normal: str, hover: str):
        self._color = QColor(normal)
        self._hover_color = QColor(hover)
        self.update()

    def _build_triangle_path(self, rect: QRectF) -> QPainterPath:
        tri_h = rect.height() * 0.40
        tri_w = tri_h * 0.88
        cx = rect.center().x()
        cy = rect.center().y()
        half_h = tri_h / 2.0

        if self.direction == "left":
            p_tip = QPointF(cx - tri_w / 2.0, cy)
            p_top = QPointF(cx + tri_w / 2.0, cy - half_h)
            p_bot = QPointF(cx + tri_w / 2.0, cy + half_h)
        else:
            p_tip = QPointF(cx + tri_w / 2.0, cy)
            p_top = QPointF(cx - tri_w / 2.0, cy - half_h)
            p_bot = QPointF(cx - tri_w / 2.0, cy + half_h)

        path = QPainterPath()
        path.moveTo(p_tip)
        path.lineTo(p_top)
        path.lineTo(p_bot)
        path.closeSubpath()
        return path

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = QRectF(self.rect())
        color = self._hover_color if self.underMouse() else self._color
        tri_path = self._build_triangle_path(rect)

        painter.setBrush(color)
        painter.setPen(QPen(color, 2.2, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        painter.drawPath(tri_path)


class CenterPlayPauseButton(QPushButton):
    """Tombol lingkaran tengah dengan ikon Play & Pause."""

    def __init__(self, is_playing: bool = False, parent=None):
        super().__init__(parent)
        self.is_playing = is_playing
        self.setCursor(Qt.PointingHandCursor)
        self._circle_color = QColor("#ff8c52")
        self._hover_color = QColor("#ff7e3e")
        self._icon_color = QColor("#e6d4b8")

    def apply_theme_colors(self, circle: str, hover: str, icon: str):
        self._circle_color = QColor(circle)
        self._hover_color = QColor(hover)
        self._icon_color = QColor(icon)
        self.update()

    def set_playing(self, playing: bool):
        self.is_playing = playing
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        diameter = float(min(self.width(), self.height()))
        circle_rect = QRectF(
            (self.width() - diameter) / 2.0,
            (self.height() - diameter) / 2.0,
            diameter,
            diameter,
        )

        circle_color = self._hover_color if self.underMouse() else self._circle_color
        painter.setPen(Qt.NoPen)
        painter.setBrush(circle_color)
        painter.drawEllipse(circle_rect)

        cx = circle_rect.center().x()
        cy = circle_rect.center().y()
        painter.setBrush(self._icon_color)

        if not self.is_playing:
            tri_h = diameter * 0.36
            tri_w = tri_h * 0.92
            offset_x = diameter * 0.035
            half_h = tri_h / 2.0

            p_top = QPointF(cx - tri_w / 2.0 + offset_x, cy - half_h)
            p_right = QPointF(cx + tri_w / 2.0 + offset_x, cy)
            p_bot = QPointF(cx - tri_w / 2.0 + offset_x, cy + half_h)

            tri_path = QPainterPath()
            tri_path.moveTo(p_top)
            tri_path.lineTo(p_right)
            tri_path.lineTo(p_bot)
            tri_path.closeSubpath()

            pen_width = max(2.0, diameter * 0.03)
            painter.setPen(
                QPen(self._icon_color, pen_width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            )
            painter.drawPath(tri_path)
        else:
            bar_h = diameter * 0.38
            bar_w = diameter * 0.115
            gap = diameter * 0.095
            radius = bar_w * 0.35
            top_y = cy - bar_h / 2.0

            left_bar = QRectF(cx - gap / 2.0 - bar_w, top_y, bar_w, bar_h)
            right_bar = QRectF(cx + gap / 2.0, top_y, bar_w, bar_h)

            painter.setPen(Qt.NoPen)
            painter.drawRoundedRect(left_bar, radius, radius)
            painter.drawRoundedRect(right_bar, radius, radius)


class MiniHalfCircleToggle(QPushButton):
    """Setengah lingkaran di tepi bawah untuk Play / Pause."""

    def __init__(self, is_playing: bool = False, parent=None):
        super().__init__(parent)
        self.is_playing = is_playing
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(76, 36)
        self._fill_color = QColor("#f28282")
        self._hover_color = QColor("#ff7b7b")
        self._icon_color = QColor("#e6d4b8")

    def apply_theme_colors(self, fill: str, hover: str, icon: str):
        self._fill_color = QColor(fill)
        self._hover_color = QColor(hover)
        self._icon_color = QColor(icon)
        self.update()

    def set_playing(self, playing: bool):
        self.is_playing = playing
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        fill_color = self._hover_color if self.underMouse() else self._fill_color

        w = float(self.width())
        h = float(self.height())
        arc_rect = QRectF(0.0, 0.0, w, h * 2.0)
        path = QPainterPath()
        path.moveTo(0.0, h)
        path.arcTo(arc_rect, 180.0, -180.0)
        path.closeSubpath()

        painter.setPen(Qt.NoPen)
        painter.setBrush(fill_color)
        painter.drawPath(path)

        cx = w / 2.0
        cy = h * 0.66
        painter.setBrush(self._icon_color)

        if not self.is_playing:
            tri_h = 15.0
            tri_w = 13.0
            p_top = QPointF(cx - tri_w / 2.0 + 1.5, cy - tri_h / 2.0)
            p_right = QPointF(cx + tri_w / 2.0 + 1.5, cy)
            p_bot = QPointF(cx - tri_w / 2.0 + 1.5, cy + tri_h / 2.0)

            tri = QPainterPath()
            tri.moveTo(p_top)
            tri.lineTo(p_right)
            tri.lineTo(p_bot)
            tri.closeSubpath()
            painter.drawPath(tri)
        else:
            bar_h = 15.0
            bar_w = 4.5
            gap = 4.2
            top_y = cy - bar_h / 2.0
            painter.drawRoundedRect(
                QRectF(cx - gap / 2.0 - bar_w, top_y, bar_w, bar_h), 1.8, 1.8
            )
            painter.drawRoundedRect(
                QRectF(cx + gap / 2.0, top_y, bar_w, bar_h), 1.8, 1.8
            )


class MiniTimerWidget(QWidget):
    """Versi kecil aplikasi dengan tombol setengah lingkaran bermula dari tepi bawah kotak luar."""

    def __init__(self, main_window: "TicklyPomodoroApp"):
        super().__init__()
        self.main_window = main_window
        self._drag_pos = QPoint()

        self.setWindowTitle("Tickly Mini Timer")
        self.setFixedSize(356, 166)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        self._build_ui()
        self.apply_theme(THEMES[0])
        self.sync_from_main()

    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)
        outer.setSpacing(0)

        self.outer_frame = QFrame()
        self.outer_frame.setObjectName("miniOuterFrame")
        shadow = QGraphicsDropShadowEffect(self.outer_frame)
        shadow.setBlurRadius(18.0)
        shadow.setOffset(0.0, 5.0)
        shadow.setColor(QColor(0, 0, 0, 145))
        self.outer_frame.setGraphicsEffect(shadow)

        frame_layout = QVBoxLayout(self.outer_frame)
        frame_layout.setContentsMargins(12, 8, 12, 10)
        frame_layout.setSpacing(4)

        top_bar = QHBoxLayout()
        top_bar.setContentsMargins(0, 0, 0, 0)
        self.restore_btn = QPushButton("+")
        self.restore_btn.setObjectName("miniRestoreBtn")
        self.restore_btn.setFixedSize(24, 24)
        self.restore_btn.setCursor(Qt.PointingHandCursor)
        self.restore_btn.setToolTip("Kembali ke tampilan penuh")
        self.restore_btn.clicked.connect(self._return_to_full_view)
        top_bar.addWidget(self.restore_btn)
        top_bar.addStretch()
        frame_layout.addLayout(top_bar)

        self.cream_box = QFrame()
        self.cream_box.setObjectName("miniCreamBox")
        cream_layout = QVBoxLayout(self.cream_box)
        cream_layout.setContentsMargins(8, 8, 8, 8)
        cream_layout.setSpacing(0)

        self.dark_screen = QFrame()
        self.dark_screen.setObjectName("miniDarkScreen")
        screen_layout = QVBoxLayout(self.dark_screen)
        screen_layout.setContentsMargins(10, 4, 10, 4)

        self.time_label = QLabel("20 : 00")
        self.time_label.setObjectName("miniTimeLabel")
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setFont(QFont("Sans Serif", 28, QFont.Bold))
        screen_layout.addWidget(self.time_label)

        cream_layout.addWidget(self.dark_screen)
        frame_layout.addWidget(self.cream_box, stretch=1)

        self.half_toggle = MiniHalfCircleToggle(is_playing=False, parent=self.outer_frame)
        self.half_toggle.clicked.connect(self.main_window._toggle_play_pause)
        self.half_toggle.raise_()

        outer.addWidget(self.outer_frame)
        self._position_half_toggle()

    def apply_theme(self, theme: dict):
        self.outer_frame.setStyleSheet(
            f"""
            QFrame#miniOuterFrame {{
                background-color: {theme["mini_outer_bg"]};
                border-radius: 18px;
                border: none;
            }}
            QPushButton#miniRestoreBtn {{
                background-color: {theme["top_btn_bg"]};
                color: {theme["top_btn_fg"]};
                border: none;
                border-radius: 12px;
                font-size: 14px;
                font-weight: bold;
                padding: 0px;
            }}
            QPushButton#miniRestoreBtn:hover {{
                background-color: {theme["top_btn_hover_bg"]};
                color: {theme["top_btn_hover_fg"]};
            }}
            QFrame#miniCreamBox {{
                background-color: {theme["mini_cream_bg"]};
                border-radius: 12px;
                border: none;
            }}
            QFrame#miniDarkScreen {{
                background-color: {theme["mini_screen_bg"]};
                border-radius: 10px;
                border: none;
            }}
            QLabel#miniTimeLabel {{
                color: {theme["mini_time_fg"]};
                background: transparent;
                border: none;
            }}
            """
        )
        self.half_toggle.apply_theme_colors(
            theme["mini_half_bg"],
            theme["mini_half_hover"],
            theme["mini_half_icon"],
        )

    def _position_half_toggle(self):
        if hasattr(self, "outer_frame") and hasattr(self, "half_toggle"):
            x = (self.outer_frame.width() - self.half_toggle.width()) // 2
            y = self.outer_frame.height() - self.half_toggle.height()
            self.half_toggle.move(max(0, x), max(0, y))
            self.half_toggle.raise_()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(0, self._position_half_toggle)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._position_half_toggle()

    def sync_from_main(self):
        if (
            self.main_window.is_running
            or self.main_window.is_paused
            or self.main_window.phase == "ISTIRAHAT"
        ):
            display_text = self.main_window._format_mm_ss(self.main_window.remaining_seconds)
        else:
            display_text = f"{self.main_window.study_minutes:02d} : 00"
        self.time_label.setText(display_text)
        self.half_toggle.set_playing(self.main_window.is_running)

    def _return_to_full_view(self):
        self.hide()
        self.main_window.restore_from_mini()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton and not self._drag_pos.isNull():
            self.move(event.globalPosition().toPoint() - self._drag_pos)
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self._drag_pos = QPoint()
        super().mouseReleaseEvent(event)


class StreakBadgeWidget(QWidget):
    """Logo api streak: abu jika 0 (kosong), merah jika aktif."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._streak_days = 0
        self.setFixedSize(70, 56)

    def set_streak_days(self, days: int):
        self._streak_days = max(0, int(days))
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        is_active = self._streak_days > 0
        main_color = QColor("#e53935") if is_active else QColor("#8e959e")
        inner_color = QColor("#ff8a65") if is_active else QColor("#b0b7c0")

        cx = self.width() / 2.0

        flame = QPainterPath()
        flame.moveTo(cx, 3.0)
        flame.cubicTo(cx + 12.0, 9.5, cx + 13.5, 20.5, cx + 8.0, 27.5)
        flame.cubicTo(cx + 6.5, 25.0, cx + 5.5, 23.0, cx + 4.5, 21.5)
        flame.cubicTo(cx + 4.0, 26.0, cx + 0.5, 29.0, cx - 2.5, 29.0)
        flame.cubicTo(cx - 9.5, 29.0, cx - 12.0, 21.0, cx - 7.5, 13.5)
        flame.cubicTo(cx - 5.0, 9.5, cx - 2.0, 6.0, cx, 3.0)
        flame.closeSubpath()

        painter.setPen(Qt.NoPen)
        painter.setBrush(main_color)
        painter.drawPath(flame)

        inner_flame = QPainterPath()
        inner_flame.moveTo(cx + 0.5, 14.0)
        inner_flame.cubicTo(cx + 5.5, 18.0, cx + 5.5, 24.5, cx + 1.0, 27.5)
        inner_flame.cubicTo(cx - 3.0, 27.5, cx - 4.5, 23.0, cx - 2.0, 19.0)
        inner_flame.cubicTo(cx - 1.0, 17.2, cx - 0.2, 15.5, cx + 0.5, 14.0)
        inner_flame.closeSubpath()

        painter.setBrush(inner_color)
        painter.drawPath(inner_flame)

        painter.setPen(main_color)
        font = QFont("Sans Serif", 13, QFont.Bold)
        painter.setFont(font)
        text_rect = QRectF(0.0, 31.0, float(self.width()), 23.0)
        painter.drawText(text_rect, Qt.AlignHCenter | Qt.AlignVCenter, str(self._streak_days))


class DayDetailOverlay(QWidget):
    """Overlay pop-up berukuran 2/3 layar aplikasi di tengah layar."""

    def __init__(
        self,
        date_str: str,
        entries: list,
        media_images: list,
        theme: dict,
        on_close_callback=None,
        parent=None,
    ):
        super().__init__(parent)
        self._on_close_callback = on_close_callback
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet("background-color: rgba(15, 23, 42, 95);")

        self.card = QFrame(self)
        self.card.setObjectName("popupCard")

        shadow = QGraphicsDropShadowEffect(self.card)
        shadow.setBlurRadius(24.0)
        shadow.setOffset(0.0, 8.0)
        shadow.setColor(QColor(0, 0, 0, 175))
        self.card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self.card)
        layout.setContentsMargins(14, 12, 14, 14)
        layout.setSpacing(8)

        total_min = sum(item.get("minutes", 0) for item in entries)

        header = QHBoxLayout()
        title_lbl = QLabel(f"{date_str} • {total_min} mnt")
        title_lbl.setObjectName("popupTitle")

        close_btn = QPushButton("✕")
        close_btn.setObjectName("popupCloseBtn")
        close_btn.setFixedSize(22, 22)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.clicked.connect(self.dismiss)

        header.addWidget(title_lbl)
        header.addStretch()
        header.addWidget(close_btn)
        layout.addLayout(header)

        img_lbl = QLabel()
        img_lbl.setFixedSize(44, 44)
        img_lbl.setAlignment(Qt.AlignCenter)
        loaded_img = False
        if media_images:
            pm = QPixmap(media_images[0])
            if not pm.isNull():
                img_lbl.setPixmap(
                    pm.scaled(44, 44, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                )
                loaded_img = True
        if not loaded_img:
            img_lbl.setText("★")
            img_lbl.setStyleSheet(
                f"color: {theme['popup_title_fg']}; font-size: 22px; font-weight: bold; background: transparent;"
            )
        layout.addWidget(img_lbl, alignment=Qt.AlignHCenter)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        body_lbl = QLabel(self._format_day_details(entries))
        body_lbl.setObjectName("popupBody")
        body_lbl.setWordWrap(True)
        body_lbl.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        scroll.setWidget(body_lbl)

        layout.addWidget(scroll, stretch=1)

        self.card.setStyleSheet(
            f"""
            QFrame#popupCard {{
                background-color: {theme["popup_bg"]};
                border: 2px solid {theme["popup_border"]};
                border-radius: 14px;
            }}
            QLabel#popupTitle {{
                color: {theme["popup_title_fg"]};
                font-weight: bold;
                font-size: 12px;
                background: transparent;
            }}
            QPushButton#popupCloseBtn {{
                background-color: {theme["accent"]};
                color: {theme["icon_fg"]};
                border-radius: 11px;
                font-size: 11px;
                font-weight: bold;
                padding: 0px;
            }}
            QPushButton#popupCloseBtn:hover {{
                background-color: {theme["accent_hover"]};
            }}
            QLabel#popupBody {{
                color: {theme["popup_body_fg"]};
                font-size: 11px;
                background: transparent;
            }}
            """
        )

        self.reposition()

    def reposition(self):
        if self.parentWidget() is None:
            return
        parent_rect = self.parentWidget().rect()
        self.setGeometry(parent_rect)

        popup_w = max(200, int(parent_rect.width() * 2 / 3))
        popup_h = max(220, int(parent_rect.height() * 2 / 3))
        popup_x = (parent_rect.width() - popup_w) // 2
        popup_y = (parent_rect.height() - popup_h) // 2
        self.card.setGeometry(popup_x, popup_y, popup_w, popup_h)

    def mousePressEvent(self, event):
        if not self.card.geometry().contains(event.position().toPoint()):
            self.dismiss()
            return
        super().mousePressEvent(event)

    def dismiss(self):
        cb = self._on_close_callback
        self._on_close_callback = None
        self.hide()
        self.deleteLater()
        if callable(cb):
            cb()

    def _format_day_details(self, entries: list) -> str:
        if not entries:
            return "Belum ada catatan pembelajaran pada tanggal ini."

        blocks = []
        for idx, item in enumerate(entries, start=1):
            activity = item.get("activity", "Sesi Belajar")
            minutes = item.get("minutes", 0)
            goals = item.get("goals", [])
            line = f"{idx}. {activity} ({minutes} mnt)"
            if goals:
                goals_text = "\n   • " + "\n   • ".join(goals)
                line += f"\n   Goal:{goals_text}"
            blocks.append(line)
        return "\n\n".join(blocks)


class AppShellWidget(QWidget):
    """Wadah utama aplikasi yang menggambar latar belakang tema & merender PNG."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.bg_pixmap = None
        self.fallback_color = QColor("#25394e")

    def set_bg_pixmap(self, pm: QPixmap | None):
        self.bg_pixmap = pm
        self.update()

    def set_fallback_color(self, hex_color: str):
        self.fallback_color = QColor(hex_color)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        path = QPainterPath()
        rect = QRectF(0.0, 0.0, float(self.width()), float(self.height()))
        path.addRoundedRect(rect, APP_CORNER_RADIUS, APP_CORNER_RADIUS)
        painter.setClipPath(path)

        if self.bg_pixmap and not self.bg_pixmap.isNull():
            scaled = self.bg_pixmap.scaled(
                self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation
            )
            x = (self.width() - scaled.width()) // 2
            y = (self.height() - scaled.height()) // 2
            painter.drawPixmap(x, y, scaled)
        else:
            painter.fillRect(self.rect(), self.fallback_color)


class TicklyPomodoroApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tickly Pomodoro & Progress Tracker")
        self.setFixedSize(354 + SHADOW_MARGIN * 2, 650 + SHADOW_MARGIN * 2)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        self._drag_pos = QPoint()
        self._active_popup = None
        self.mini_widget = None

        self.theme_index = 0
        self.current_theme = THEMES[self.theme_index]

        today = datetime.date.today()
        self.current_year = today.year
        self.current_month = today.month
        self.selected_date_str = today.strftime("%Y-%m-%d")

        self.study_logs = self._load_logs(today)

        self.bg_images = self._discover_png_files(BG_DIR)
        self.bg_index = 0
        self.current_bg_pixmap = None
        if self.bg_images:
            self._load_bg_pixmap(self.bg_images[0])

        self.media_images = self._discover_png_files(MEDIA_DIR)

        self.phase = "BELAJAR"
        self.is_running = False
        self.is_paused = False
        self.study_minutes = 20
        self.study_total_seconds = self.study_minutes * 60
        self.break_total_seconds = self._calc_break_seconds(self.study_minutes)
        self.remaining_seconds = self.study_total_seconds

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self._on_tick)

        self._build_ui()
        self._apply_theme(self.current_theme)
        if self.current_bg_pixmap:
            self.app_shell.set_bg_pixmap(self.current_bg_pixmap)
        self._refresh_heatmap()

    # ===================== DRAG & MINI MODE =====================
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton and not self._drag_pos.isNull():
            self.move(event.globalPosition().toPoint() - self._drag_pos)
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self._drag_pos = QPoint()
        super().mouseReleaseEvent(event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self._active_popup is not None:
            self._active_popup.reposition()

    def closeEvent(self, event):
        if self.mini_widget is not None:
            self.mini_widget.close()
        super().closeEvent(event)

    def enter_mini_timer(self):
        if self._active_popup is not None:
            self._active_popup.dismiss()

        if self.mini_widget is None:
            self.mini_widget = MiniTimerWidget(self)

        self.mini_widget.apply_theme(self.current_theme)
        self.mini_widget.sync_from_main()
        self.mini_widget.move(self.pos() + QPoint(33, 120))
        self.hide()
        self.mini_widget.show()

    def restore_from_mini(self):
        if self.mini_widget is not None:
            self.move(self.mini_widget.pos() - QPoint(33, 120))
        self._sync_mini_timer()
        self.show()
        self.raise_()
        self.activateWindow()

    def _sync_mini_timer(self):
        if self.mini_widget is not None and self.mini_widget.isVisible():
            self.mini_widget.sync_from_main()

    # ===================== TEMA & LATAR BELAKANG =====================
    def _discover_png_files(self, folder_path: str) -> list:
        os.makedirs(folder_path, exist_ok=True)
        return sorted(
            os.path.join(folder_path, f)
            for f in os.listdir(folder_path)
            if f.lower().endswith(".png")
        )

    def _load_bg_pixmap(self, path: str):
        pm = QPixmap(path)
        if not pm.isNull():
            self.current_bg_pixmap = pm
            if hasattr(self, "app_shell"):
                self.app_shell.set_bg_pixmap(pm)

    def _cycle_theme_and_background(self, step: int):
        self.theme_index = (self.theme_index + step) % len(THEMES)
        self.current_theme = THEMES[self.theme_index]
        self._apply_theme(self.current_theme)
        self._refresh_heatmap()

        if self.bg_images:
            self.bg_index = (self.bg_index + step) % len(self.bg_images)
            self._load_bg_pixmap(self.bg_images[self.bg_index])

    def _apply_theme(self, theme: dict):
        self.app_shell.set_fallback_color(theme["shell_bg"])
        self.view_switch.apply_theme_colors(
            theme["switch_track"],
            theme["switch_border"],
            theme["switch_thumb_on"],
            theme["switch_thumb_off"],
        )
        self.prev_bg_btn.apply_theme_colors(theme["accent"], theme["accent_hover"])
        self.next_bg_btn.apply_theme_colors(theme["accent"], theme["accent_hover"])
        self.play_pause_btn.apply_theme_colors(
            theme["accent"], theme["accent_hover"], theme["icon_fg"]
        )

        if self.mini_widget is not None:
            self.mini_widget.apply_theme(theme)

        self.setStyleSheet(
            f"""
            QWidget {{
                background-color: transparent;
                font-family: 'Segoe UI', 'Sans Serif';
                border: none;
            }}
            QPushButton#topCtrlBtn {{
                background-color: {theme["top_btn_bg"]};
                color: {theme["top_btn_fg"]};
                border: none;
                border-radius: 14px;
                font-size: 14px;
                font-weight: bold;
                padding: 0px;
            }}
            QPushButton#topCtrlBtn:hover {{
                background-color: {theme["top_btn_hover_bg"]};
                color: {theme["top_btn_hover_fg"]};
            }}
            QFrame#retroCard {{
                background-color: qlineargradient(
                    x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0.00 {theme["card_top"]},
                    stop: 0.03 {theme["card_mid"]},
                    stop: 0.94 {theme["card_mid"]},
                    stop: 1.00 {theme["card_bot"]}
                );
                border-radius: 8px;
                border: none;
            }}
            QLabel#cardHeaderTitle {{
                color: {theme["header_fg"]};
                font-weight: bold;
            }}
            QLabel#circlePlus {{
                color: {theme["input_fg"]};
                border: 1.5px solid {theme["input_fg"]};
                border-radius: 10px;
                font-weight: bold;
                font-size: 12px;
            }}
            QLineEdit#underlinedInput {{
                border: none;
                border-bottom: 1.2px solid {theme["input_line"]};
                color: {theme["input_fg"]};
                font-weight: bold;
                font-size: 10px;
                padding: 3px 2px;
            }}
            QCheckBox#retroCheckbox {{
                color: {theme["input_fg"]};
                font-size: 11px;
                font-weight: 600;
                spacing: 6px;
            }}
            QCheckBox#retroCheckbox::indicator {{
                width: 13px;
                height: 13px;
                border: 1.4px solid {theme["input_fg"]};
                border-radius: 2px;
                background-color: transparent;
            }}
            QCheckBox#retroCheckbox::indicator:checked {{
                background-color: {theme["checkbox_checked"]};
                border: 1.4px solid {theme["checkbox_border"]};
            }}
            QFrame#heatmapFrame {{
                background-color: {theme["heatmap_box_bg"]};
                border-radius: 6px;
                border: none;
            }}
            QLabel#dayHeaderLabel {{
                color: {theme["day_header_fg"]};
                font-weight: bold;
                font-size: 10px;
            }}
            QLabel#monthTitle {{
                color: {theme["month_title_fg"]};
                font-weight: bold;
                font-size: 11px;
            }}
            QPushButton#miniNavBtn {{
                background-color: {theme["mini_nav_bg"]};
                color: {theme["mini_nav_fg"]};
                border-radius: 4px;
                font-weight: bold;
                font-size: 10px;
                padding: 0px;
            }}
            QLabel#legendText {{
                color: {theme["legend_fg"]};
                font-weight: bold;
                font-size: 9px;
            }}
            QLineEdit#timerBox {{
                background-color: qlineargradient(
                    x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0.00 {theme["timer_top"]},
                    stop: 0.15 {theme["timer_mid"]},
                    stop: 0.85 {theme["timer_mid"]},
                    stop: 1.00 {theme["timer_bot"]}
                );
                color: {theme["timer_fg"]};
                border: none;
                border-radius: 10px;
            }}
            """
        )

    # ===================== PENYIMPANAN DATA (JSON) =====================
    def _load_logs(self, today: datetime.date) -> dict:
        if os.path.exists(LOG_FILE):
            try:
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                pass

        sample = {}
        d1 = today.replace(day=1).strftime("%Y-%m-%d")
        sample[d1] = [
            {
                "activity": "Aljabar Linear & Matriks",
                "goals": ["Pahami Konsep Materi", "Catat Poin Penting"],
                "minutes": 25,
            }
        ]
        return sample

    def _save_logs(self):
        try:
            with open(LOG_FILE, "w", encoding="utf-8") as f:
                json.dump(self.study_logs, f, indent=2, ensure_ascii=False)
        except OSError:
            pass

    def _compute_streak(self) -> int:
        today = datetime.date.today()
        today_str = today.strftime("%Y-%m-%d")
        today_min = sum(item.get("minutes", 0) for item in self.study_logs.get(today_str, []))

        if today_min > 0:
            cursor = today
        else:
            yesterday = today - datetime.timedelta(days=1)
            y_str = yesterday.strftime("%Y-%m-%d")
            y_min = sum(item.get("minutes", 0) for item in self.study_logs.get(y_str, []))
            if y_min <= 0:
                return 0
            cursor = yesterday

        streak = 0
        while True:
            d_str = cursor.strftime("%Y-%m-%d")
            day_min = sum(item.get("minutes", 0) for item in self.study_logs.get(d_str, []))
            if day_min > 0:
                streak += 1
                cursor -= datetime.timedelta(days=1)
            else:
                break
        return streak

    # ===================== LOGIKA WAKTU & RASIO 1:4 =====================
    def _calc_break_seconds(self, study_min: int) -> int:
        return max(1, round((study_min * 60) / 4))

    def _format_mm_ss(self, seconds: int) -> str:
        mins, secs = divmod(max(0, seconds), 60)
        return f"{mins:02d} : {secs:02d}"

    def _create_shadow(self, blur: float = 18.0, offset_y: float = 5.0, alpha: int = 120):
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(blur)
        shadow.setOffset(0.0, offset_y)
        shadow.setColor(QColor(0, 0, 0, alpha))
        return shadow

    # ===================== KONSTRUKSI GUI =====================
    def _build_ui(self):
        outer_transparent = QWidget()
        self.setCentralWidget(outer_transparent)

        outer_layout = QVBoxLayout(outer_transparent)
        outer_layout.setContentsMargins(
            SHADOW_MARGIN, SHADOW_MARGIN, SHADOW_MARGIN, SHADOW_MARGIN
        )
        outer_layout.setSpacing(0)

        self.app_shell = AppShellWidget()
        self.app_shell.setGraphicsEffect(self._create_shadow(blur=22.0, offset_y=4.0, alpha=145))
        outer_layout.addWidget(self.app_shell)

        self.main_content_widget = QWidget(self.app_shell)
        self.main_content_widget.setGeometry(self.app_shell.rect())

        root_layout = QVBoxLayout(self.main_content_widget)
        root_layout.setContentsMargins(20, 14, 20, 22)
        root_layout.setSpacing(14)

        top_bar = QHBoxLayout()
        top_bar.setContentsMargins(0, 0, 0, 0)

        self.minimize_btn = QPushButton("−")
        self.minimize_btn.setObjectName("topCtrlBtn")
        self.minimize_btn.setFixedSize(28, 28)
        self.minimize_btn.setCursor(Qt.PointingHandCursor)
        self.minimize_btn.setToolTip("Minimize ke widget timer kecil")
        self.minimize_btn.clicked.connect(self.enter_mini_timer)

        self.close_app_btn = QPushButton("✕")
        self.close_app_btn.setObjectName("topCtrlBtn")
        self.close_app_btn.setFixedSize(28, 28)
        self.close_app_btn.setCursor(Qt.PointingHandCursor)
        self.close_app_btn.setToolTip("Tutup aplikasi")
        self.close_app_btn.clicked.connect(self.close)

        top_bar.addWidget(self.minimize_btn)
        top_bar.addStretch()
        top_bar.addWidget(self.close_app_btn)
        root_layout.addLayout(top_bar)

        self.card_frame = QFrame()
        self.card_frame.setObjectName("retroCard")
        self.card_frame.setFixedSize(294, 382)
        self.card_frame.setGraphicsEffect(self._create_shadow(blur=16.0, offset_y=6.0, alpha=130))

        card_layout = QVBoxLayout(self.card_frame)
        card_layout.setContentsMargins(14, 10, 14, 10)
        card_layout.setSpacing(6)

        header_bar = QHBoxLayout()
        self.card_header_title = QLabel("")
        self.card_header_title.setObjectName("cardHeaderTitle")
        self.card_header_title.setFont(QFont("Sans Serif", 11, QFont.Bold))

        self.view_switch = ToggleSwitch()
        self.view_switch.setToolTip("Geser untuk pindah ke Tickly Progress atau kembali ke Form")
        self.view_switch.toggled.connect(self._on_toggle_view)

        header_bar.addWidget(self.card_header_title)
        header_bar.addStretch()
        header_bar.addWidget(self.view_switch)
        card_layout.addLayout(header_bar)

        self.stacked_views = QStackedWidget()
        self.page_form = self._build_form_page()
        self.page_report = self._build_report_page()
        self.stacked_views.addWidget(self.page_form)
        self.stacked_views.addWidget(self.page_report)
        card_layout.addWidget(self.stacked_views)

        root_layout.addWidget(self.card_frame, alignment=Qt.AlignCenter)
        root_layout.addStretch(1)

        self.time_display_input = QLineEdit(str(self.study_minutes))
        self.time_display_input.setObjectName("timerBox")
        self.time_display_input.setFixedSize(168, 52)
        self.time_display_input.setAlignment(Qt.AlignCenter)
        self.time_display_input.setFont(QFont("Sans Serif", 20, QFont.Bold))
        self.time_display_input.setValidator(QIntValidator(1, 999, self))
        self.time_display_input.setGraphicsEffect(
            self._create_shadow(blur=12.0, offset_y=4.0, alpha=110)
        )
        self.time_display_input.textEdited.connect(self._on_time_text_edited)
        root_layout.addWidget(self.time_display_input, alignment=Qt.AlignCenter)

        root_layout.addStretch(1)

        main_ctrl_row = QHBoxLayout()
        main_ctrl_row.setSpacing(18)
        main_ctrl_row.setAlignment(Qt.AlignCenter)

        self.prev_bg_btn = SideTriangleButton("left")
        self.prev_bg_btn.setFixedSize(46, 76)
        self.prev_bg_btn.setGraphicsEffect(self._create_shadow(blur=10.0, offset_y=3.0, alpha=95))
        self.prev_bg_btn.clicked.connect(lambda: self._cycle_theme_and_background(-1))

        self.play_pause_btn = CenterPlayPauseButton(is_playing=False)
        self.play_pause_btn.setFixedSize(76, 76)
        self.play_pause_btn.setGraphicsEffect(
            self._create_shadow(blur=14.0, offset_y=4.0, alpha=115)
        )
        self.play_pause_btn.clicked.connect(self._toggle_play_pause)

        self.next_bg_btn = SideTriangleButton("right")
        self.next_bg_btn.setFixedSize(46, 76)
        self.next_bg_btn.setGraphicsEffect(self._create_shadow(blur=10.0, offset_y=3.0, alpha=95))
        self.next_bg_btn.clicked.connect(lambda: self._cycle_theme_and_background(1))

        main_ctrl_row.addWidget(self.prev_bg_btn)
        main_ctrl_row.addWidget(self.play_pause_btn)
        main_ctrl_row.addWidget(self.next_bg_btn)
        root_layout.addLayout(main_ctrl_row)

        shell_layout = QVBoxLayout(self.app_shell)
        shell_layout.setContentsMargins(0, 0, 0, 0)
        shell_layout.addWidget(self.main_content_widget)

    def _build_form_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(2, 4, 2, 2)
        layout.setSpacing(10)

        topic_row = QHBoxLayout()
        plus_topic = QLabel("+")
        plus_topic.setObjectName("circlePlus")
        plus_topic.setFixedSize(20, 20)
        plus_topic.setAlignment(Qt.AlignCenter)

        self.topic_input = QLineEdit()
        self.topic_input.setObjectName("underlinedInput")
        self.topic_input.setPlaceholderText("WHAT THE TOPIC TODAY ?")
        topic_row.addWidget(plus_topic)
        topic_row.addWidget(self.topic_input)
        layout.addLayout(topic_row)

        goal_header_row = QHBoxLayout()
        plus_goal = QLabel("+")
        plus_goal.setObjectName("circlePlus")
        plus_goal.setFixedSize(20, 20)
        plus_goal.setAlignment(Qt.AlignCenter)

        self.new_goal_input = QLineEdit()
        self.new_goal_input.setObjectName("underlinedInput")
        self.new_goal_input.setPlaceholderText("WHAT ARE GOING TODAY ?")
        self.new_goal_input.returnPressed.connect(self._add_goal_checkbox)
        goal_header_row.addWidget(plus_goal)
        goal_header_row.addWidget(self.new_goal_input)
        layout.addLayout(goal_header_row)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        goals_host = QWidget()
        self.goals_container = QVBoxLayout(goals_host)
        self.goals_container.setContentsMargins(0, 2, 0, 2)
        self.goals_container.setSpacing(6)
        self.goals_container.addStretch()
        scroll.setWidget(goals_host)

        self.goal_checkboxes = []
        layout.addWidget(scroll, stretch=1)
        return page

    def _build_report_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 2, 0, 0)
        layout.setSpacing(6)

        month_nav = QHBoxLayout()
        prev_m_btn = QPushButton("<")
        prev_m_btn.setObjectName("miniNavBtn")
        prev_m_btn.setFixedSize(24, 22)
        prev_m_btn.clicked.connect(self._prev_month)

        self.month_label = QLabel()
        self.month_label.setObjectName("monthTitle")
        self.month_label.setAlignment(Qt.AlignCenter)

        next_m_btn = QPushButton(">")
        next_m_btn.setObjectName("miniNavBtn")
        next_m_btn.setFixedSize(24, 22)
        next_m_btn.clicked.connect(self._next_month)

        month_nav.addWidget(prev_m_btn)
        month_nav.addWidget(self.month_label, stretch=1)
        month_nav.addWidget(next_m_btn)
        layout.addLayout(month_nav)

        self.heatmap_box = QFrame()
        self.heatmap_box.setObjectName("heatmapFrame")
        hm_layout = QVBoxLayout(self.heatmap_box)
        hm_layout.setContentsMargins(8, 7, 8, 7)
        hm_layout.setSpacing(4)

        days_header = QHBoxLayout()
        days_header.setSpacing(4)
        for d_char in ["S", "M", "T", "W", "T", "F", "S"]:
            lbl = QLabel(d_char)
            lbl.setObjectName("dayHeaderLabel")
            lbl.setAlignment(Qt.AlignCenter)
            days_header.addWidget(lbl)
        hm_layout.addLayout(days_header)

        self.grid_widget = QWidget()
        self.heatmap_grid = QGridLayout(self.grid_widget)
        self.heatmap_grid.setContentsMargins(0, 0, 0, 0)
        self.heatmap_grid.setSpacing(4)
        hm_layout.addWidget(self.grid_widget)

        layout.addWidget(self.heatmap_box)

        self.legend_row = QHBoxLayout()
        self.legend_row.setSpacing(4)
        layout.addLayout(self.legend_row)
        self._rebuild_legend()

        self.streak_widget = StreakBadgeWidget()
        layout.addWidget(self.streak_widget, alignment=Qt.AlignHCenter)
        return page

    def _rebuild_legend(self):
        while self.legend_row.count():
            item = self.legend_row.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        self.legend_row.addStretch()
        less_lbl = QLabel("Less")
        less_lbl.setObjectName("legendText")
        self.legend_row.addWidget(less_lbl)

        for color in self.current_theme["heatmap_levels"]:
            box = QFrame()
            box.setFixedSize(12, 12)
            box.setStyleSheet(f"background-color: {color}; border-radius: 2px;")
            self.legend_row.addWidget(box)

        more_lbl = QLabel("More")
        more_lbl.setObjectName("legendText")
        self.legend_row.addWidget(more_lbl)
        self.legend_row.addStretch()

    # ===================== INTERAKSI & EVENT =====================
    def _add_goal_checkbox(self):
        text = self.new_goal_input.text().strip()
        if not text:
            return
        cb = QCheckBox(text)
        cb.setObjectName("retroCheckbox")
        self.goal_checkboxes.append(cb)
        self.goals_container.insertWidget(self.goals_container.count() - 1, cb)
        self.new_goal_input.clear()

    def _close_popup_and_clear_blur(self):
        self._active_popup = None
        if hasattr(self, "main_content_widget"):
            self.main_content_widget.setGraphicsEffect(None)

    def _on_toggle_view(self, checked: bool):
        if self._active_popup is not None:
            self._active_popup.dismiss()

        if checked:
            self.card_header_title.setText("TICKLY PROGRESS")
            self.stacked_views.setCurrentIndex(1)
            self._refresh_heatmap()
        else:
            self.card_header_title.setText("")
            self.stacked_views.setCurrentIndex(0)

    def _on_time_text_edited(self, text: str):
        if self.is_running:
            return
        minutes = int(text) if text.isdigit() and int(text) > 0 else 1
        self.study_minutes = minutes
        self.study_total_seconds = minutes * 60
        self.break_total_seconds = self._calc_break_seconds(minutes)
        self.phase = "BELAJAR"
        self.is_paused = False
        self.remaining_seconds = self.study_total_seconds
        self._sync_mini_timer()

    def _toggle_play_pause(self):
        if not self.is_running:
            if not self.is_paused and self.phase == "BELAJAR":
                raw = self.time_display_input.text().strip()
                self.study_minutes = int(raw) if raw.isdigit() and int(raw) > 0 else 20
                self.study_total_seconds = self.study_minutes * 60
                self.break_total_seconds = self._calc_break_seconds(self.study_minutes)
                self.remaining_seconds = self.study_total_seconds

            self.time_display_input.setReadOnly(True)
            self.time_display_input.setText(self._format_mm_ss(self.remaining_seconds))
            self.play_pause_btn.set_playing(True)
            self.is_running = True
            self.is_paused = False
            self.timer.start()
        else:
            self.timer.stop()
            self.is_running = False
            self.is_paused = True
            self.play_pause_btn.set_playing(False)

        self._sync_mini_timer()

    def _on_tick(self):
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            self.time_display_input.setText(self._format_mm_ss(self.remaining_seconds))
            self._sync_mini_timer()
            return

        self.timer.stop()
        self.is_running = False
        self.is_paused = False

        if self.phase == "BELAJAR":
            topic = self.topic_input.text().strip() or "Sesi Belajar"
            checked_goals = [cb.text() for cb in self.goal_checkboxes if cb.isChecked()]
            today_str = datetime.date.today().strftime("%Y-%m-%d")

            self.study_logs.setdefault(today_str, []).append(
                {
                    "activity": topic,
                    "goals": checked_goals,
                    "minutes": self.study_minutes,
                }
            )
            self._save_logs()
            self.selected_date_str = today_str
            self._refresh_heatmap()

            self.phase = "ISTIRAHAT"
            self.remaining_seconds = self.break_total_seconds
            self.time_display_input.setText(self._format_mm_ss(self.remaining_seconds))
            self.play_pause_btn.set_playing(False)
        else:
            self.phase = "BELAJAR"
            self.remaining_seconds = self.study_total_seconds
            self.time_display_input.setReadOnly(False)
            self.time_display_input.setText(str(self.study_minutes))
            self.play_pause_btn.set_playing(False)

        self._sync_mini_timer()

    # ===================== HEATMAP, STREAK & POP-UP =====================
    def _grade_color(self, total_minutes: int) -> str:
        levels = self.current_theme["heatmap_levels"]
        if total_minutes <= 0:
            return levels[0]
        if total_minutes < 25:
            return levels[1]
        if total_minutes < 50:
            return levels[2]
        if total_minutes < 90:
            return levels[3]
        return levels[4]

    def _refresh_heatmap(self):
        self._rebuild_legend()

        while self.heatmap_grid.count():
            item = self.heatmap_grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        month_name = calendar.month_name[self.current_month].upper()
        self.month_label.setText(f"{month_name} {self.current_year}")

        cal = calendar.Calendar(firstweekday=6)
        month_days = cal.monthdayscalendar(self.current_year, self.current_month)
        num_fg = self.current_theme["heatmap_num_fg"]
        accent_fg = self.current_theme["day_header_fg"]

        for row_idx, week in enumerate(month_days):
            for col_idx, day_num in enumerate(week):
                if day_num == 0:
                    spacer = QWidget()
                    spacer.setFixedSize(30, 22)
                    self.heatmap_grid.addWidget(spacer, row_idx, col_idx)
                    continue

                date_obj = datetime.date(self.current_year, self.current_month, day_num)
                date_str = date_obj.strftime("%Y-%m-%d")
                entries = self.study_logs.get(date_str, [])
                total_min = sum(item["minutes"] for item in entries)
                bg_color = self._grade_color(total_min)

                border = (
                    f"1.5px solid {accent_fg}"
                    if date_str == self.selected_date_str
                    else "none"
                )

                cell_btn = QPushButton(str(day_num))
                cell_btn.setFixedSize(30, 22)
                cell_btn.setCursor(Qt.PointingHandCursor)
                cell_btn.setStyleSheet(
                    f"""
                    QPushButton {{
                        background-color: {bg_color};
                        color: {num_fg};
                        border: {border};
                        border-radius: 3px;
                        font-size: 10px;
                        font-weight: bold;
                    }}
                    QPushButton:hover {{
                        border: 1.5px solid {accent_fg};
                    }}
                    """
                )
                cell_btn.clicked.connect(
                    lambda checked=False, d=date_str: self._on_day_clicked(d)
                )
                self.heatmap_grid.addWidget(cell_btn, row_idx, col_idx)

        if hasattr(self, "streak_widget"):
            self.streak_widget.set_streak_days(self._compute_streak())

    def _on_day_clicked(self, date_str: str):
        self.selected_date_str = date_str
        self._refresh_heatmap()

        if self._active_popup is not None:
            self._active_popup.dismiss()

        blur = QGraphicsBlurEffect(self.main_content_widget)
        blur.setBlurRadius(9.0)
        self.main_content_widget.setGraphicsEffect(blur)

        day_entries = self.study_logs.get(date_str, [])
        popup = DayDetailOverlay(
            date_str=date_str,
            entries=day_entries,
            media_images=self.media_images,
            theme=self.current_theme,
            on_close_callback=self._close_popup_and_clear_blur,
            parent=self.app_shell,
        )
        self._active_popup = popup
        popup.reposition()
        popup.raise_()
        popup.show()

    def _prev_month(self):
        if self._active_popup is not None:
            self._active_popup.dismiss()
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self._refresh_heatmap()

    def _next_month(self):
        if self._active_popup is not None:
            self._active_popup.dismiss()
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self._refresh_heatmap()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TicklyPomodoroApp()
    window.show()
    sys.exit(app.exec())