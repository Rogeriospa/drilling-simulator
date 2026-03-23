# Responsável por criar gráficos em tempo real

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class LivePlotCanvas(FigureCanvas):
    def __init__(self, title=""):
        self.fig = Figure()
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)

        self.title = title
        self.x_data = []
        self.y_data = []

        self.ax.set_title(self.title)
        self.ax.set_xlabel("Depth")
        self.ax.set_ylabel(self.title)

    def update_plot(self, data):
        self.ax.clear()

        depth = [d["depth"] for d in data]
        pressure = [d["pressure"] for d in data]
        temperature = [d["temperature"] for d in data]
        flow = [d["flow_rate"] for d in data]

        self.ax.plot(depth, pressure, label="Pressure")
        self.ax.plot(depth, temperature, label="Temperature")
        self.ax.plot(depth, flow, label="Flow")

        self.ax.legend()
        self.draw()

        #self.ax.set_title(self.title)
        #self.ax.set_xlabel("Depth")
        #self.ax.set_ylabel(self.title)

        #self.draw()