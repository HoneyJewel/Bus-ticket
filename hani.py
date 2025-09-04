import tkinter as tk
from tkinter import ttk, messagebox

# Sample ticket pricing data
DESTINATIONS = {
    "New York": {"Economy": 30, "Business": 45, "VIP": 70},
    "Los Angeles": {"Economy": 50, "Business": 75, "VIP": 100},
    "Chicago": {"Economy": 35, "Business": 55, "VIP": 80}
}

class BusTicketApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚌 Bus Ticketing System")
        self.root.geometry("550x720")
        self.root.config(bg="#f8f9fa")

        self.tickets = []  # Store booked tickets

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(self.root, text="🚌 Bus Ticketing System", font=("Segoe UI", 22, "bold"), bg="#f8f9fa")
        title.pack(pady=20)

        self._create_input("Passenger Name:", "name_entry")
        self._create_dropdown("Destination:", list(DESTINATIONS.keys()), "destination_var", "destination_dropdown")
        self._create_dropdown("Class:", ["Economy", "Business", "VIP"], "class_var", "class_dropdown")
        self._create_input("Number of Seats:", "seats_entry")

        # Book Ticket Button
        book_btn = tk.Button(self.root, text="Book Ticket", font=("Segoe UI", 12, "bold"),
                             bg="#28a745", fg="white", padx=10, pady=6, command=self.book_ticket)
        book_btn.pack(pady=10)

        # View Bookings Button
        view_btn = tk.Button(self.root, text="View Bookings", font=("Segoe UI", 12, "bold"),
                             bg="#007bff", fg="white", padx=10, pady=6, command=self.view_bookings)
        view_btn.pack(pady=5)

        # Ticket display frame
        self.ticket_frame = tk.Frame(self.root, bg="white", bd=2, relief="groove")
        self.ticket_frame.pack(pady=20, padx=20, fill="x")
        self.ticket_frame.pack_forget()  # Hidden until booking

    def _create_input(self, label_text, attr_name):
        label = tk.Label(self.root, text=label_text, font=("Segoe UI", 12), bg="#f8f9fa")
        label.pack()
        entry = tk.Entry(self.root, font=("Segoe UI", 12), width=30)
        entry.pack(pady=5)
        setattr(self, attr_name, entry)

    def _create_dropdown(self, label_text, values, var_name, dropdown_name):
        label = tk.Label(self.root, text=label_text, font=("Segoe UI", 12), bg="#f8f9fa")
        label.pack()
        var = tk.StringVar()
        dropdown = ttk.Combobox(self.root, textvariable=var, values=values, state="readonly", font=("Segoe UI", 11))
        dropdown.pack(pady=5)
        setattr(self, var_name, var)
        setattr(self, dropdown_name, dropdown)

    def book_ticket(self):
        name = self.name_entry.get().strip()
        destination = self.destination_var.get()
        bus_class = self.class_var.get()
        seats = self.seats_entry.get().strip()

        if not name or not destination or not bus_class or not seats:
            messagebox.showerror("Input Error", "Please fill out all fields.")
            return

        try:
            seats = int(seats)
            if seats <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Input Error", "Number of seats must be a positive integer.")
            return

        price_per_seat = DESTINATIONS[destination][bus_class]
        total_price = price_per_seat * seats

        ticket = {
            "name": name,
            "destination": destination,
            "bus_class": bus_class,
            "seats": seats,
            "price_per_seat": price_per_seat,
            "total_price": total_price
        }

        self.tickets.append(ticket)
        self.show_ticket(ticket)

    def show_ticket(self, ticket):
        for widget in self.ticket_frame.winfo_children():
            widget.destroy()

        self.ticket_frame.pack(pady=20)

        tk.Label(self.ticket_frame, text="🎫 TICKET CONFIRMATION", font=("Segoe UI", 14, "bold"),
                 bg="white", fg="#343a40").pack(pady=10)

        self._ticket_line("Passenger Name:", ticket["name"])
        self._ticket_line("Destination:", ticket["destination"])
        self._ticket_line("Class:", ticket["bus_class"])
        self._ticket_line("Seats:", str(ticket["seats"]))
        self._ticket_line("Price per Seat:", f"${ticket['price_per_seat']}")
        self._ticket_line("Total Price:", f"${ticket['total_price']}")
        self._ticket_line("Status:", "✅ Confirmed")

        tk.Label(self.ticket_frame, text="Thank you for choosing our service!",
                 font=("Segoe UI", 10, "italic"), bg="white", fg="#555").pack(pady=(5, 10))

    def _ticket_line(self, label, value):
        row = tk.Frame(self.ticket_frame, bg="white")
        row.pack(anchor="w", padx=20, pady=2, fill="x")
        tk.Label(row, text=label, font=("Segoe UI", 11, "bold"), width=16, anchor="w", bg="white").pack(side="left")
        tk.Label(row, text=value, font=("Segoe UI", 11), anchor="w", bg="white").pack(side="left")

    def view_bookings(self):
        if not self.tickets:
            messagebox.showinfo("No Bookings", "No tickets have been booked yet.")
            return

        top = tk.Toplevel(self.root)
        top.title("📋 View Bookings")
        top.geometry("500x400")
        top.config(bg="#ffffff")

        tk.Label(top, text="📋 All Booked Tickets", font=("Segoe UI", 14, "bold"), bg="white").pack(pady=10)

        canvas = tk.Canvas(top, bg="#ffffff")
        scrollbar = ttk.Scrollbar(top, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="white")

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for i, ticket in enumerate(self.tickets, start=1):
            frame = tk.Frame(scroll_frame, bg="#f1f3f5", bd=1, relief="solid", padx=10, pady=5)
            frame.pack(fill="x", padx=10, pady=5)

            tk.Label(frame, text=f"Ticket #{i}", font=("Segoe UI", 11, "bold"), bg="#f1f3f5").pack(anchor="w")
            self._add_booking_line(frame, "Name", ticket["name"])
            self._add_booking_line(frame, "Destination", ticket["destination"])
            self._add_booking_line(frame, "Class", ticket["bus_class"])
            self._add_booking_line(frame, "Seats", ticket["seats"])
            self._add_booking_line(frame, "Total", f"${ticket['total_price']}")

    def _add_booking_line(self, parent, label, value):
        row = tk.Frame(parent, bg="#f1f3f5")
        row.pack(anchor="w", fill="x", pady=1)
        tk.Label(row, text=f"{label}:", font=("Segoe UI", 10, "bold"), bg="#f1f3f5", width=12, anchor="w").pack(side="left")
        tk.Label(row, text=value, font=("Segoe UI", 10), bg="#f1f3f5", anchor="w").pack(side="left")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = BusTicketApp(root)
    root.mainloop()
