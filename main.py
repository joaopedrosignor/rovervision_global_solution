"""
RoverVision — projeto inicial para Global Solution.

Requisitos atendidos:
- Captura de vídeo em tempo real;
- Inferência visual com MediaPipe Hands;
- Aplicação prática no contexto espacial;
- Interface visual em OpenCV;
- Simulação de rover sem hardware.
"""

import cv2

from config import CAMERA_INDEX, SIM_W, SIM_H
from gesture_detector import GestureDetector
from rover_simulator import RoverSimulator
from ui import RoverVisionUI


def main():
    cap = cv2.VideoCapture(CAMERA_INDEX)

    if not cap.isOpened():
        print("Erro: nao foi possivel abrir a webcam.")
        print("Tente trocar CAMERA_INDEX em config.py para 1 ou 2.")
        return

    detector = GestureDetector()
    simulator = RoverSimulator(width=SIM_W, height=SIM_H)
    ui = RoverVisionUI()

    cv2.namedWindow("RoverVision", cv2.WINDOW_NORMAL)

    while True:
        success, frame = cap.read()

        if not success:
            print("Erro: nao foi possivel ler frame da webcam.")
            break

        # Espelha a webcam para interação mais natural.
        frame = cv2.flip(frame, 1)

        gesture_result, processed_frame = detector.process(frame)

        # Atualiza simulação com base no comando reconhecido.
        simulator.update(gesture_result.command)

        # Renderiza interface final.
        dashboard = ui.render(processed_frame, gesture_result, simulator)

        cv2.imshow("RoverVision", dashboard)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break
        elif key == ord("r"):
            simulator.reset()
        elif key == ord("c"):
            simulator.clear_samples_count()

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
