import tkinter as tk
from tkinter import messagebox, ttk
import json
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        self.data_file = "tasks.json"
        self.tasks = []
        
        self.load_tasks()
        self.create_widgets()
        self.refresh_task_list()
    
    def create_widgets(self):
        title_label = tk.Label(
            self.root, 
            text="My To-Do List", 
            font=("Arial", 20, "bold"),
            bg="#4CAF50",
            fg="white",
            pady=10
        )
        title_label.pack(fill=tk.X)
        
        input_frame = tk.Frame(self.root, bg="#f0f0f0", pady=10)
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            input_frame, 
            text="Add New Task:", 
            font=("Arial", 12),
            bg="#f0f0f0"
        ).pack(anchor=tk.W, padx=5)
        
        self.task_entry = tk.Entry(
            input_frame, 
            font=("Arial", 12),
            width=40
        )
        self.task_entry.pack(side=tk.LEFT, padx=5, pady=5)
        self.task_entry.bind("<Return>", lambda e: self.add_task())
        
        add_btn = tk.Button(
            input_frame,
            text="Add",
            font=("Arial", 10, "bold"),
            bg="#4CAF50",
            fg="white",
            command=self.add_task,
            cursor="hand2",
            width=8
        )
        add_btn.pack(side=tk.LEFT, padx=5)
        
        list_frame = tk.Frame(self.root)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Arial", 11),
            selectmode=tk.SINGLE,
            yscrollcommand=scrollbar.set,
            selectbackground="#4CAF50",
            height=15
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        button_frame = tk.Frame(self.root, bg="#f0f0f0", pady=10)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        complete_btn = tk.Button(
            button_frame,
            text="Mark Complete",
            font=("Arial", 10),
            bg="#2196F3",
            fg="white",
            command=self.mark_complete,
            cursor="hand2",
            width=15
        )
        complete_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = tk.Button(
            button_frame,
            text="Delete Task",
            font=("Arial", 10),
            bg="#f44336",
            fg="white",
            command=self.delete_task,
            cursor="hand2",
            width=15
        )
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="Clear All",
            font=("Arial", 10),
            bg="#FF9800",
            fg="white",
            command=self.clear_all,
            cursor="hand2",
            width=15
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 9),
            bg="#f0f0f0",
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X, padx=10, pady=5)
        
        self.update_status()
    
    def add_task(self):
        task_text = self.task_entry.get().strip()
        
        if not task_text:
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        
        task = {
            "text": task_text,
            "completed": False
        }
        
        self.tasks.append(task)
        self.task_entry.delete(0, tk.END)
        self.save_tasks()
        self.refresh_task_list()
        self.update_status()
    
    def mark_complete(self):
        try:
            index = self.task_listbox.curselection()[0]
            self.tasks[index]["completed"] = not self.tasks[index]["completed"]
            self.save_tasks()
            self.refresh_task_list()
            self.update_status()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task!")
    
    def delete_task(self):
        try:
            index = self.task_listbox.curselection()[0]
            task_text = self.tasks[index]["text"]
            
            if messagebox.askyesno("Confirm", f"Delete task: '{task_text}'?"):
                del self.tasks[index]
                self.save_tasks()
                self.refresh_task_list()
                self.update_status()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task!")
    
    def clear_all(self):
        if not self.tasks:
            messagebox.showinfo("Info", "No tasks to clear!")
            return
        
        if messagebox.askyesno("Confirm", "Clear all tasks?"):
            self.tasks = []
            self.save_tasks()
            self.refresh_task_list()
            self.update_status()
    
    def refresh_task_list(self):
        self.task_listbox.delete(0, tk.END)
        
        for i, task in enumerate(self.tasks):
            status = "✓" if task["completed"] else "○"
            display_text = f"{status} {task['text']}"
            
            self.task_listbox.insert(tk.END, display_text)
            
            if task["completed"]:
                self.task_listbox.itemconfig(i, fg="gray")
    
    def update_status(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["completed"])
        pending = total - completed
        
        self.status_label.config(
            text=f"Total: {total} | Completed: {completed} | Pending: {pending}"
        )
    
    def save_tasks(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def load_tasks(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.tasks = json.load(f)
            except:
                self.tasks = []
        else:
            self.tasks = []

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()