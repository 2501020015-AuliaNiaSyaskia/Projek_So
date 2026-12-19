from collections import deque

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class ResourceGraph:

    def __init__(self, parent):

        self.cpu_data = deque(maxlen=30)
        self.ram_data = deque(maxlen=30)
        self.disk_data = deque(maxlen=30)

        self.figure = Figure(figsize=(8, 3.5), dpi=100)

        self.ax = self.figure.add_subplot(111)

        self.ax.set_title("Resource Usage")
        self.ax.set_xlabel("Waktu")
        self.ax.set_ylabel("Penggunaan (%)")
        self.ax.set_ylim(0, 100)
        self.ax.grid(True)

        self.cpu_line, = self.ax.plot(
            [], [], label="CPU"
        )

        self.ram_line, = self.ax.plot(
            [], [], label="RAM"
        )

        self.disk_line, = self.ax.plot(
            [], [], label="Disk"
        )

        self.ax.legend(loc="upper left")

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=parent
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    def update_graph(self, cpu, ram, disk):

        self.cpu_data.append(cpu)
        self.ram_data.append(ram)
        self.disk_data.append(disk)

        x = range(len(self.cpu_data))

        self.cpu_line.set_data(x, list(self.cpu_data))
        self.ram_line.set_data(x, list(self.ram_data))
        self.disk_line.set_data(x, list(self.disk_data))

        self.ax.set_xlim(0, max(10, len(self.cpu_data) - 1))

        self.canvas.draw_idle()
