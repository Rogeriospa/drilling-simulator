"""
Interface gráfica principal (Dashboard).
"""

from PySide6.QtWidgets import *
from PySide6.QtCore import QTimer, Qt

from simulation.drilling_simulator import DrillingSimulator
from visualization.plot_2d import LivePlotCanvas
from visualization.well_view import get_well_visual
from ml.kick_detection import KickDetector
from database.db import create_db, insert_data
from export.export_csv import export_simulation


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Drilling Simulator PRO")

        # Cria banco
        create_db()

        layout = QHBoxLayout()
        self.setLayout(layout)

        # SIDEBAR
        sidebar = QVBoxLayout()

        self.status = QLabel("Status: Parado")
        sidebar.addWidget(self.status)

        self.depth_input = QLineEdit()
        self.depth_input.setPlaceholderText("Profundidade final")
        sidebar.addWidget(self.depth_input)

        btn_start = QPushButton("Iniciar")
        btn_start.clicked.connect(self.start)
        sidebar.addWidget(btn_start)

        btn_stop = QPushButton("Parar")
        btn_stop.clicked.connect(self.stop)
        sidebar.addWidget(btn_stop)

        btn_export = QPushButton("Exportar CSV")
        btn_export.clicked.connect(self.export)
        sidebar.addWidget(btn_export)

        self.alert = QLabel("Sistema OK")
        sidebar.addWidget(self.alert)

        self.well = QLabel("")
        self.well.setAlignment(Qt.AlignCenter)
        sidebar.addWidget(self.well)

        layout.addLayout(sidebar)

        # GRÁFICO
        self.canvas = LivePlotCanvas()
        layout.addWidget(self.canvas)

        # LÓGICA
        self.sim = None
        self.data = []
        self.ml = KickDetector()

        self.timer = QTimer()
        self.timer.timeout.connect(self.loop)

    def start(self):
        """Inicia simulação"""
        max_depth = float(self.depth_input.text() or 1000)
        self.sim = DrillingSimulator(max_depth)
        self.data = []
        self.timer.start(500)
        self.status.setText("Rodando")

    def stop(self):
        """Para simulação"""
        self.timer.stop()
        self.status.setText("Parado")

    def export(self):
        """Exporta dados"""
        export_simulation(self.data)
        self.alert.setText("Exportado com sucesso!")

    def loop(self):
        """Loop principal"""

        step = self.sim.step()

        if step is None:
            self.stop()
            return

        self.data.append(step)

        # salva no banco
        insert_data(step)

        # atualiza gráfico
        self.canvas.update_plot(self.data)

        # atualiza poço
        self.well.setText(get_well_visual(step["depth"], self.sim.max_depth))

        # ML
        self.ml.train(self.data)
        result = self.ml.predict(step)

        self.alert.setText(result)