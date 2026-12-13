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


class ToggleSwitch(QAbstractButton):
    """Switch bentuk rounded rectangle untuk pojok kanan atas."""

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

        self._anim = QPropertyAnimation(self, b"offset", self)
        self._anim.setDuration(160)
        self._anim.setEasingCurve(QEasingCurve.InOutCubic)
        self.toggled.connect(self._animate_toggle)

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

        track_color = QColor("#e6d4b8")
        border_color = QColor("#1a242f")
        thumb_color = QColor("#ff8c52") if self.isChecked() else QColor("#25394e")

        track_rect = QRectF(1.0, 1.0, self.width() - 2.0, self.height() - 2.0)
        painter.setPen(QPen(border_color, 1.5))
        painter.setBrush(track_color)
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
        color = QColor("#ffa778") if self.underMouse() else QColor("#ff8c52")
        tri_path = self._build_triangle_path(rect)

        painter.setBrush(color)
        painter.setPen(QPen(color, 2.2, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        painter.drawPath(tri_path)


class CenterPlayPauseButton(QPushButton):
    """Tombol lingkaran oranye tengah dengan ikon Play & Pause."""

    def __init__(self, is_playing: bool = False, parent=None):
        super().__init__(parent)
        self.is_playing = is_playing
        self.setCursor(Qt.PointingHandCursor)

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

        circle_color = QColor("#ff7e3e") if self.underMouse() else QColor("#ff8c52")
        painter.setPen(Qt.NoPen)
        painter.setBrush(circle_color)
        painter.drawEllipse(circle_rect)

        cx = circle_rect.center().x()
        cy = circle_rect.center().y()
        icon_color = QColor("#e6d4b8")
        painter.setBrush(icon_color)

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
            painter.setPen(QPen(icon_color, pen_width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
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


class StreakBadgeWidget(QWidget):
    """Logo api streak dengan angka hari beruntun tepat di bawahnya."""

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

        # Gambar logo api di bagian atas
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

        # Lidah api bagian dalam
        inner_flame = QPainterPath()
        inner_flame.moveTo(cx + 0.5, 14.0)
        inner_flame.cubicTo(cx + 5.5, 18.0, cx + 5.5, 24.5, cx + 1.0, 27.5)
        inner_flame.cubicTo(cx - 3.0, 27.5, cx - 4.5, 23.0, cx - 2.0, 19.0)
        inner_flame.cubicTo(cx - 1.0, 17.2, cx - 0.2, 15.5, cx + 0.5, 14.0)
        inner_flame.closeSubpath()

        painter.setBrush(inner_color)
        painter.drawPath(inner_flame)

        # Angka hari beruntun tepat di bawah logo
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
                "color: #8c4f32; font-size: 22px; font-weight: bold; background: transparent;"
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
            """
            QFrame#popupCard {
                background-color: #e6d4b8;
                border: 2px solid #8c4f32;
                border-radius: 14px;
            }
            QLabel#popupTitle {
                color: #8c4f32;
                font-weight: bold;
                font-size: 12px;
                background: transparent;
            }
            QPushButton#popupCloseBtn {
                background-color: #ff8c52;
                color: #ffffff;
                border-radius: 11px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton#popupCloseBtn:hover {
                background-color: #ff6b22;
            }
            QLabel#popupBody {
                color: #1f2937;
                font-size: 11px;
                background: transparent;
            }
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
    """Wadah utama aplikasi yang menggambar latar belakang rounded & merender PNG."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.bg_pixmap = None

    def set_bg_pixmap(self, pm: QPixmap | None):
        self.bg_pixmap = pm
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
            painter.fillRect(self.rect(), QColor("#25394e"))


class TicklyPomodoroApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tickly Pomodoro & Progress Tracker")
        self.setFixedSize(354 + SHADOW_MARGIN * 2, 650 + SHADOW_MARGIN * 2)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        self._drag_pos = QPoint()
        self._active_popup = None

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
        self._apply_styles()
        if self.current_bg_pixmap:
            self.app_shell.set_bg_pixmap(self.current_bg_pixmap)
        self._refresh_heatmap()

    # ===================== DRAG JENDELA FRAMELESS =====================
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

    # ===================== LATAR BELAKANG & MEDIA PNG =====================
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

    def _cycle_background(self, step: int):
        if not self.bg_images:
            path, _ = QFileDialog.getOpenFileName(
                self, "Pilih Gambar Latar Belakang (.png)", BG_DIR, "PNG Images (*.png)"
            )
            if path:
                self.bg_images.append(path)
                self.bg_index = len(self.bg_images) - 1
                self._load_bg_pixmap(path)
            return

        self.bg_index = (self.bg_index + step) % len(self.bg_images)
        self._load_bg_pixmap(self.bg_images[self.bg_index])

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
        """Hitung hari beruntun belajar; jika ada 1 hari kosong maka streak 0 / terputus."""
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

        top_close_bar = QHBoxLayout()
        self.close_app_btn = QPushButton("✕")
        self.close_app_btn.setObjectName("closeAppBtn")
        self.close_app_btn.setFixedSize(26, 26)
        self.close_app_btn.setCursor(Qt.PointingHandCursor)
        self.close_app_btn.setToolTip("Tutup aplikasi")
        self.close_app_btn.clicked.connect(self.close)

        top_close_bar.addWidget(self.close_app_btn)
        top_close_bar.addStretch()
        root_layout.addLayout(top_close_bar)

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
        self.prev_bg_btn.clicked.connect(lambda: self._cycle_background(-1))

        self.play_pause_btn = CenterPlayPauseButton(is_playing=False)
        self.play_pause_btn.setFixedSize(76, 76)
        self.play_pause_btn.setGraphicsEffect(
            self._create_shadow(blur=14.0, offset_y=4.0, alpha=115)
        )
        self.play_pause_btn.clicked.connect(self._toggle_play_pause)

        self.next_bg_btn = SideTriangleButton("right")
        self.next_bg_btn.setFixedSize(46, 76)
        self.next_bg_btn.setGraphicsEffect(self._create_shadow(blur=10.0, offset_y=3.0, alpha=95))
        self.next_bg_btn.clicked.connect(lambda: self._cycle_background(1))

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

        legend_row = QHBoxLayout()
        legend_row.setSpacing(4)
        legend_row.addStretch()
        less_lbl = QLabel("Less")
        less_lbl.setObjectName("legendText")
        legend_row.addWidget(less_lbl)

        for color in ["#d9d9d9", "#ffb38a", "#ff9159", "#ff742e", "#ff5e0e"]:
            box = QFrame()
            box.setFixedSize(12, 12)
            box.setStyleSheet(f"background-color: {color}; border-radius: 2px;")
            legend_row.addWidget(box)

        more_lbl = QLabel("More")
        more_lbl.setObjectName("legendText")
        legend_row.addWidget(more_lbl)
        legend_row.addStretch()
        layout.addLayout(legend_row)

        self.streak_widget = StreakBadgeWidget()
        layout.addWidget(self.streak_widget, alignment=Qt.AlignHCenter)
        return page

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

    def _on_tick(self):
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            self.time_display_input.setText(self._format_mm_ss(self.remaining_seconds))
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

    # ===================== HEATMAP, STREAK & POP-UP =====================
    def _grade_color(self, total_minutes: int) -> str:
        if total_minutes <= 0:
            return "#d9d9d9"
        if total_minutes < 25:
            return "#ffb38a"
        if total_minutes < 50:
            return "#ff9159"
        if total_minutes < 90:
            return "#ff742e"
        return "#ff5e0e"

    def _refresh_heatmap(self):
        while self.heatmap_grid.count():
            item = self.heatmap_grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        month_name = calendar.month_name[self.current_month].upper()
        self.month_label.setText(f"{month_name} {self.current_year}")

        cal = calendar.Calendar(firstweekday=6)
        month_days = cal.monthdayscalendar(self.current_year, self.current_month)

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
                    "1.5px solid #ffffff"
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
                        color: #25394e;
                        border: {border};
                        border-radius: 3px;
                        font-size: 10px;
                        font-weight: bold;
                    }}
                    QPushButton:hover {{
                        border: 1.5px solid #ffffff;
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

    # ===================== STYLING =====================
    def _apply_styles(self):
        self.setStyleSheet(
            """
            QWidget {
                background-color: transparent;
                font-family: 'Segoe UI', 'Sans Serif';
                border: none;
            }
            QPushButton#closeAppBtn {
                background-color: #e6d4b8;
                color: #8c4f32;
                border: none;
                border-radius: 13px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton#closeAppBtn:hover {
                background-color: #ff8c52;
                color: #ffffff;
            }
            QFrame#retroCard {
                background-color: qlineargradient(
                    x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0.00 #cbb696,
                    stop: 0.03 #e6d4b8,
                    stop: 0.94 #e6d4b8,
                    stop: 1.00 #bfa886
                );
                border-radius: 8px;
                border: none;
            }
            QLabel#cardHeaderTitle {
                color: #8c4f32;
                font-weight: bold;
            }
            QLabel#circlePlus {
                color: #1f2937;
                border: 1.5px solid #1f2937;
                border-radius: 10px;
                font-weight: bold;
                font-size: 12px;
            }
            QLineEdit#underlinedInput {
                border: none;
                border-bottom: 1.2px solid #4b4237;
                color: #1f2937;
                font-weight: bold;
                font-size: 10px;
                padding: 3px 2px;
            }
            QCheckBox#retroCheckbox {
                color: #1f2937;
                font-size: 11px;
                font-weight: 600;
                spacing: 6px;
            }
            QCheckBox#retroCheckbox::indicator {
                width: 13px;
                height: 13px;
                border: 1.4px solid #1f2937;
                border-radius: 2px;
                background-color: transparent;
            }
            QCheckBox#retroCheckbox::indicator:checked {
                background-color: #ff7e3e;
                border: 1.4px solid #8c4f32;
            }
            QFrame#heatmapFrame {
                background-color: #25394e;
                border-radius: 6px;
                border: none;
            }
            QLabel#dayHeaderLabel {
                color: #ff8c52;
                font-weight: bold;
                font-size: 10px;
            }
            QLabel#monthTitle {
                color: #8c4f32;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton#miniNavBtn {
                background-color: #cbb594;
                color: #1f2937;
                border-radius: 4px;
                font-weight: bold;
                font-size: 10px;
            }
            QLabel#legendText {
                color: #8c4f32;
                font-weight: bold;
                font-size: 9px;
            }
            QLineEdit#timerBox {
                background-color: qlineargradient(
                    x1: 0, y1: 0, x2: 0, y2: 1,
                    stop: 0.00 #cbb696,
                    stop: 0.15 #e6d4b8,
                    stop: 0.85 #e6d4b8,
                    stop: 1.00 #bfa886
                );
                color: #8c4f32;
                border: none;
                border-radius: 10px;
            }
            """
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TicklyPomodoroApp()
    window.show()
    sys.exit(app.exec())