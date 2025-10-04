import asyncio
from modules.populator import DataPopulator
from modules.coleta import payment_records
from api_server import run_server

async def menu():
    """
    Menu CLI simples para executar população ou consulta de dados
    """
    while True:
        print("\n=== MENU CLI ===")
        print("1 - Popular banco de dados")
        print("2 - Mostrar registros de pagamentos")
        print("3 - Iniciar servidor de análise (API)")
        print("0 - Sair")
        choice = input("Escolha: ").strip()

        if choice == '1':
            populator = DataPopulator()
            await populator.run()
        elif choice == '2':
            await payment_records.main()
        elif choice == '3':
            run_server()
        elif choice == '0':
            break
        else:
            print("Opção inválida")

if __name__ == '__main__':
    asyncio.run(menu())
