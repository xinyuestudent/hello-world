import tkinter as tk
from tkinter import messagebox
from datetime import datetime

MAX_TIMERS = 8


class TimerRow:
    def __init__(self, master: tk.Widget, index: int) -> None:
        self.index = index
        self.running = False
        self.target_time: datetime | None = None

        self.frame = tk.Frame(master, bd=1, relief=tk.SOLID, bg="#f7f9fc", padx=8, pady=8)

        self.title_label = tk.Label(
            self.frame,
            text=f"倒计时 #{index + 1}",
            font=("Microsoft YaHei", 10, "bold"),
            bg="#f7f9fc",
            fg="#1f2d3d",
        )
        self.title_label.grid(row=0, column=0, sticky="w", pady=(0, 6))

        tk.Label(self.frame, text="名称", bg="#f7f9fc").grid(row=1, column=0, sticky="w")
        self.name_var = tk.StringVar(value=f"计划{index + 1}")
        self.name_entry = tk.Entry(self.frame, textvariable=self.name_var, width=14)
        self.name_entry.grid(row=2, column=0, padx=(0, 6), pady=(2, 6), sticky="w")

        tk.Label(self.frame, text="年", bg="#f7f9fc").grid(row=1, column=1, sticky="w")
        tk.Label(self.frame, text="月", bg="#f7f9fc").grid(row=1, column=2, sticky="w")
        tk.Label(self.frame, text="日", bg="#f7f9fc").grid(row=1, column=3, sticky="w")

        now = datetime.now()
        self.year_var = tk.StringVar(value=str(now.year))
        self.month_var = tk.StringVar(value=str(now.month))
        self.day_var = tk.StringVar(value=str(now.day))

        self.year_entry = tk.Entry(self.frame, textvariable=self.year_var, width=6, justify="center")
        self.month_entry = tk.Entry(self.frame, textvariable=self.month_var, width=4, justify="center")
        self.day_entry = tk.Entry(self.frame, textvariable=self.day_var, width=4, justify="center")

        self.year_entry.grid(row=2, column=1, pady=(2, 6), padx=2)
        self.month_entry.grid(row=2, column=2, pady=(2, 6), padx=2)
        self.day_entry.grid(row=2, column=3, pady=(2, 6), padx=2)

        self.time_label = tk.Label(
            self.frame,
            text="00天 00:00:00",
            font=("Consolas", 14, "bold"),
            fg="#0d47a1",
            bg="#f7f9fc",
        )
        self.time_label.grid(row=3, column=0, columnspan=3, sticky="w", pady=(2, 0))

        self.status_label = tk.Label(self.frame, text="未开始", fg="#666", bg="#f7f9fc")
        self.status_label.grid(row=3, column=3, sticky="e", pady=(2, 0))

        btn_frame = tk.Frame(self.frame, bg="#f7f9fc")
        btn_frame.grid(row=4, column=0, columnspan=4, sticky="w", pady=(8, 0))

        self.start_btn = tk.Button(btn_frame, text="开始", width=7)
        self.pause_btn = tk.Button(btn_frame, text="暂停", width=7, state=tk.DISABLED)
        self.reset_btn = tk.Button(btn_frame, text="重置", width=7)
        self.delete_btn = tk.Button(btn_frame, text="删除", width=7, fg="#b71c1c")

        self.start_btn.grid(row=0, column=0, padx=(0, 4))
        self.pause_btn.grid(row=0, column=1, padx=4)
        self.reset_btn.grid(row=0, column=2, padx=4)
        self.delete_btn.grid(row=0, column=3, padx=4)

    def set_form_state(self, state: str) -> None:
        self.name_entry.config(state=state)
        self.year_entry.config(state=state)
        self.month_entry.config(state=state)
        self.day_entry.config(state=state)

    def refresh_index(self, index: int) -> None:
        self.index = index
        self.title_label.config(text=f"倒计时 #{index + 1}")


class CountdownTimerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("多倒计时小工具")
        self.root.geometry("660x760")
        self.root.configure(bg="#eef2f7")
        self.root.resizable(False, False)

        self.rows: list[TimerRow] = []
        self.tick_job = None

        self._build_ui()
        self._add_timer_row()

    def _build_ui(self) -> None:
        title = tk.Label(
            self.root,
            text="桌面多倒计时（最多 8 个）",
            font=("Microsoft YaHei", 16, "bold"),
            bg="#eef2f7",
            fg="#1f2d3d",
        )
        title.pack(pady=(12, 8))

        top = tk.Frame(self.root, bg="#eef2f7")
        top.pack(pady=(0, 8), fill="x", padx=12)

        self.add_btn = tk.Button(top, text="+ 添加倒计时", command=self._add_timer_row)
        self.add_btn.pack(side="left")

        self.count_label = tk.Label(top, text="已添加 0/8", fg="#555", bg="#eef2f7")
        self.count_label.pack(side="left", padx=12)

        tk.Label(top, text="支持同时运行，可删除任意倒计时", fg="#666", bg="#eef2f7").pack(side="right")

        list_wrap = tk.Frame(self.root, bg="#eef2f7")
        list_wrap.pack(fill="both", expand=True, padx=12, pady=(0, 10))

        self.canvas = tk.Canvas(list_wrap, bg="#eef2f7", highlightthickness=0)
        self.scrollbar = tk.Scrollbar(list_wrap, orient="vertical", command=self.canvas.yview)
        self.rows_container = tk.Frame(self.canvas, bg="#eef2f7")

        self.rows_container.bind(
            "<Configure>",
            lambda _e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )

        self.canvas.create_window((0, 0), window=self.rows_container, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

    def _add_timer_row(self) -> None:
        if len(self.rows) >= MAX_TIMERS:
            messagebox.showwarning("已达上限", "最多只能添加 8 个倒计时")
            return

        row = TimerRow(self.rows_container, len(self.rows))
        row.frame.pack(fill="x", pady=6)
        row.start_btn.config(command=lambda r=row: self.start_timer(r))
        row.pause_btn.config(command=lambda r=row: self.pause_timer(r))
        row.reset_btn.config(command=lambda r=row: self.reset_timer(r))
        row.delete_btn.config(command=lambda r=row: self.delete_timer(r))

        self.rows.append(row)
        self._update_counter()

    def delete_timer(self, row: TimerRow) -> None:
        if row.running:
            row.running = False

        row.frame.destroy()
        self.rows = [r for r in self.rows if r is not row]

        for idx, timer_row in enumerate(self.rows):
            timer_row.refresh_index(idx)

        if not self.rows:
            self._add_timer_row()
        else:
            self._update_counter()

    def _update_counter(self) -> None:
        self.count_label.config(text=f"已添加 {len(self.rows)}/{MAX_TIMERS}")
        self.add_btn.config(state=tk.NORMAL if len(self.rows) < MAX_TIMERS else tk.DISABLED)

    def start_timer(self, row: TimerRow) -> None:
        if row.running:
            return

        if row.target_time is None:
            name = row.name_var.get().strip()
            if not name:
                messagebox.showerror("输入错误", f"倒计时 #{row.index + 1} 请输入名称")
                return

            try:
                year = int(row.year_var.get())
                month = int(row.month_var.get())
                day = int(row.day_var.get())
                row.target_time = datetime(year, month, day, 0, 0, 0)
            except ValueError:
                messagebox.showerror("输入错误", f"倒计时 #{row.index + 1} 的日期无效")
                return

            if row.target_time <= datetime.now():
                messagebox.showerror("输入错误", f"倒计时 #{row.index + 1} 的日期必须晚于当前时间")
                row.target_time = None
                return

            row.status_label.config(text=f"{name} 进行中", fg="#1565c0")

        row.running = True
        row.start_btn.config(state=tk.DISABLED)
        row.pause_btn.config(state=tk.NORMAL)
        row.set_form_state(tk.DISABLED)
        self._ensure_tick_loop()

    def pause_timer(self, row: TimerRow) -> None:
        row.running = False
        row.start_btn.config(state=tk.NORMAL)
        row.pause_btn.config(state=tk.DISABLED)

    def reset_timer(self, row: TimerRow) -> None:
        row.running = False
        row.target_time = None
        row.time_label.config(text="00天 00:00:00", fg="#0d47a1")
        row.status_label.config(text="未开始", fg="#666")
        row.start_btn.config(state=tk.NORMAL)
        row.pause_btn.config(state=tk.DISABLED)
        row.set_form_state(tk.NORMAL)

    def _ensure_tick_loop(self) -> None:
        if self.tick_job is None:
            self._tick_all()

    def _tick_all(self) -> None:
        for row in self.rows:
            if not row.running or row.target_time is None:
                continue

            remaining = row.target_time - datetime.now()
            total_seconds = int(remaining.total_seconds())

            if total_seconds <= 0:
                row.running = False
                row.target_time = None
                row.time_label.config(text="00天 00:00:00", fg="#d32f2f")
                row.status_label.config(text="已结束", fg="#d32f2f")
                row.start_btn.config(state=tk.NORMAL)
                row.pause_btn.config(state=tk.DISABLED)
                row.set_form_state(tk.NORMAL)
                self.root.bell()
                messagebox.showinfo("时间到", f"倒计时 #{row.index + 1} 已结束！")
                continue

            days = total_seconds // 86400
            hours = (total_seconds % 86400) // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60

            row.time_label.config(text=f"{days:02d}天 {hours:02d}:{minutes:02d}:{seconds:02d}")
            row.time_label.config(fg="#d32f2f" if total_seconds <= 10 else "#0d47a1")

        if any(r.running for r in self.rows):
            self.tick_job = self.root.after(1000, self._tick_all)
        else:
            self.tick_job = None


def main() -> None:
    root = tk.Tk()
    CountdownTimerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
