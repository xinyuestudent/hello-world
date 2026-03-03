import tkinter as tk
from tkinter import messagebox
from datetime import datetime


class CountdownTimerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("倒计时小工具")
        self.root.geometry("420x320")
        self.root.resizable(False, False)

        self.running = False
        self.timer_job = None
        self.target_time: datetime | None = None

        self._build_ui()

    def _build_ui(self) -> None:
        title = tk.Label(self.root, text="桌面倒计时", font=("Microsoft YaHei", 17, "bold"))
        title.pack(pady=(14, 8))

        form = tk.Frame(self.root)
        form.pack(pady=8)

        tk.Label(form, text="名称:", font=("Microsoft YaHei", 11)).grid(row=0, column=0, sticky="e", padx=4, pady=6)
        self.name_var = tk.StringVar(value="我的计划")
        self.name_entry = tk.Entry(form, textvariable=self.name_var, width=24)
        self.name_entry.grid(row=0, column=1, columnspan=3, sticky="w", padx=4)

        tk.Label(form, text="开始日期:", font=("Microsoft YaHei", 11)).grid(row=1, column=0, sticky="e", padx=4, pady=6)

        now = datetime.now()
        self.year_var = tk.StringVar(value=str(now.year))
        self.month_var = tk.StringVar(value=str(now.month))
        self.day_var = tk.StringVar(value=str(now.day))

        self.year_entry = tk.Entry(form, textvariable=self.year_var, width=7, justify="center")
        self.year_entry.grid(row=1, column=1, padx=(4, 1), sticky="w")
        tk.Label(form, text="年").grid(row=1, column=1, padx=(60, 0), sticky="w")

        self.month_entry = tk.Entry(form, textvariable=self.month_var, width=4, justify="center")
        self.month_entry.grid(row=1, column=2, padx=(12, 1), sticky="w")
        tk.Label(form, text="月").grid(row=1, column=2, padx=(45, 0), sticky="w")

        self.day_entry = tk.Entry(form, textvariable=self.day_var, width=4, justify="center")
        self.day_entry.grid(row=1, column=3, padx=(12, 1), sticky="w")
        tk.Label(form, text="日").grid(row=1, column=3, padx=(45, 0), sticky="w")

        self.name_label = tk.Label(self.root, text="", font=("Microsoft YaHei", 12, "bold"), fg="#333")
        self.name_label.pack(pady=(10, 0))

        self.time_label = tk.Label(self.root, text="00天 00:00:00", font=("Consolas", 28, "bold"), fg="#0d47a1")
        self.time_label.pack(pady=8)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=8)

        self.start_btn = tk.Button(btn_frame, text="开始", width=10, command=self.start_timer)
        self.start_btn.grid(row=0, column=0, padx=5)

        self.pause_btn = tk.Button(btn_frame, text="暂停", width=10, command=self.pause_timer, state=tk.DISABLED)
        self.pause_btn.grid(row=0, column=1, padx=5)

        self.reset_btn = tk.Button(btn_frame, text="重置", width=10, command=self.reset_timer)
        self.reset_btn.grid(row=0, column=2, padx=5)

        tip = tk.Label(
            self.root,
            text="输入名称和开始倒计时日期（年/月/日），点击开始",
            font=("Microsoft YaHei", 9),
            fg="#666",
        )
        tip.pack(pady=(6, 0))

    def start_timer(self) -> None:
        if self.running:
            return

        if self.target_time is None:
            name = self.name_var.get().strip()
            if not name:
                messagebox.showerror("输入错误", "请输入倒计时名称")
                return

            try:
                year = int(self.year_var.get())
                month = int(self.month_var.get())
                day = int(self.day_var.get())
                self.target_time = datetime(year, month, day, 0, 0, 0)
            except ValueError:
                messagebox.showerror("输入错误", "请填写有效的年、月、日")
                return

            if self.target_time <= datetime.now():
                messagebox.showerror("输入错误", "开始日期必须晚于当前时间")
                self.target_time = None
                return

            self.name_label.config(text=f"{name} 倒计时")

        self.running = True
        self.start_btn.config(state=tk.DISABLED)
        self.pause_btn.config(state=tk.NORMAL)
        self._set_form_state(tk.DISABLED)
        self._tick()

    def pause_timer(self) -> None:
        self.running = False
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)

    def reset_timer(self) -> None:
        self.running = False
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.target_time = None
        self.name_label.config(text="")
        self.time_label.config(text="00天 00:00:00", fg="#0d47a1")
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)
        self._set_form_state(tk.NORMAL)

    def _set_form_state(self, state: str) -> None:
        self.name_entry.config(state=state)
        self.year_entry.config(state=state)
        self.month_entry.config(state=state)
        self.day_entry.config(state=state)

    def _tick(self) -> None:
        if self.target_time is None:
            return

        remaining = self.target_time - datetime.now()
        total_seconds = int(remaining.total_seconds())

        if total_seconds <= 0:
            self.time_label.config(text="00天 00:00:00", fg="#d32f2f")
            self.running = False
            self.start_btn.config(state=tk.NORMAL)
            self.pause_btn.config(state=tk.DISABLED)
            self._set_form_state(tk.NORMAL)
            self.root.bell()
            messagebox.showinfo("时间到", "倒计时结束！")
            self.target_time = None
            return

        days = total_seconds // 86400
        hours = (total_seconds % 86400) // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        self.time_label.config(text=f"{days:02d}天 {hours:02d}:{minutes:02d}:{seconds:02d}")

        if total_seconds <= 10:
            self.time_label.config(fg="#d32f2f")
        else:
            self.time_label.config(fg="#0d47a1")

        if self.running:
            self.timer_job = self.root.after(1000, self._tick)


def main() -> None:
    root = tk.Tk()
    CountdownTimerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
