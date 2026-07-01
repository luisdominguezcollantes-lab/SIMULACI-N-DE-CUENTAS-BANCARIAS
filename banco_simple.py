from datetime import datetime

class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo_inicial, limite_descubierto):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial
        self.limite_descubierto = limite_descubierto
        self.historial = []
        self._registrar("INICIAL", saldo_inicial, f"Saldo inicial")
    
    def depositar(self, monto):
        if monto <= 0:
            print("Error: El monto debe ser positivo")
            return False
        self.saldo += monto
        self._registrar("DEPÓSITO", monto, "Depósito")
        print(f"Depósito de ${monto:.2f} realizado. Saldo: ${self.saldo:.2f}")
        return True
    
    def retirar(self, monto):
        if monto <= 0:
            print("Error: El monto debe ser positivo")
            return False
        if monto > self.saldo + self.limite_descubierto:
            print(f"Error: Fondos insuficientes. Disponible: ${self.saldo + self.limite_descubierto:.2f}")
            return False
        self.saldo -= monto
        self._registrar("RETIRO", monto, "Retiro")
        print(f"Retiro de ${monto:.2f} realizado. Saldo: ${self.saldo:.2f}")
        return True
    
    def transferir(self, monto, cuenta_destino):
        if monto <= 0:
            print("Error: El monto debe ser positivo")
            return False
        if monto > self.saldo + self.limite_descubierto:
            print(f"Error: Fondos insuficientes")
            return False
        
        self.saldo -= monto
        cuenta_destino.saldo += monto
        self._registrar("TRANSFERENCIA", monto, f"Transferencia a {cuenta_destino.titular}")
        cuenta_destino._registrar("RECEPCIÓN", monto, f"Recepción de {self.titular}")
        print(f"Transferencia de ${monto:.2f} realizada a {cuenta_destino.titular}")
        return True
    
    def mostrar_estado(self):
        disponible = self.saldo + self.limite_descubierto
        print(f"\n{'='*50}")
        print(f"Titular: {self.titular}")
        print(f"Número: {self.numero_cuenta}")
        print(f"Saldo: ${self.saldo:.2f}")
        print(f"Límite descubierto: ${self.limite_descubierto:.2f}")
        print(f"Disponible: ${disponible:.2f}")
        print(f"{'='*50}\n")
    
    def mostrar_historial(self):
        print(f"\n--- Historial de {self.titular} ---")
        for trans in self.historial:
            print(f"{trans['fecha']} | {trans['tipo']:<12} | ${trans['monto']:.2f} | {trans['descripcion']}")
        print()
    
    def _registrar(self, tipo, monto, descripcion):
        self.historial.append({
            'fecha': datetime.now().strftime("%d/%m/%Y %H:%M"),
            'tipo': tipo,
            'monto': monto,
            'descripcion': descripcion
        })


class SistemaBancario:
    
    def __init__(self):
        self.cuentas = {}
    
    def crear_cuenta(self, titular, numero, saldo, limite):
        if numero in self.cuentas:
            print("Error: Esa cuenta ya existe")
            return
        self.cuentas[numero] = CuentaBancaria(titular, numero, saldo, limite)
        print(f"Cuenta creada para {titular}")
    
    def obtener_cuenta(self, numero):
        if numero not in self.cuentas:
            print("Error: Cuenta no encontrada")
            return None
        return self.cuentas[numero]
    
    def guardar_historial(self, archivo="historial.txt"):
        with open(archivo, 'w', encoding='utf-8') as f:
            f.write("HISTORIAL DEL SISTEMA BANCARIO\n")
            f.write(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            f.write("="*60 + "\n\n")
            
            for numero, cuenta in self.cuentas.items():
                f.write(f"Titular: {cuenta.titular}\n")
                f.write(f"Número: {numero}\n")
                f.write(f"Saldo actual: ${cuenta.saldo:.2f}\n")
                f.write(f"{'─'*60}\n")
                for trans in cuenta.historial:
                    f.write(f"{trans['fecha']} | {trans['tipo']:<12} | ${trans['monto']:.2f} | {trans['descripcion']}\n")
                f.write(f"\n{'='*60}\n\n")
        
        print(f"Historial guardado en '{archivo}'")

def menu_principal():
    sistema = SistemaBancario()
    
    while True:
        print("\n" + "="*40)
        print("SISTEMA BANCARIO")
        print("="*40)
        print("1. Crear cuenta")
        print("2. Depositar")
        print("3. Retirar")
        print("4. Transferir")
        print("5. Ver estado de cuenta")
        print("6. Ver historial")
        print("7. Guardar historial en archivo")
        print("8. Salir")
        
        opcion = input("\nElige una opción (1-8): ").strip()
        
        if opcion == "1":
            print("\n--- CREAR CUENTA ---")
            titular = input("Nombre del titular: ").strip()
            numero = input("Número de cuenta: ").strip()
            saldo = float(input("Saldo inicial: $"))
            limite = float(input("Límite de descubierto: $"))
            sistema.crear_cuenta(titular, numero, saldo, limite)
        
        elif opcion == "2":
            print("\n--- DEPOSITAR ---")
            numero = input("Número de cuenta: ").strip()
            cuenta = sistema.obtener_cuenta(numero)
            if cuenta:
                monto = float(input("Monto a depositar: $"))
                cuenta.depositar(monto)
        
        elif opcion == "3":
            print("\n--- RETIRAR ---")
            numero = input("Número de cuenta: ").strip()
            cuenta = sistema.obtener_cuenta(numero)
            if cuenta:
                monto = float(input("Monto a retirar: $"))
                cuenta.retirar(monto)
        
        elif opcion == "4":
            print("\n--- TRANSFERIR ---")
            numero_origen = input("Tu número de cuenta: ").strip()
            cuenta_origen = sistema.obtener_cuenta(numero_origen)
            if cuenta_origen:
                numero_destino = input("Número de cuenta destino: ").strip()
                cuenta_destino = sistema.obtener_cuenta(numero_destino)
                if cuenta_destino:
                    monto = float(input("Monto a transferir: $"))
                    cuenta_origen.transferir(monto, cuenta_destino)
        
        elif opcion == "5":
            print("\n--- ESTADO DE CUENTA ---")
            numero = input("Número de cuenta: ").strip()
            cuenta = sistema.obtener_cuenta(numero)
            if cuenta:
                cuenta.mostrar_estado()
        
        elif opcion == "6":
            print("\n--- HISTORIAL ---")
            numero = input("Número de cuenta: ").strip()
            cuenta = sistema.obtener_cuenta(numero)
            if cuenta:
                cuenta.mostrar_historial()
        
        elif opcion == "7":
            sistema.guardar_historial()
        
        elif opcion == "8":
            print("¡Hasta luego!")
            break
        
        else:
            print("Opción no válida")

if __name__ == "__main__":
    menu_principal()