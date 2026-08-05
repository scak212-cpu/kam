import random

# 1. Dibujos del ahorcado según los intentos restantes
AHORCADO_DIBUJOS = [
    """
       +---+

       |   |
           |
           |
           |
           |
     =========""",
    """
       +---+

       |   |
       O   |
           |
           |
           |
     =========""",
    """
       +---+

       |   |
       O   |

       |   |
           |
           |
     =========""",
    """
       +---+

       |   |
       O   |
      /|   |
           |
           |
     =========""",
    """
       +---+

       |   |
       O   |
      /|\\  |
           |
           |
     =========""",
    """
       +---+

       |   |
       O   |
      /|\\  |
      /    |
           |
     =========""",
    """
       +---+

       |   |
       O   |
      /|\\  |
      / \\  |
           |
     ========="""
]

# 2. Lista de palabras para el juego (puedes agregar las que quieras)
PALABRAS = [
    "python", "computadora", "programacion", "marvel", "inteligencia", 
    "algoritmo", "codigo", "interfaz", "servidor", "variable"
]

def jugar_ahorcado():
    # Selecciona una palabra al azar y la convierte a minúsculas
    palabra_secreta = random.choice(PALABRAS).lower()
    letras_adivinadas = set()
    letras_incorrectas = set()
    intentos_maximos = len(AHORCADO_DIBUJOS) - 1
    errores = 0

    print("====================================")
    print("      ¡BIENVENIDO AL AHORCADO!      ")
    print("====================================\n")

    while errores < intentos_maximos:
        # Muestra el estado del dibujo
        print(AHORCADO_DIBUJOS[errores])
        
        # Muestra la palabra con guiones bajos y las letras adivinadas
        progreso = [letra if letra in letras_adivinadas else "_" for letra in palabra_secreta]
        print(f"\nPalabra: {' '.join(progreso)}")
        
        # Muestra las letras que ya se intentaron y fallaron
        if letras_incorrectas:
            print(f"Letras incorrectas: {', '.join(sorted(letras_incorrectas))}")
            
        # Verifica si el jugador ya descubrió toda la palabra
        if "_" not in progreso:
            print(f"\n🎉 ¡Felicidades! Ganaste. La palabra era: {palabra_secreta.upper()}")
            break

        # Pide una letra al usuario
        intento = input("\nIntroduce una letra: ").lower().strip()

        # Validaciones de entrada
        if len(intento) != 1 or not intento.isalpha():
            print("❌ Entrada no válida. Por favor, introduce solo una letra.")
            continue
            
        if intento in letras_adivinadas or intento in letras_incorrectas:
            print("⚠️ Ya intentaste con esa letra. Prueba otra.")
            continue

        # Lógica de acierto o error
        if intento in palabra_secreta:
            print("✨ ¡Acierto!")
            letras_adivinadas.add(intento)
        else:
            print("❌ La letra no está en la palabra.")
            letras_incorrectas.add(intento)
            errores += 1

    # Si se agotan los intentos
    if errores == intentos_maximos:
        print(AHORCADO_DIBUJOS[errores])
        print(f"\n💀 ¡Juego terminado! Te has quedado sin intentos.")
        print(f"La palabra secreta era: {palabra_secreta.upper()}")

if __name__ == "__main__":
    jugar_ahorcado()
