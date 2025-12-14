import customtkinter as ctk
import math

def calculate_vcf_astm1980(dens15, temperature, fuel_type, custom_alpha=None):
    """
    Calculate the VCF based on ASTM D1250-80 approximation.
    :param dens15: Density @15°C (g/cm³)
    :param temperature: Current temperature (°C)
    :param fuel_type: 'HFO', 'MGO', or 'Custom'
    :param custom_alpha: User-defined thermal expansion coefficient (if 'Custom' is selected)
    :return: VCF (Volume Correction Factor)
    """
    delta_t = temperature - 15

    # Determine the thermal expansion coefficient (alpha) based on fuel type
    if fuel_type == 'HFO':  # Heavy Fuel Oil
        alpha = 0.00064
    elif fuel_type == 'MGO':  # Marine Gas Oil
        alpha = 0.00075
    elif fuel_type == 'Custom':
        # Use the user-defined alpha value
        alpha = custom_alpha
    else:
        # Default fallback (e.g., unknown type)
        alpha = 0.00064

    # Calculate VCF
    vcf = math.exp(-alpha * delta_t)
    return vcf

def calculate_bunker():
    try:
        # Get user inputs
        temperature = float(entry_temperature.get())  # Temperature (°C)
        dens15 = float(entry_dens15.get())           # Density @15°C (g/cm³)
        volume = float(entry_volume.get())           # Volume (m³)

        # Get selected fuel type
        fuel_type = fuel_type_var.get()

        # Handle the custom alpha input
        if fuel_type == 'Custom':
            custom_alpha_str = entry_custom_alpha.get()
            custom_alpha = float(custom_alpha_str)
        else:
            custom_alpha = None  # Not used for fixed types

        # Convert density from g/cm³ to kg/m³
        dens15_kg_m3 = dens15 * 1000

        # Calculate VCF using the selected fuel type and possibly custom alpha
        vcf = calculate_vcf_astm1980(dens15, temperature, fuel_type, custom_alpha)

        # Calculate the density at the given temperature
        density_at_temp = dens15_kg_m3 * vcf

        # Calculate the weight in kilograms
        weight_kg = volume * density_at_temp

        # Convert weight to metric tons (MT)
        weight_mt = weight_kg / 1000

        # Display the result
        if fuel_type == 'Custom':
            result_text = (
                f"Fuel Type: Custom (α = {custom_alpha:.6f})\n"
                f"MT (Air): {weight_mt:.3f} metric tons\n"
                f"VCF: {vcf:.5f}"
            )
        else:
            result_text = (
                f"Fuel Type: {fuel_type}\n"
                f"MT (Air): {weight_mt:.3f} metric tons\n"
                f"VCF: {vcf:.5f}"
            )
        
        result_label.configure(text=result_text)
    except ValueError:
        result_label.configure(text="Please enter valid numbers.")
    except Exception as e:
        result_label.configure(text=f"Error: {str(e)}")

def toggle_custom_alpha_entry(*args):
    """
    Show or hide the custom alpha entry based on the selected fuel type.
    """
    # Get the selected fuel type
    selected_fuel = fuel_type_var.get()
    
    if selected_fuel == 'Custom':
        # Show the custom alpha input field
        custom_alpha_frame.pack(pady=8)
    else:
        # Hide the custom alpha input field
        custom_alpha_frame.pack_forget()

# UI Configuration
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("ASTM 1980 Bunker Calculator")
root.geometry("400x620")

frame = ctk.CTkFrame(master=root)
frame.pack(pady=20, padx=20, fill="both", expand=True)

# Temperature input
label_temperature = ctk.CTkLabel(master=frame, text="Temperature (°C):")
label_temperature.pack(pady=8)
entry_temperature = ctk.CTkEntry(master=frame, placeholder_text="e.g., 25")
entry_temperature.pack(pady=8)

# Density input
label_dens15 = ctk.CTkLabel(master=frame, text="Density @15°C (g/cm³):")
label_dens15.pack(pady=8)
entry_dens15 = ctk.CTkEntry(master=frame, placeholder_text="e.g., 0.8814")
entry_dens15.pack(pady=8)

# Volume input
label_volume = ctk.CTkLabel(master=frame, text="Volume (m³):")
label_volume.pack(pady=8)
entry_volume = ctk.CTkEntry(master=frame, placeholder_text="e.g., 35.6")
entry_volume.pack(pady=8)

# Fuel type selection dropdown
label_fuel_type = ctk.CTkLabel(master=frame, text="Select Fuel Type:")
label_fuel_type.pack(pady=8)

# Fuel type selection variable (Default is HFO)
fuel_type_var = ctk.StringVar(value="HFO")

# Fuel type options: HFO, MGO, Custom
fuel_type_selector = ctk.CTkOptionMenu(master=frame, variable=fuel_type_var, values=["HFO", "MGO", "Custom"])
fuel_type_selector.pack(pady=8)

# Frame for the custom alpha input (initially hidden)
custom_alpha_frame = ctk.CTkFrame(master=frame)

# Custom alpha label
label_custom_alpha = ctk.CTkLabel(master=custom_alpha_frame, text="Custom α (alpha):")
label_custom_alpha.pack(side="left", padx=10)

# Custom alpha entry field
entry_custom_alpha = ctk.CTkEntry(master=custom_alpha_frame, placeholder_text="e.g., 0.00070", width=120)
entry_custom_alpha.pack(side="left", padx=10)

# Calculate button
calculate_button = ctk.CTkButton(master=frame, text="Calculate", command=calculate_bunker)
calculate_button.pack(pady=20)

# Result display label
result_label = ctk.CTkLabel(master=frame, text="", font=ctk.CTkFont(size=16, weight="bold"))
result_label.pack(pady=20)

# Bind the fuel type selection to toggle the custom alpha input field visibility
fuel_type_var.trace_add("write", toggle_custom_alpha_entry)

# Start the main loop
root.mainloop()