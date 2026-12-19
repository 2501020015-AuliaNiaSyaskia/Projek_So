import tkinter as tk
from tkinter import ttk, messagebox

from logger import export_resource
from collector import get_resource_usage, get_process_list
from process import terminate_process, force_kill_process
from graph import ResourceGraph


class TaskManagerApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Linux Task Manager Advanced")
        self.root.geometry("1100x750")
        self.root.minsize(900, 650)

        self.build_interface()

        self.refresh_resources()
        self.refresh_processes()

    def build_interface(self):

        # Title
        title = ttk.Label(
            self.root,
            text="LINUX TASK MANAGER ADVANCED",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        # Resource information
        resource_frame = ttk.Frame(self.root)
        resource_frame.pack(fill="x", padx=15, pady=5)

        self.cpu_label = ttk.Label(
            resource_frame,
            text="CPU: 0%",
            font=("Arial", 12, "bold")
        )

        self.ram_label = ttk.Label(
            resource_frame,
            text="RAM: 0%",
            font=("Arial", 12, "bold")
        )

        self.disk_label = ttk.Label(
            resource_frame,
            text="Disk: 0%",
            font=("Arial", 12, "bold")
        )

        self.cpu_label.pack(side="left", padx=20)
        self.ram_label.pack(side="left", padx=20)
        self.disk_label.pack(side="left", padx=20)

        # Buttons - dipindahkan ke bagian atas
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", pady=8, padx=15)

        ttk.Button(
            button_frame,
            text="Refresh",
            command=self.refresh_all
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="SIGTERM",
            command=self.kill_with_sigterm
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="SIGKILL",
            command=self.kill_with_sigkill
        ).pack(side="left", padx=5)

        # Graph
        graph_frame = ttk.LabelFrame(
            self.root,
            text="Resource Usage Graph"
        )

        graph_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        self.graph = ResourceGraph(graph_frame)

        # Process table
        process_frame = ttk.LabelFrame(
            self.root,
            text="Running Processes"
        )

        process_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=5
        )

        columns = (
            "pid",
            "name",
            "cpu",
            "memory",
            "username",
            "status"
        )

        self.process_table = ttk.Treeview(
            process_frame,
            columns=columns,
            show="headings",
            height=10
        )

        headings = {
            "pid": "PID",
            "name": "Process Name",
            "cpu": "CPU (%)",
            "memory": "RAM (%)",
            "username": "User",
            "status": "Status"
        }

        widths = {
            "pid": 70,
            "name": 200,
            "cpu": 90,
            "memory": 90,
            "username": 140,
            "status": 100
        }

        for column in columns:

            self.process_table.heading(
                column,
                text=headings[column]
            )

            self.process_table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            process_frame,
            orient="vertical",
            command=self.process_table.yview
        )

        self.process_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.process_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

    # Refresh resource information
    def refresh_resources(self):

        try:
            data = get_resource_usage()

            export_resource(data)

            self.cpu_label.config(
                text=f"CPU: {data['cpu']:.1f}%"
            )

            self.ram_label.config(
                text=(
                    f"RAM: {data['ram']:.1f}% "
                    f"({data['ram_used']:.2f}/"
                    f"{data['ram_total']:.2f} GB)"
                )
            )

            self.disk_label.config(
                text=(
                    f"Disk: {data['disk']:.1f}% "
                    f"({data['disk_used']:.2f}/"
                    f"{data['disk_total']:.2f} GB)"
                )
            )

            self.graph.update_graph(
                data["cpu"],
                data["ram"],
                data["disk"]
            )

        except Exception as error:
            print("Monitoring error:", error)

        self.root.after(1000, self.refresh_resources)

    # Refresh process list
    def refresh_processes(self):

        try:
            processes = get_process_list()

            for item in self.process_table.get_children():
                self.process_table.delete(item)

            for process in processes:

                self.process_table.insert(
                    "",
                    "end",
                    values=(
                        process["pid"],
                        process["name"],
                        f"{process['cpu']:.1f}",
                        f"{process['memory']:.1f}",
                        process["username"],
                        process["status"]
                    )
                )

        except Exception as error:
            print("Process error:", error)

        self.root.after(2500, self.refresh_processes)

    # Refresh button
    def refresh_all(self):

        self.refresh_processes()

    # Get selected process PID
    def get_selected_pid(self):

        selected = self.process_table.selection()

        if not selected:
            messagebox.showwarning(
                "Peringatan",
                "Pilih proses terlebih dahulu."
            )
            return None

        values = self.process_table.item(
            selected[0],
            "values"
        )

        return int(values[0])

    # SIGTERM function
    def kill_with_sigterm(self):

        pid = self.get_selected_pid()

        if pid is None:
            return

        confirm = messagebox.askyesno(
            "Konfirmasi SIGTERM",
            f"Apakah Anda yakin ingin menghentikan PID {pid}?"
        )

        if not confirm:
            return

        success, message = terminate_process(pid)

        if success:
            messagebox.showinfo(
                "Berhasil",
                message
            )
        else:
            messagebox.showerror(
                "Gagal",
                message
            )

        self.refresh_processes()

    # SIGKILL function
    def kill_with_sigkill(self):

        pid = self.get_selected_pid()

        if pid is None:
            return

        confirm = messagebox.askyesno(
            "Konfirmasi SIGKILL",
            f"PERINGATAN: PID {pid} akan dihentikan secara paksa. Lanjutkan?"
        )

        if not confirm:
            return

        success, message = force_kill_process(pid)

        if success:
            messagebox.showinfo(
                "Berhasil",
                message
            )
        else:
            messagebox.showerror(
                "Gagal",
                message
            )

        self.refresh_processes()
