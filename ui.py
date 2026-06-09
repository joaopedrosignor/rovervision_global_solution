"""
Interface visual em OpenCV.

A janela final combina:
- painel de câmera;
- simulação do rover;
- telemetria;
- legenda de gestos.
"""

import cv2
import numpy as np
import time

from config import (
    APP_TITLE,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    CAMERA_PANEL_WIDTH,
    HEADER_HEIGHT,
    FOOTER_HEIGHT,
    SIM_X,
    SIM_Y,
    SIM_W,
    SIM_H,
    COLOR_BG,
    COLOR_PANEL,
    COLOR_PANEL_2,
    COLOR_TEXT,
    COLOR_MUTED,
    COLOR_ACCENT,
    COLOR_WARNING,
    COLOR_DANGER,
    COLOR_SUCCESS,
    COLOR_MARS,
    COLOR_MARS_DARK,
    ROVER_SIZE,
)


class RoverVisionUI:
    def __init__(self):
        pass

    def render(self, camera_frame, gesture_result, simulator):
        canvas = np.full((WINDOW_HEIGHT, WINDOW_WIDTH, 3), COLOR_BG, dtype=np.uint8)

        self._draw_header(canvas)
        self._draw_camera_panel(canvas, camera_frame, gesture_result)
        self._draw_simulation_panel(canvas, simulator)
        self._draw_footer(canvas)

        return canvas

    def _draw_header(self, canvas):
        cv2.rectangle(canvas, (0, 0), (WINDOW_WIDTH, HEADER_HEIGHT), COLOR_PANEL, -1)
        cv2.putText(
            canvas,
            APP_TITLE,
            (28, 43),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.85,
            COLOR_TEXT,
            2,
            cv2.LINE_AA,
        )
        cv2.putText(
            canvas,
            "Python + OpenCV + MediaPipe",
            (930, 43),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            COLOR_MUTED,
            1,
            cv2.LINE_AA,
        )

    def _draw_camera_panel(self, canvas, frame, gesture_result):
        panel_x, panel_y = 0, HEADER_HEIGHT
        panel_w, panel_h = CAMERA_PANEL_WIDTH, WINDOW_HEIGHT - HEADER_HEIGHT - FOOTER_HEIGHT

        cv2.rectangle(canvas, (panel_x, panel_y), (panel_x + panel_w, panel_y + panel_h), COLOR_PANEL_2, -1)

        # Redimensiona frame mantendo espaço para status.
        camera_h = 360
        camera_w = CAMERA_PANEL_WIDTH - 40
        frame_resized = cv2.resize(frame, (camera_w, camera_h))
        canvas[panel_y + 20:panel_y + 20 + camera_h, 20:20 + camera_w] = frame_resized

        # Moldura.
        cv2.rectangle(canvas, (20, panel_y + 20), (20 + camera_w, panel_y + 20 + camera_h), COLOR_ACCENT, 2)

        y = panel_y + 420
        command_color = COLOR_SUCCESS
        if gesture_result.command in ["EMERGENCY"]:
            command_color = COLOR_DANGER
        elif gesture_result.command in ["STOP", "NO HAND"]:
            command_color = COLOR_WARNING

        self._draw_status_card(canvas, 25, y, 450, 108, "VISUAL INFERENCE", [
            ("Hand detected", "YES" if gesture_result.hand_detected else "NO"),
            ("Command", gesture_result.label),
            ("Confidence", f"{gesture_result.confidence * 100:.0f}%"),
        ], command_color)

        cv2.putText(canvas, gesture_result.debug_text, (30, y + 140), cv2.FONT_HERSHEY_SIMPLEX, 0.48, COLOR_MUTED, 1, cv2.LINE_AA)

    def _draw_simulation_panel(self, canvas, simulator):
        # Fundo do mapa.
        cv2.rectangle(canvas, (SIM_X, SIM_Y), (SIM_X + SIM_W, SIM_Y + SIM_H), COLOR_MARS, -1)

        # Textura simples do solo.
        for i in range(0, SIM_W, 80):
            cv2.line(canvas, (SIM_X + i, SIM_Y), (SIM_X + i - 120, SIM_Y + SIM_H), COLOR_MARS_DARK, 1)

        cv2.putText(canvas, "MARS SIMULATION AREA", (SIM_X + 28, SIM_Y + 38), cv2.FONT_HERSHEY_SIMPLEX, 0.65, COLOR_TEXT, 2, cv2.LINE_AA)

        # Obstáculos.
        for ox, oy, radius in simulator.obstacles:
            cx, cy = SIM_X + ox, SIM_Y + oy
            cv2.circle(canvas, (cx, cy), radius, (35, 40, 50), -1)
            cv2.circle(canvas, (cx, cy), radius, (80, 80, 90), 2)
            cv2.putText(canvas, "rock", (cx - 18, cy + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.35, COLOR_MUTED, 1, cv2.LINE_AA)

        # Amostras.
        for sx, sy in simulator.samples:
            cx, cy = SIM_X + sx, SIM_Y + sy
            cv2.circle(canvas, (cx, cy), 11, COLOR_SUCCESS, -1)
            cv2.circle(canvas, (cx, cy), 16, COLOR_SUCCESS, 1)
            cv2.putText(canvas, "sample", (cx - 24, cy - 18), cv2.FONT_HERSHEY_SIMPLEX, 0.38, COLOR_TEXT, 1, cv2.LINE_AA)

        # Base.
        bx, by, bw, bh = simulator.base
        cv2.rectangle(canvas, (SIM_X + bx, SIM_Y + by), (SIM_X + bx + bw, SIM_Y + by + bh), (90, 110, 130), -1)
        cv2.rectangle(canvas, (SIM_X + bx, SIM_Y + by), (SIM_X + bx + bw, SIM_Y + by + bh), COLOR_TEXT, 2)
        cv2.putText(canvas, "BASE", (SIM_X + bx + 13, SIM_Y + by + 35), cv2.FONT_HERSHEY_SIMPLEX, 0.55, COLOR_TEXT, 2, cv2.LINE_AA)

        # Rover.
        s = simulator.state
        rx, ry = SIM_X + s.x, SIM_Y + s.y
        rover_color = COLOR_DANGER if s.collision or s.status == "EMERGENCY LOCK" else COLOR_ACCENT

        cv2.circle(canvas, (rx, ry), ROVER_SIZE, rover_color, -1)
        cv2.circle(canvas, (rx, ry), ROVER_SIZE + 6, COLOR_TEXT, 2)
        cv2.rectangle(canvas, (rx - 18, ry - 10), (rx + 18, ry + 10), (30, 30, 35), -1)
        cv2.putText(canvas, "RV", (rx - 14, ry + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLOR_TEXT, 2, cv2.LINE_AA)

        # Direção.
        if s.direction == "EAST":
            cv2.arrowedLine(canvas, (rx + 30, ry), (rx + 70, ry), COLOR_TEXT, 3)
        elif s.direction == "WEST":
            cv2.arrowedLine(canvas, (rx - 30, ry), (rx - 70, ry), COLOR_TEXT, 3)
        elif s.direction == "NORTH":
            cv2.arrowedLine(canvas, (rx, ry - 30), (rx, ry - 70), COLOR_TEXT, 3)
        elif s.direction == "SOUTH":
            cv2.arrowedLine(canvas, (rx, ry + 30), (rx, ry + 70), COLOR_TEXT, 3)

        self._draw_telemetry(canvas, simulator)
        self._draw_popup(canvas, simulator)

    def _draw_telemetry(self, canvas, simulator):
        s = simulator.state
        x = SIM_X + SIM_W - 290
        y = SIM_Y + 60

        status_color = COLOR_SUCCESS
        if s.status in ["COLLISION RISK", "EMERGENCY LOCK"]:
            status_color = COLOR_DANGER
        elif s.status in ["NO SAMPLE NEARBY"]:
            status_color = COLOR_WARNING

        self._draw_status_card(canvas, x, y, 260, 225, "ROVER TELEMETRY", [
            ("Status", s.status),
            ("Command", s.last_command),
            ("Direction", s.direction),
            ("Position", f"X {s.x} | Y {s.y}"),
            ("Samples", str(s.samples_collected)),
            ("Base distance", f"{simulator.distance_to_base()} px"),
        ], status_color)

    def _draw_sample_message(self, canvas, simulator):
        s = simulator.state

        if not s.message:
            return

        elapsed = time.time() - s.message_time

        # Mensagem aparece por 2 segundos.
        if elapsed > 2.0:
            return

        box_w = 360
        box_h = 60
        x = SIM_X + (SIM_W // 2) - (box_w // 2)
        y = SIM_Y + 70

        if "COLLECTED" in s.message:
            color = COLOR_SUCCESS
        else:
            color = COLOR_WARNING

        cv2.rectangle(canvas, (x, y), (x + box_w, y + box_h), COLOR_PANEL, -1)
        cv2.rectangle(canvas, (x, y), (x + box_w, y + box_h), color, 2)

        cv2.putText(
            canvas,
            s.message,
            (x + 24, y + 38),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            color,
            2,
            cv2.LINE_AA,
        )

    def _draw_popup(self, canvas, simulator):
        s = simulator.state

        if not s.popup_title:
            return

        elapsed = time.time() - s.popup_time

        # Popup aparece por 2,5 segundos.
        if elapsed > 2.5:
            return

        box_w = 430
        box_h = 130
        x = SIM_X + (SIM_W // 2) - (box_w // 2)
        y = SIM_Y + (SIM_H // 2) - (box_h // 2)

        border_color = COLOR_SUCCESS
        icon = "OK"

        # Fundo escuro por cima do mapa.
        overlay = canvas.copy()
        cv2.rectangle(
            overlay,
            (SIM_X, SIM_Y),
            (SIM_X + SIM_W, SIM_Y + SIM_H),
            (0, 0, 0),
            -1
        )
        cv2.addWeighted(overlay, 0.25, canvas, 0.75, 0, canvas)

        # Caixa principal do popup.
        cv2.rectangle(canvas, (x, y), (x + box_w, y + box_h), COLOR_PANEL, -1)
        cv2.rectangle(canvas, (x, y), (x + box_w, y + box_h), border_color, 3)

        # Ícone.
        cv2.circle(canvas, (x + 55, y + 65), 32, border_color, 2)
        cv2.putText(
            canvas,
            icon,
            (x + 40, y + 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.85,
            border_color,
            2,
            cv2.LINE_AA,
        )

        # Título.
        cv2.putText(
            canvas,
            s.popup_title,
            (x + 105, y + 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            border_color,
            2,
            cv2.LINE_AA,
        )

        # Subtítulo.
        cv2.putText(
            canvas,
            s.popup_subtitle,
            (x + 105, y + 88),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.50,
            COLOR_TEXT,
            1,
            cv2.LINE_AA,
        )

    def _draw_footer(self, canvas):
        y = WINDOW_HEIGHT - FOOTER_HEIGHT
        cv2.rectangle(canvas, (0, y), (WINDOW_WIDTH, WINDOW_HEIGHT), COLOR_PANEL, -1)
        text = "GESTURES: THUMB=LEFT | INDEX=UP | MIDDLE=DOWN | PINKY=RIGHT | OPEN HAND=STOP | INDEX+MIDDLE=COLLECT | FIST=EMERGENCY | Q=QUIT | R=RESET"
        cv2.putText(canvas, text, (24, y + 42), cv2.FONT_HERSHEY_SIMPLEX, 0.48, COLOR_TEXT, 1, cv2.LINE_AA)

    def _draw_status_card(self, canvas, x, y, w, h, title, rows, accent_color):
        cv2.rectangle(canvas, (x, y), (x + w, y + h), COLOR_PANEL, -1)
        cv2.rectangle(canvas, (x, y), (x + w, y + h), accent_color, 2)
        cv2.putText(canvas, title, (x + 15, y + 28), cv2.FONT_HERSHEY_SIMPLEX, 0.52, accent_color, 2, cv2.LINE_AA)

        row_y = y + 58
        for key, value in rows:
            cv2.putText(canvas, f"{key}:", (x + 15, row_y), cv2.FONT_HERSHEY_SIMPLEX, 0.45, COLOR_MUTED, 1, cv2.LINE_AA)
            cv2.putText(canvas, str(value), (x + 130, row_y), cv2.FONT_HERSHEY_SIMPLEX, 0.45, COLOR_TEXT, 1, cv2.LINE_AA)
            row_y += 25
