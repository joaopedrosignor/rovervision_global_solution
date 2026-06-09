"""
Módulo responsável pela captura dos landmarks da mão e classificação simples dos gestos.

A classificação foi mantida propositalmente simples para facilitar a apresentação acadêmica.
"""

from dataclasses import dataclass
from typing import Optional, Tuple, List

import cv2
import mediapipe as mp


@dataclass
class GestureResult:
    command: str
    label: str
    confidence: float
    hand_detected: bool
    debug_text: str = ""


class GestureDetector:
    def __init__(self, max_num_hands: int = 1):
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            min_detection_confidence=0.65,
            min_tracking_confidence=0.65,
        )

    def process(self, frame_bgr) -> Tuple[GestureResult, object]:
        """
        Recebe um frame BGR, desenha os landmarks e retorna o comando identificado.
        """
        frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)

        if not results.multi_hand_landmarks:
            return GestureResult("STOP", "NO HAND", 0.0, False, "Nenhuma mao detectada"), frame_bgr

        hand_landmarks = results.multi_hand_landmarks[0]
        handedness = "Unknown"
        score = 0.8

        if results.multi_handedness:
            handedness = results.multi_handedness[0].classification[0].label
            score = results.multi_handedness[0].classification[0].score

        self.mp_draw.draw_landmarks(
            frame_bgr,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS
        )

        lm = hand_landmarks.landmark
        fingers = self._finger_states(lm, handedness)

        command, label = self._classify_gesture(fingers, lm)

        debug = f"{handedness} | T:{int(fingers[0])} I:{int(fingers[1])} M:{int(fingers[2])} R:{int(fingers[3])} P:{int(fingers[4])}"

        return GestureResult(command, label, float(score), True, debug), frame_bgr

    def _finger_states(self, lm, handedness: str) -> List[bool]:
        """
        Retorna estado dos dedos:
        [polegar, indicador, medio, anelar, mindinho]
        True = levantado/aberto.
        """

        # Para os quatro dedos principais, compara ponta com articulação PIP.
        index_up = lm[8].y < lm[6].y
        middle_up = lm[12].y < lm[10].y
        ring_up = lm[16].y < lm[14].y
        pinky_up = lm[20].y < lm[18].y

        # Polegar depende do lado da mão.
        # Em webcam espelhada, isso pode inverter; por isso tratamos de modo tolerante.
        if handedness == "Right":
            thumb_up = lm[4].x < lm[3].x
        else:
            thumb_up = lm[4].x > lm[3].x

        return [thumb_up, index_up, middle_up, ring_up, pinky_up]

    def _classify_gesture(self, fingers: List[bool], lm) -> Tuple[str, str]:
        thumb, index, middle, ring, pinky = fingers
        total_up = sum(fingers)

        # Punho fechado = emergência.
        if total_up == 0:
            return "EMERGENCY", "EMERGENCY STOP"

        # Mão aberta = parar.
        if total_up >= 4:
            return "STOP", "STOP"

        # Indicador + médio = coletar amostra.
        if index and middle and not thumb and not ring and not pinky:
            return "COLLECT", "COLLECT SAMPLE"

        # Cada dedo sozinho controla uma direção.
        if thumb and not index and not middle and not ring and not pinky:
            return "LEFT", "MOVE LEFT"

        if index and not thumb and not middle and not ring and not pinky:
            return "UP", "MOVE UP"

        if middle and not thumb and not index and not ring and not pinky:
            return "DOWN", "MOVE DOWN"

        if pinky and not thumb and not index and not middle and not ring:
            return "RIGHT", "MOVE RIGHT"

        # Qualquer gesto não mapeado = parar.
        return "STOP", "STOP"