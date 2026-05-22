import time

print("🏋️ GymTrack — Validador de Treino")
print("=" * 40)

while True:

    print("\n1 - Registrar treino")
    print("2 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":

        # --- DADOS DO TREINO (mude os valores para testar!) ---
        exercicio = input("Exercício: ")
        peso_kg = int(input("Peso (kg): "))
        repeticoes = int(input("Repetições: "))

        # -------------------------------------------------------
        # RF01 — O sistema deve validar o nome do exercício
        # -------------------------------------------------------
        if exercicio != "":
            print("Exercício válido:", exercicio)
        else:
            print("Exercício inválido")
            continue

        # -------------------------------------------------------
        # RF02 — O peso deve estar entre 1 e 300 kg
        # -------------------------------------------------------
        if 1 <= peso_kg <= 300:
            print("Peso válido:", peso_kg, "kg")
        else:
            print("Peso inválido")
            continue

        # -------------------------------------------------------
        # RF03 — As repetições devem estar entre 1 e 50
        # -------------------------------------------------------
        if 1 <= repeticoes <= 50:
            print("✅ Repetições válidas:", repeticoes)
        else:
            print("❌ Repetições inválidas")
            continue

        # -------------------------------------------------------
        # RNF01 — O registro deve ocorrer em menos de 200ms
        # -------------------------------------------------------
        inicio = time.time()

        time.sleep(0.05)

        print(f"✅ Série registrada: {exercicio} | {peso_kg}kg x {repeticoes} reps")

        fim = time.time()
        tempo_ms = (fim - inicio) * 1000

        if tempo_ms < 200:
            print(f"✅ [RNF01] Tempo de registro: {tempo_ms:.0f}ms ← dentro do limite!")
        else:
            print(f"❌ [RNF01] Lento demais: {tempo_ms:.0f}ms ← limite é 200ms")

    elif opcao == "2":
        print("Encerrando...")
        break

    else:
        print("Opção inválida.")