# Solicitar al usuario el número de VLAN
vlan = int(input("Ingrese el número de VLAN: "))

# Evaluar el rango
if 1 <= vlan <= 1005:
    print(f"La VLAN {vlan} corresponde al RANGO NORMAL (1-1005).")
elif 1006 <= vlan <= 4094:
    print(f"La VLAN {vlan} corresponde al RANGO EXTENDIDO (1006-4094).")
else:
    print(f"La VLAN {vlan} no es válida. Debe estar entre 1 y 4094.")